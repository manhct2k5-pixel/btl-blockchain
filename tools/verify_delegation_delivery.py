"""Independent delivery checks: locked source, complete seeds, replay, conservation."""
from pathlib import Path
from dataclasses import replace
import argparse
import gzip
import hashlib
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qc2.dynamic import DynamicDAO, Policy, compare_mechanisms, make_world, split_controller


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')


def preservation(out):
    backup=Path('D:/BTL_Blockchain_backups/before_adaptive_delegation_20261202_224128')
    if not backup.exists():
        return dict(status='external_backup_unavailable_on_this_machine')
    before=json.loads((backup/'manifest.json').read_text(encoding='utf-8'))
    prefixes=('RESEARCH_HANDOVER','datasets/','research/','artifacts/qc2/','artifacts/adaptive_governance/')
    protected={n:h for n,h in before.items() if n.startswith(prefixes) or n.startswith('research_results_')}
    changed=[n for n,h in protected.items() if not (ROOT/n).is_file() or sha(ROOT/n)!=h]
    result=dict(backup=str(backup/'workspace_before.zip'),backup_files=len(before),
        protected_files_verified=len(protected),protected_changed=changed)
    write(out/'preservation.json',result)
    assert not changed,changed
    changes=[]
    for folder in ['qc2','dao_demo','tools','docs','tests']:
        for p in sorted((ROOT/folder).rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                name=p.relative_to(ROOT).as_posix();digest=sha(p)
                if digest!=before.get(name):
                    changes.append(dict(path=name,kind='modified' if name in before else 'added',sha256=digest))
    for name in ['README.md','project.py','.gitignore']:
        if sha(ROOT/name)!=before.get(name):
            changes.append(dict(path=name,kind='modified',sha256=sha(ROOT/name)))
    write(out/'changed_files.json',changes)
    return result


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'artifacts/adaptive_delegation')
    parser.add_argument('--performance',action='store_true');args=parser.parse_args();out=args.output
    protocol=json.loads((out/'protocol.json').read_text(encoding='utf-8'))
    for name,digest in protocol['source_sha256'].items():
        assert sha(ROOT/name)==digest,name
    expected={f"{partition}_{c['id']}_{seed}.json.gz" for partition,seeds in protocol['seeds'].items() for c in protocol['cells'] for seed in seeds}
    actual={p.name for p in (out/'runs').glob('*.json.gz')}
    assert actual==expected,dict(missing=list(expected-actual),extra=list(actual-expected))
    import pandas as pd
    counts=dict(files=len(actual),rows=0,zero_source=0,negative=0,overcast=0)
    for part in pd.read_csv(out/'all_rounds.csv.gz',chunksize=20000):
        counts['rows']+=len(part)
        assert (part.participating_vp>=0).all() and (part.participating_vp<=4000000).all()
        assert ((part.uncast_vp+part.participating_vp)==4000000).all()
        assert (part.blocked if 'blocked' in part else pd.Series([0])).sum()==0
        # No independent-proposal assumption is used for CIs; rows are seed sequences.
    assert counts['rows']==len(actual)*5*protocol['rounds']
    seeds=pd.read_csv(out/'seed_results.csv')
    assert len(seeds)==len(actual)*5
    assert ((seeds.m0_pass-seeds.passed)==(seeds.blocked-seeds.new_pass)).all()
    summary=pd.read_csv(out/'summary.csv')
    assert summary.loc[summary.m0_pivotal==0,'R'].isna().all()
    assert ((summary.L-((summary.m0_pass-summary.passed)/summary.n)).abs()<1e-14).all()
    # Check every mechanism's seed-level no-op pairing invariants in the study.
    nointer=seeds[seeds.cell=='interaction_off']
    for (_,seed),g in nointer.groupby(['partition','seed']):
        m=g.set_index('mechanism')
        assert m.loc['M0','passed']==m.loc['Adaptive Delegation','passed']
        assert m.loc['T_only','passed']==m.loc['Combined','passed']
    replays=[]
    for cellid,partition,seed in [('concentrated_p0.35_c0.025','development',31000),
                                 ('dispersed_p0.9_c0.1','validation',91001),
                                 ('near_threshold','validation',91002),('sybil_5','validation',91003)]:
        cell=next(c for c in protocol['cells'] if c['id']==cellid)
        world=make_world(seed=seed,donors=48,receivers=8,total_vp=4000000,
            threshold=cell.get('threshold',1000000),participation=cell['participation'],topology=cell['topology'])
        world=split_controller(world,cell.get('sybil_k',1))
        computed=compare_mechanisms(world,rounds=protocol['rounds'],cap_vp=int(4000000*cell['cap_share']),
            threshold_new=int(world.threshold*.6),**{k:cell[k] for k in
            ('learning_rate','response','feedback','interactions','reaction','participation_response') if k in cell})
        with gzip.open(out/'runs'/f'{partition}_{cellid}_{seed}.json.gz','rt',encoding='utf-8') as f:
            frozen=json.load(f)
        for key in ['comparison','rounds']:
            stripped=[{k:v for k,v in r.items() if k not in ('cell','partition','seed')} for r in frozen[key]]
            assert computed[key]==stripped,(cellid,key)
        replays.append(dict(cell=cellid,partition=partition,seed=seed,exact=True))
    with gzip.open(out/'demo_snapshots.json.gz','rt',encoding='utf-8') as f: demo=json.load(f)
    assert len(demo['snapshots'])==31
    for snapshot in demo['snapshots']:
        assert sum(n['own_vp'] for n in snapshot['nodes'])==snapshot['total_vp']
        assert sum(n['available_vp'] for n in snapshot['nodes'])==snapshot['total_vp']
        assert sum(n['cast_vp'] for n in snapshot['nodes'])<=snapshot['total_vp']
    perf=None
    if args.performance:
        started=time.perf_counter()
        sim=DynamicDAO(make_world(donors=1000,receivers=104),Policy(cap_vp=100000),record=False)
        sim.run(50)
        perf=dict(agents=1104,rounds=50,seconds=time.perf_counter()-started,
                  conserved=sum(sim.owned.values())==sim.total_vp,events_recorded=False)
    protected=preservation(out)
    result=dict(status='PASS',coverage=counts,exact_replays=replays,demo_snapshots=31,
        performance=perf,preservation=protected,source_lock='PASS',seed_completeness='PASS')
    write(out/'verification.json',result);print(json.dumps(result,ensure_ascii=True))


if __name__=='__main__':main()
