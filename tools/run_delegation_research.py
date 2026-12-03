"""Locked paired-seed study of persistent QC2 delegation; never changes raw inputs."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import replace
from pathlib import Path
import argparse
import csv
import gzip
import hashlib
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from qc2.dynamic import DynamicDAO, Policy, compare_mechanisms, make_world, split_controller

OUT = ROOT/'artifacts/adaptive_delegation'
SOURCE = ['qc2/dynamic.py','qc2/mechanism.py','qc2/simulator.py','tools/run_delegation_research.py']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def cells():
    result = []
    for topology in ('concentrated', 'dispersed'):
        for p in (.35, .65, .9):
            for cap in (.025, .05, .1):
                result.append(dict(id=f'{topology}_p{p}_c{cap}', family='main', topology=topology,
                    participation=p, cap_share=cap))
    reference = dict(topology='concentrated', participation=.65, cap_share=.05)
    variants = [dict(id='learning_low', learning_rate=.1), dict(id='learning_high', learning_rate=.6),
        dict(id='response_zero', response=0.), dict(id='response_high', response=.8),
        dict(id='feedback_off', feedback=False), dict(id='interaction_off', interactions=False),
        dict(id='cautious', reaction=[.1,.3,.6]), dict(id='optimistic', reaction=[.6,.3,.1]),
        dict(id='turnout_declines', participation_response=-.5), dict(id='turnout_increases', participation_response=.5),
        dict(id='sybil_2', sybil_k=2), dict(id='sybil_5', sybil_k=5),
        dict(id='near_threshold', threshold=2000000), dict(id='surplus_threshold', threshold=400000)]
    result += [dict(reference, family='sensitivity', **v) for v in variants]
    return result


def task(job):
    cell, seed, partition, rounds, out = job
    out = Path(out)
    world = make_world(seed=seed, donors=48, receivers=8, total_vp=4000000,
        threshold=cell.get('threshold', 1000000), participation=cell['participation'],
        topology=cell['topology'], outage=True)
    world = split_controller(world, cell.get('sybil_k', 1))
    result = compare_mechanisms(world, rounds=rounds, cap_vp=int(4000000*cell['cap_share']),
        threshold_new=int(world.threshold*.6), **{k:cell[k] for k in
            ('learning_rate','response','feedback','interactions','reaction','participation_response') if k in cell})
    for row in result['comparison']:
        row.update(cell=cell['id'], partition=partition, seed=seed)
    for row in result['rounds']:
        row.update(cell=cell['id'], partition=partition, seed=seed)
    name = f"{partition}_{cell['id']}_{seed}.json.gz"
    with gzip.GzipFile(filename=str(out/'runs'/name), mode='wb', mtime=0) as f:
        f.write(json.dumps(result, separators=(',', ':'), allow_nan=False).encode())
    return name


def historical(out):
    """Rebuild Draft cohort ballots from retained raw Snapshot records, not summary CSV."""
    from dao_demo.engine import load_history
    from qc1_v3.mechanism import evaluate, whale_index, decide
    cards = [c for c in load_history() if c['type'] == 'draft']
    base = ROOT/'datasets/decentraland_2020_2026_research'
    raw_path = base/'votes.json'
    raw = json.loads(raw_path.read_text(encoding='utf-8'))
    proposals = {p['id']:p for p in json.loads((base/'proposals.json').read_text(encoding='utf-8')) if p['id'] in {c['id'] for c in cards}}
    latest = {}
    for vote in raw:
        pid = vote.get('proposal')
        pid = pid.get('id') if isinstance(pid, dict) else pid
        if pid not in proposals or vote['created'] > proposals[pid]['end']:
            continue
        key = (pid, vote['voter'].lower())
        prev = latest.get(key)
        if prev is None or (vote['created'], vote['id']) > (prev['created'], prev['id']):
            latest[key] = vote
    rows = []
    for c in cards:
        labels = [v.lower().strip() for v in proposals[c['id']]['choices']]
        votes = {w:v for (pid, w), v in latest.items() if pid == c['id']}
        expected = dict(zip(c['wallet_ids'], zip(c['weights'], c['choices'])))
        rebuilt = {w:(v['vp'], 1 if labels[v['choice']-1]=='yes' else 0 if labels[v['choice']-1]=='no' else 2) for w,v in votes.items()}
        assert rebuilt.keys() == expected.keys(), f"Raw/card wallet mismatch: {c['id']}"
        from fractions import Fraction as F
        assert all(F(str(rebuilt[w][0])) == F(str(expected[w][0])) and rebuilt[w][1] == expected[w][1] for w in rebuilt), c['id']
        wallets = sorted(rebuilt); weights = [rebuilt[w][0] for w in wallets]; choices = [rebuilt[w][1] for w in wallets]
        b = evaluate(weights, choices, c['threshold'], '1')
        q = evaluate(weights, choices, 600000, '1')
        j = whale_index(weights)
        rows.append(dict(id=c['id'], start=c['start'], end=c['end'], evidence=c['evidence'], T0=c['threshold'], T_new=600000,
            alpha=1, m0_pass=b['passed'], passed=q['passed'], m0_pivotal=b['withdrawal'], pivotal=q['withdrawal'],
            whale=wallets[j] if j is not None else None, wallets=len(wallets), raw_ballots_match=True))
    import pandas as pd
    frame = pd.DataFrame(rows)
    frame.to_csv(out/'historical_draft_raw_replay.csv', index=False)
    result = dict(n=len(frame), T0=sorted(frame.T0.unique().tolist()), T_new=600000, Alpha_QC1=1,
        m0_pass=int(frame.m0_pass.sum()), passed=int(frame.passed.sum()),
        m0_pivotal=int(frame.m0_pivotal.sum()), pivotal=int(frame.pivotal.sum()),
        R=1-int(frame.pivotal.sum())/int(frame.m0_pivotal.sum()),
        L=float((frame.m0_pass.sum()-frame.passed.sum())/len(frame)),
        first_start=int(frame.start.min()), last_end=int(frame.end.max()),
        evidence='B; previously inspected historical sample; not evidence for dynamic delegation',
        sources={str(p.relative_to(ROOT)):sha(p) for p in [raw_path,base/'proposals.json',ROOT/'RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz']})
    assert result['n']==37 and result['m0_pass']==result['passed']==33
    assert result['m0_pivotal']==6 and result['pivotal']==1
    write_json(out/'historical_verification.json', result)
    return result


def aggregate(out, protocol):
    import numpy as np
    import pandas as pd
    seeds = []
    with gzip.open(out/'all_rounds.csv.gz','wt',encoding='utf-8',newline='') as handle:
        writer = None
        for path in sorted((out/'runs').glob('*.json.gz')):
            with gzip.open(path,'rt',encoding='utf-8') as f:
                run = json.load(f)
            seeds += run['comparison']
            if writer is None:
                writer = csv.DictWriter(handle, fieldnames=list(run['rounds'][0])); writer.writeheader()
            writer.writerows(run['rounds'])
    frame = pd.DataFrame(seeds)
    frame.to_csv(out/'seed_results.csv',index=False)
    summaries = []
    for (partition, cell, mechanism), g in frame.groupby(['partition','cell','mechanism'],sort=True):
        b, p = int(g.m0_pivotal.sum()), int(g.pivotal.sum())
        n = int(g.n.sum()); R = 1-p/b if b else None; L = float((g.m0_pass.sum()-g.passed.sum())/n)
        rng = np.random.default_rng(274113)
        idx = rng.integers(len(g),size=(2000,len(g)))
        bb = g.m0_pivotal.to_numpy()[idx].sum(axis=1); pp = g.pivotal.to_numpy()[idx].sum(axis=1)
        rr = 1-pp[bb>0]/bb[bb>0]
        ll = (g.m0_pass.to_numpy()-g.passed.to_numpy())[idx].sum(axis=1)/(g.n.to_numpy()[idx].sum(axis=1))
        summaries.append(dict(partition=partition, cell=cell, mechanism=mechanism, seeds=len(g), n=n,
            m0_pass=int(g.m0_pass.sum()), passed=int(g.passed.sum()), m0_pivotal=b,pivotal=p,R=R,L=L,
            R_low=float(np.quantile(rr,.025)) if len(rr) else None,R_high=float(np.quantile(rr,.975)) if len(rr) else None,
            L_low=float(np.quantile(ll,.025)),L_high=float(np.quantile(ll,.975)),
            zero_baseline_bootstraps=int((bb==0).sum()),
            blocked=int(g.blocked.sum()),new_pass=int(g.new_pass.sum()),genuine_relief=int(g.genuine_relief.sum()),
            new_pivotal=int(g.new_pivotal.sum()),pivotal_change=p-b,
            mean_participation=float(g.mean_participation.mean()),mean_hhi=float(g.mean_hhi.mean()),
            point_gate=R is not None and R>=.2 and L<=.05,
            ci_gate=bool(len(rr) and np.quantile(rr,.025)>=.2 and np.quantile(ll,.975)<=.05)))
    summary = pd.DataFrame(summaries)
    summary.to_csv(out/'summary.csv',index=False)
    # Lock one cap using development main environments only. No fallback to a
    # more favourable validation cell or sensitivity subgroup if none qualify.
    cmap = {c['id']:c for c in protocol['cells']}
    dev = summary[(summary.partition=='development') & (summary.mechanism=='Adaptive Delegation')].copy()
    dev = dev[dev.cell.map(lambda c:cmap[c]['family']=='main')]
    dev['cap_share'] = dev.cell.map(lambda c:cmap[c]['cap_share'])
    ranks = []
    for cap,g in dev.groupby('cap_share'):
        ranks.append(dict(cap_share=cap, environments=len(g), all_point_gate=bool(g.point_gate.all()),
            all_ci_gate=bool(g.ci_gate.all()), worst_R=float(g.R.min()) if g.R.notna().all() else None,
            worst_L=float(g.L.max())))
    feasible = [r for r in ranks if r['all_point_gate']]
    selected = max(feasible,key=lambda r:(r['worst_R'],-r['worst_L'],r['cap_share'])) if feasible else None
    write_json(out/'selection.json',dict(rule='Adaptive Delegation must meet R>=20%, L<=5pp in all six main development environments; rank worst R, then lower worst L, then looser cap',
        candidates=ranks, selected=selected, independent_validation_seeds=protocol['seeds']['validation'],
        status='conditional_research_candidate' if selected else 'insufficient_evidence',
        real_DAO_recommendation='insufficient_evidence'))
    print(summary[(summary.partition=='validation') & summary.cell.str.contains('concentrated_p0.65_c0.05')].to_string(index=False),flush=True)
    return dict(seed_rows=len(frame), summary_rows=len(summary), round_rows=int(frame.n.sum()))


def demo(out):
    world=make_world()
    sim=DynamicDAO(world,Policy(name='Illustration',threshold=world.threshold))
    snapshots=[sim.snapshot()]
    for _ in range(4):
        sim.run_round(); snapshots.append(sim.snapshot())
    sim.set_policy(replace(sim.policy,cap_vp=200000))
    for _ in range(26):
        sim.run_round(); snapshots.append(sim.snapshot())
    with gzip.GzipFile(filename=str(out/'demo_snapshots.json.gz'),mode='wb',mtime=0) as f:
        f.write(json.dumps(dict(purpose='PURPOSEFUL_ILLUSTRATION_NOT_REPRESENTATIVE_EVIDENCE',
            sequence='uncapped 4 rounds, cap 5% source supply before round 5, persistent feedback to round 30',
            snapshots=snapshots),ensure_ascii=False).encode())


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--seeds',type=int,default=30)
    parser.add_argument('--rounds',type=int,default=50)
    parser.add_argument('--workers',type=int,default=6)
    parser.add_argument('--output',type=Path,default=OUT)
    parser.add_argument('--smoke',action='store_true')
    args=parser.parse_args()
    if min(args.seeds,args.rounds,args.workers)<1:
        parser.error('Positive counts required')
    out=args.output.resolve(); out.mkdir(parents=True,exist_ok=True); (out/'runs').mkdir(exist_ok=True)
    seeds=dict(development=list(range(31000,31000+args.seeds)), validation=list(range(91000,91000+args.seeds)))
    protocol=dict(schema='persistent-qc2-study-v1',seeds=seeds,rounds=args.rounds,cells=cells()[:1] if args.smoke else cells(),
        world=dict(donors=48,receivers=8,total_vp=4000000,delegated_share=.7,yes_probability=.72,
            forced_outage_zero_based_rounds=[1,2,3],assumptions='Synthetic, not calibrated; same source and exogenous shocks per arm'),
        parameters=dict(response=.4,learning_rate=.3,alpha_main='1',alpha_qc1_reference='1/3',reaction=[.4,.3,.3],
            cap_basis='fixed total source VP, independent of T',threshold_new_ratio=.6),
        metrics=dict(R='1 - sum(P_new)/sum(P_M0), null if denominator zero',L='(pass_M0-pass_new)/n, fraction',
            whale='largest initially controlled wallet if >=10% of source VP; fixed before policy for all arms within world',
            withdrawal='remove that ballot only, no behavioural reallocation',
            uncertainty='paired seed-cluster bootstrap 2000, percentile 95%, descriptive Monte Carlo uncertainty only'),
        source_sha256={name:sha(ROOT/name) for name in SOURCE})
    lock=out/'protocol.json'
    if lock.exists():
        assert json.loads(lock.read_text(encoding='utf-8'))==protocol, 'Output belongs to a different locked protocol/source; choose a new output'
    else:
        write_json(lock,protocol)
    start=time.perf_counter()
    h=historical(out); demo(out)
    jobs=[(cell,seed,partition,args.rounds,str(out)) for partition,ss in seeds.items() for cell in protocol['cells'] for seed in ss]
    jobs=[j for j in jobs if not (out/'runs'/f"{j[2]}_{j[0]['id']}_{j[1]}.json.gz").exists()]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(task,j) for j in jobs]
        for i,f in enumerate(as_completed(futures),1):
            f.result()
            if i%30==0 or i==len(futures):
                print(f'{i}/{len(futures)} sequences completed, {time.perf_counter()-start:.1f}s',flush=True)
    counts=aggregate(out,protocol)
    assert protocol['source_sha256']=={name:sha(ROOT/name) for name in SOURCE}, 'Source changed while experiment ran'
    write_json(out/'run_manifest.json',dict(**counts,runtime_seconds=time.perf_counter()-start,historical=h,
        protocol_sha256=sha(lock),source_sha256=protocol['source_sha256'],all_seeds_reported=True,
        excluded_seeds=[],status='executed_synthetic_conditional_not_empirically_validated'))


if __name__=='__main__':
    main()
