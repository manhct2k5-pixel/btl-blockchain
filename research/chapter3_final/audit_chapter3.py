"""Read-only checks of prior work; writes audit evidence only inside chapter3_final."""
import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parent
WS=ROOT.parent
sys.path.insert(0,str(WS/'baseline'))
from integrity import verify_existing


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(name,value):
    (ROOT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')


def read_csv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def unique(records,key):
    result={r[key]:r for r in records}
    assert len(result)==len(records) and all(result)
    return result


def main():
    protected=json.loads((ROOT/'PROTECTED_INPUTS.json').read_text(encoding='utf-8'))
    assert all(sha(WS/name)==digest for name,digest in protected.items())
    files=list(WS.glob('CH3_*.md'))
    for folder in ('baseline','data_enrichment','ch3_3_3_1','ch3_3_3_2','ch3_3_2_2_evidence'):
        files += [p for p in (WS/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts
                  and p.suffix.lower() in {'.md','.csv','.json','.py','.js','.ts','.txt','.lock'}]
    inventory={}
    parse_errors=[]
    for p in sorted(set(files)):
        b=p.read_bytes()
        entry=dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        if p.suffix.lower()=='.csv':
            with p.open(encoding='utf-8-sig',newline='') as f:
                reader=csv.DictReader(f)
                entry['columns']=reader.fieldnames
                count=0
                for r in reader:
                    assert None not in r and all(v is not None for v in r.values()),str(p)
                    count+=1
                entry['rows']=count
        elif p.suffix.lower()=='.json':
            try:
                json.loads(b.decode('utf-8-sig'))
                entry['json_parse']='VALID'
            except (ValueError,UnicodeError) as exc:
                if 'raw_downloads' not in p.parts:
                    raise
                entry['json_parse']='NON_JSON_RAW_CACHE_BODY'
                parse_errors.append(dict(file=str(p.relative_to(WS)),error=str(exc)))
        else:
            encoding='utf-16' if b.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig'
            b.decode(encoding)
            entry['encoding']=encoding
        inventory[str(p.relative_to(WS))]=entry
    integrity=verify_existing(WS/'data_enrichment')
    integrity.pop('source_log')
    for folder in ('ch3_3_3_1','ch3_3_3_2'):
        manifest=json.loads((WS/folder/'OUTPUT_MANIFEST.json').read_text(encoding='utf-8'))
        assert all(sha(WS/folder/name)==digest for name,digest in manifest.items())
    validation=read_csv(WS/'baseline/BASELINE_VALIDATION.csv')
    unique(validation,'snapshot_id')
    metadata=read_csv(WS/'data_enrichment/proposal_metadata.csv')+read_csv(WS/'data_enrichment/recent/proposal_metadata.csv')
    assert set(unique(metadata,'snapshot_id'))=={r['snapshot_id'] for r in validation}
    b=[r for r in validation if r['level_b_eligible_pre_outcome']=='True']
    # Scope derives from published 3.3.1 gates, checked against independent Baseline keys.
    margins=read_csv(WS/'ch3_3_3_1/CH3_3_3_1_VP_MARGIN_RESULTS.csv')
    m={(r['snapshot_id'],r['scenario']):r for r in margins}
    assert len(m)==len(margins)==8556
    primary=[r for r in margins if r['primary_binding_B']=='True' and r['scenario']=='TRANSFER_CONTINUOUS']
    assert set(r['snapshot_id'] for r in primary).issubset(r['snapshot_id'] for r in b)
    critical=read_csv(WS/'ch3_3_3_2/CH3_3_3_2_RESULTS.csv')
    c=unique(critical,'snapshot_id')
    active=[r for r in critical if r['analysis_status']=='ANALYZED']
    assert {r['snapshot_id'] for r in primary}=={r['snapshot_id'] for r in active}
    scenario_names=('TRANSFER_CONTINUOUS','ADD_ELIGIBLE_UNUSED','WHOLE_WALLETS_ONE_SOURCE')
    for r in active:
        for i,k in enumerate(scenario_names,1):
            assert r[f's{i}_status']==m[r['snapshot_id'],k]['status']
            assert r[f's{i}_vp_margin']==m[r['snapshot_id'],k]['vp_margin']
    votes=0
    primary_ids={r['snapshot_id'] for r in primary}
    c_ids={r['snapshot_id'] for r in validation if r['level_c_source_selected']=='True'}
    assert c_ids.issubset(primary_ids)
    primary_source_count=0
    c_source_count=0
    primary_wallets=set()
    c_wallets=set()
    pending_votes=0
    for name in ('votes_recovered.csv','recent/votes_recovered.csv'):
        with (WS/'data_enrichment'/name).open(encoding='utf-8-sig',newline='') as f:
            for vote in csv.DictReader(f):
                votes+=1
                pending_votes+=vote['vp_state']=='pending'
                if vote['snapshot_id'] in primary_ids:
                    primary_source_count+=1
                    primary_wallets.add(vote['voter'].lower())
                if vote['snapshot_id'] in c_ids:
                    c_source_count+=1
                    c_wallets.add(vote['voter'].lower())
    assert (primary_source_count,len(primary_wallets),c_source_count,len(c_wallets),pending_votes)==(63662,6004,60804,5921,18)
    facts=dict(proposals=len(metadata),votes=votes,level_A=sum(r['level_a_final']=='True' for r in validation),
               level_B=len(b),B_votes=sum(int(r['computed_votes']) for r in b),
               B_matches=sum(r['governance_match']=='True' for r in b),B_mismatches=sum(r['governance_match']=='False' for r in b),
               B_development_proposals=sum(r['phase']=='development' for r in b),
               B_development_votes=sum(int(r['computed_votes']) for r in b if r['phase']=='development'),
               B_binding=len(primary),binding_matches=sum(r['original_governance_match']=='True' for r in primary),
               C=sum(r['level_c_source_selected']=='True' for r in validation),
               B_default_gap=sum(r['default_dependency_gap']=='True' for r in b),
               binding_default_gap=sum(r['default_definition_gap']=='True' for r in primary),
               binding_budget_gap=sum(r['budget_layer_unverified']=='True' for r in primary),
               scenario_status={k:dict(Counter(r['status'] for r in margins if r['scenario']==k and r['primary_binding_B']=='True')) for k in scenario_names},
               primary_votes=sum(int(r['participating_wallets']) for r in active),
               single_wallet_proposals=sum(r['single_wallet_switch_exists']=='True' for r in active),
               total_floor_obstructions=sum(r['s1_total_floor_obstruction']=='True' for r in active),
               floor_obstruction_s2_finite=sum(r['s1_total_floor_obstruction']=='True' and r['s2_finite_supply_unknown']=='True' for r in active),
               other_s1_obstructions=sum(r['s1_other_obstruction']=='True' for r in active),
               numeric_union=sum(any(m[r['snapshot_id'],k]['vp_margin'] for k in scenario_names) for r in primary),
               zero_total=sum(r['concentration_status']=='ZERO_TOTAL_UNDEFINED' for r in active),
               phases={val:dict(n=sum(r['phase']==val for r in active),s1_finite=sum(r['phase']==val and bool(r['s1_vp_margin']) for r in active)) for val in sorted({r['phase'] for r in active})})
    assert (facts['proposals'],facts['votes'],facts['level_A'],facts['level_B'],facts['B_binding'],facts['binding_matches'],facts['C'])==(2852,177729,2850,1667,1023,1016,1006)
    assert (facts['primary_votes'],facts['single_wallet_proposals'],facts['total_floor_obstructions'],facts['floor_obstruction_s2_finite'],facts['numeric_union'])==(63662,377,410,410,1018)
    groups=read_csv(WS/'ch3_3_3_2/GROUP_METRICS.csv')
    associations=read_csv(WS/'ch3_3_3_2/CONCENTRATION_ASSOCIATIONS.csv')
    facts['normalized_medians']=[{k:r[k] for k in ('scenario','status','n',f's{scenario_names.index(r["scenario"])+1}_over_total_median',f's{scenario_names.index(r["scenario"])+1}_over_total_n')}
                                  for r in groups if r['group']=='ALL' and not r['status'].startswith('INFEASIBLE')]
    facts['hhi_associations']=[r for r in associations if r['group']=='ALL' and r['feature']=='hhi' and r['spearman_rho']]
    previous=json.loads((WS/'ch3_3_3_2/SUMMARY.json').read_text(encoding='utf-8'))
    assert len(primary_wallets)==previous['unique_participating_wallets']
    facts['unique_B_wallets']=len(primary_wallets)
    facts['C_votes']=c_source_count
    facts['C_wallets']=len(c_wallets)
    facts['pending_votes']=pending_votes
    # Algebraic fixtures, not data estimates or a behavioral/Monte Carlo simulation.
    checks={}
    checks['asset_split_identity']=all(max(r-p,0)-max(p-r,0)==r-p for p in map(F,range(5)) for r in map(F,range(5)))
    checks['escrow_not_double_counted']=(F(10)-F(4)==F(10)-F(4)-F(0) and F(10)-F(4)==F(10)-F(0)-F(4))
    checks['recipient_deviation_identity']=all((v1+lam*eta)-v0==lam*eta-(v0-v1)
        for v0,v1,lam,eta in ((F(3),F(1),F(2),F(1)),(F(0),F(2),F(1),F(0)),(F(5),F(0),F(1,2),F(10))))
    # E6 fixture: v1=3,k1=1,L2=4,k2=1; purely mathematical.
    def payoff(x,y): return F(3)*x*y-x,-F(4)*x*y+y
    checks['E6_has_no_pure_NE']=not any(payoff(x,y)[0]>=payoff(1-x,y)[0] and payoff(x,y)[1]>=payoff(x,1-y)[1]
                                             for x in (0,1) for y in (0,1))
    checks['E7_mixed_indifference']=(F(1,3)*3-1==0 and 1-F(1,4)*4==0)
    checks['strict_boundary_not_minimum']=(F(1,2) <= F(1,2) and not F(1,2)>F(1,2))
    checks['continuous_rejection_tie_no_best_offer']=all((F(1)+F(1,n+1))<(F(1)+F(1,n)) for n in range(1,6))
    assert all(checks.values())
    dump('INPUT_AUDIT.json',inventory)
    dump('FACTS.json',facts)
    dump('FORMULA_CHECKS.json',checks)
    dump('VERIFICATION.json',dict(source_files_unchanged=len(protected),read_files=len(inventory),
         non_json_raw_cache_bodies=parse_errors,source_integrity=integrity,formula_fixture_checks=checks,
         previous_result_manifests_verified=2,old_files_written=False,network_used_by_script=False,
         ABM_or_Monte_Carlo_executed=False))
    assert all(sha(WS/name)==digest for name,digest in protected.items())
    print(json.dumps(dict(read_files=len(inventory),protected_files=len(protected),json_errors=len(parse_errors),facts=facts),ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
