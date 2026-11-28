"""Deterministic, offline critical-condition analysis; never modifies prior results."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WS = ROOT.parent
PREV = WS / 'ch3_3_3_1'
sys.path.insert(0, str(PREV))
sys.path.insert(0, str(WS / 'baseline'))
from margins import Problem, frac, evaluate_ray
from engine import Proposal, tally, rows, InputError
from catalog import load_catalog

SCENARIOS = ('TRANSFER_CONTINUOUS', 'ADD_ELIGIBLE_UNUSED', 'WHOLE_WALLETS_ONE_SOURCE')
EARLY = {'early_empty', 'early_index_bug_empty', 'early_index_bug', 'early_two', 'early_three'}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_sources():
    manifest = json.loads((ROOT / 'PROTECTED_INPUTS.json').read_text(encoding='utf-8'))
    for name, digest in manifest.items():
        if sha(WS / name) != digest:
            raise InputError('Protected source changed: ' + name)
    return len(manifest)


def dump(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def show(value):
    if value is None:
        return ''
    value = frac(value)
    with localcontext() as ctx:
        ctx.prec = 40
        return format(Decimal(value.numerator) / Decimal(value.denominator), 'f')


def ratio(numerator, denominator):
    if numerator is None or denominator is None or denominator == 0:
        return None
    if denominator < 0:
        raise ValueError('Negative denominator')
    return numerator / denominator


def quantile(values, p):
    if not values:
        return None
    a = sorted(values)
    index = (len(a) - 1) * p
    lo = index.numerator // index.denominator
    return a[lo] if lo == len(a)-1 else a[lo] + (a[lo+1]-a[lo])*(index-lo)


def concentration(weights):
    if any(w < 0 for w in weights):
        raise ValueError('Negative weights')
    a = sorted(weights)
    n, total = len(a), sum(a)
    if total == 0:
        return dict(gini=None, hhi=None, top1_share=None, top5_share=None, top10_share=None)
    return dict(gini=F(2)*sum((i+1)*w for i,w in enumerate(a))/(n*total)-F(n+1,n),
                hhi=sum((w/total)**2 for w in a), top1_share=a[-1]/total,
                top5_share=sum(a[-5:])/total, top10_share=sum(a[-10:])/total)


def in_intervals(x, intervals):
    return any((x > frac(q['lower']) or q['lower_included'] and x == frac(q['lower'])) and
               (q['upper'] in ('', None) or x < frac(q['upper']) or q['upper_included'] and x == frac(q['upper']))
               for q in intervals)


def capacity_reachable(margin, attained, capacity):
    return margin is not None and (capacity > margin or attained and capacity == margin)


def critical_conditions(s1_infeasible, s2_finite, s1_strict, total, threshold, applies):
    obstruction = bool(s1_infeasible and applies and threshold is not None and total < threshold)
    return dict(s1_total_floor_obstruction=obstruction,
                s1_other_obstruction=bool(s1_infeasible and not obstruction),
                s2_finite_supply_unknown=bool(s2_finite), s1_strict_boundary=bool(s1_strict))


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    result = [None]*len(values)
    start = 0
    while start < len(order):
        end = start+1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        rank = F(start+1+end, 2)
        for i in order[start:end]:
            result[i] = rank
        start = end
    return result


def spearman(x, y):
    if len(x) != len(y) or len(x) < 3:
        return None
    a,b = ranks(x),ranks(y)
    mean = F(len(a)+1,2)
    covariance = sum((u-mean)*(v-mean) for u,v in zip(a,b))
    va,vb = sum((u-mean)**2 for u in a),sum((v-mean)**2 for v in b)
    return None if not va or not vb else float(covariance)/math.sqrt(float(va*vb))


def write_csv(path, records):
    fields = list(dict.fromkeys(k for r in records for k in r))
    with path.open('w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def unique(records, key):
    out = {}
    for r in records:
        if not r.get(key) or r[key] in out:
            raise InputError('Empty or duplicate key: ' + key)
        out[r[key]] = r
    return out


def audit_inputs():
    # Read all prior section files, including the replay; SHA records byte-level inputs.
    paths = [p for p in PREV.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    paths += list(WS.glob('CH3_*.md')) + list((WS/'baseline').glob('*.md'))
    paths += [WS/'baseline'/name for name in ('BASELINE_VALIDATION.csv','BASELINE_MISMATCHES.csv','RULE_CATALOG.json')]
    audit = {}
    for p in sorted(set(paths)):
        data = p.read_bytes()
        audit[str(p.relative_to(WS))] = dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        if p.suffix == '.csv':
            content = rows(p)
            if any(None in r or any(v is None for v in r.values()) for r in content):
                raise InputError('Malformed CSV: '+str(p))
            audit[str(p.relative_to(WS))].update(rows=len(content), columns=list(content[0]) if content else [])
    return audit


def main(output=ROOT):
    output = Path(output).resolve()
    if not output.is_relative_to(ROOT):
        raise InputError('Outputs must stay in task directory')
    output.mkdir(parents=True,exist_ok=True)
    protected = check_sources()
    audit = audit_inputs()
    for name,digest in json.loads((PREV/'OUTPUT_MANIFEST.json').read_text(encoding='utf-8')).items():
        if sha(PREV/name)!=digest:
            raise InputError('Prior output checksum differs: '+name)
    records = rows(PREV/'CH3_3_3_1_VP_MARGIN_RESULTS.csv')
    index = {}
    for r in records:
        key = (r['snapshot_id'],r['scenario'])
        if key in index or r['unit'] != 'VP' or r['scenario'] not in SCENARIOS:
            raise InputError('Invalid primary result key/unit')
        index[key] = r
    ids = sorted({sid for sid,_ in index})
    if len(records) != len(ids)*3:
        raise InputError('Missing scenario')
    metadata = unique(rows(WS/'data_enrichment/proposal_metadata.csv') + rows(WS/'data_enrichment/recent/proposal_metadata.csv'), 'snapshot_id')
    if set(ids) != set(metadata):
        raise InputError('Proposal FK mismatch')
    proposals = {sid: Proposal.parse(r) for sid,r in metadata.items()}
    primary = {sid for sid in ids if index[sid,SCENARIOS[0]]['primary_binding_B'] == 'True'}
    for sid in ids:
        if len({index[sid,k]['primary_binding_B'] for k in SCENARIOS}) != 1:
            raise InputError('Scope differs between scenarios')
    direction_rows = rows(PREV/'DIRECTION_INTERVALS.csv')
    directions = defaultdict(list)
    direction_keys = set()
    for r in direction_rows:
        key = (r['snapshot_id'],r['scenario'],r['source_choice_index'],r['destination_choice_index'])
        if key in direction_keys or r['snapshot_id'] not in primary:
            raise InputError('Direction key/FK mismatch')
        direction_keys.add(key)
        directions[r['snapshot_id'],r['scenario']].append(r)
    certificates = rows(PREV/'WALLET_DIRECTION_CERTIFICATES.csv')
    cert_keys = {(r['snapshot_id'],'TRANSFER_CONTINUOUS',r['source_choice_index'],r['destination_choice_index']) for r in certificates}
    if len(cert_keys) != len(certificates) or cert_keys != {k for k in direction_keys if k[1]=='TRANSFER_CONTINUOUS'}:
        raise InputError('Wallet certificate FK mismatch')
    rules = {r.commit:r for r in load_catalog(WS/'data_enrichment')}
    def source_votes():
        for name in ('votes_recovered.csv','recent/votes_recovered.csv'):
            for r in rows(WS/'data_enrichment'/name):
                if r['snapshot_id'] in primary:
                    yield r
    tallies = tally({sid:proposals[sid] for sid in primary},source_votes())
    results, exact_metrics, paired, single_count = [], {}, [], 0
    unique_wallets = set()
    for sid in ids:
        r = index[sid,SCENARIOS[0]]
        base = {k:r[k] for k in ('snapshot_id','proposal_type','phase','cohort','created_utc','voting_end_utc',
                'primary_binding_B','level_a_final','level_b_eligible_pre_outcome','level_c_source_selected',
                'original_outcome','target_outcome','candidate_rule_commit','candidate_rule_family','threshold_vp',
                'production_deployment_verified','default_definition_gap','budget_layer_unverified',
                'manual_fields_present_current','official_status_observed','original_governance_match')}
        base.update(eligible_population_known=False, eligible_turnout='', unit_vp='VP', unit_ratios='dimensionless',
                    money_threshold_usd='', source_331_unchanged=True)
        if sid not in primary:
            base.update(analysis_status='NOT_EVALUATED',reason=r['reason'])
            results.append(base)
            continue
        t = tallies[sid]
        weights = [frac(v.vp) for v in t.votes]
        if len({v.voter for v in t.votes}) != len(t.votes):
            raise InputError('Multiple final votes per wallet')
        unique_wallets.update(v.voter for v in t.votes)
        total = sum(weights)
        if total != frac(r['original_total_vp']) or len(weights) != int(r['original_votes']):
            raise InputError('B vote total/count differs from 3.3.1')
        threshold = frac(r['threshold_vp']) if r['threshold_vp'] else None
        problem = Problem(tuple(proposals[sid].choices),tuple(map(frac,json.loads(r['original_option_vp_json']))),
                          len(weights),threshold,rules[r['candidate_rule_commit']])
        decision = problem.evaluate()
        if decision.outcome != r['original_outcome']:
            raise InputError('Original outcome differs')
        metrics = concentration(weights)
        applies = r['candidate_rule_family'] not in EARLY and threshold is not None
        gap = threshold-frac(decision.winner_vp) if applies else None
        base.update(analysis_status='ANALYZED',reason='',participating_wallets=len(weights),positive_vp_wallets=sum(w>0 for w in weights),
                    participating_vp=show(total),governance_winner_vp=show(frac(decision.winner_vp)),
                    threshold_applies=applies,total_below_threshold=(total<threshold if applies else ''),
                    total_threshold_ratio=show(ratio(total,threshold)) if applies else '',
                    signed_winner_threshold_gap_vp=show(gap),signed_gap_over_threshold=show(ratio(gap,threshold)) if applies else '',
                    threshold_gap_status=('NOT_APPLICABLE' if not applies else 'ZERO_THRESHOLD' if threshold==0 else 'DEFINED'),
                    concentration_status='DEFINED' if total>0 else 'ZERO_TOTAL_UNDEFINED',
                    **{k:show(x) for k,x in metrics.items()})
        metrics.update(total=total,gap_over_threshold=ratio(gap,threshold) if applies else None)
        for i,scenario in enumerate(SCENARIOS,1):
            z = index[sid,scenario]
            margin = frac(z['vp_margin']) if z['vp_margin'] else None
            norm = ratio(margin,total)
            floor_norm = ratio(margin,threshold) if applies else None
            metrics[f's{i}_over_total'] = norm
            metrics[f's{i}_vp'] = margin
            base.update({f's{i}_{k}':z[k] for k in ('status','bound_kind','vp_margin','lower_bound_vp','upper_bound_vp',
                         'margin_attained','is_proven_optimum','is_exact_infimum','target_verified_by_govern')})
            base.update({f's{i}_over_total':show(norm),f's{i}_over_threshold':show(floor_norm),
                         f's{i}_normalization_status':'NO_FINITE_MARGIN' if margin is None else 'ZERO_TOTAL_UNDEFINED' if total==0 else 'DEFINED'})
        base.update(critical_conditions(r['proven_infeasible']=='True',bool(index[sid,SCENARIOS[1]]['vp_margin']),
                                        r['status']=='INFIMUM_ONLY',total,threshold,applies))
        # Membership in complete S1 intervals is exact for each wallet's full observed VP.
        switchable = 0
        first_witness = None
        ray_intervals = [(int(d['source_choice_index'])-1,int(d['destination_choice_index'])-1,
                          json.loads(d['target_intervals_json'])) for d in directions[sid,SCENARIOS[0]]]
        for vote in t.votes:
            feasible = [(src,dst) for src,dst,intervals in ray_intervals
                        if src==vote.choice-1 and in_intervals(frac(vote.vp),intervals)]
            if feasible:
                switchable += 1
                if first_witness is None:
                    first_witness=(vote,feasible[0])
        if first_witness:
            vote,(src,dst)=first_witness
            assert evaluate_ray(problem,src,dst,frac(vote.vp)).outcome==r['target_outcome']
            assert index[sid,SCENARIOS[2]]['target_verified_by_govern']=='True'
        base.update(single_wallet_switch_exists=bool(switchable),single_wallet_switchable_count=switchable,
                    single_wallet_verification='INTERVAL_ENUMERATION_AND_GOVERN_WITNESS',
                    s3_witness_wallet_count=index[sid,SCENARIOS[2]]['selected_wallet_count'],
                    s3_witness_count_is_minimum=False,
                    minimum_wallet_count_if_proven_one=1 if switchable else '')
        single_count += bool(switchable)
        a,b = metrics['s1_vp'],metrics['s2_vp']
        metrics['s2_s1_ratio'] = ratio(b,a)
        base['s2_s1_threshold_ratio'] = show(metrics['s2_s1_ratio'])
        if metrics['s1_vp'] is not None and metrics['s3_vp'] is not None:
            gap_wallet = metrics['s3_vp']-metrics['s1_vp']
            assert gap_wallet >= 0
            base['s3_minus_s1_vp'] = show(gap_wallet)
            base['s3_minus_s1_interpretation'] = ('EXACT_DISCRETIZATION_GAP' if index[sid,SCENARIOS[2]]['is_proven_optimum']=='True'
                                                 else 'UPPER_BOUND_ON_DISCRETIZATION_GAP')
        exact_metrics[sid] = metrics
        results.append(base)
    active = [r for r in results if r['analysis_status']=='ANALYZED']
    assert len(active)==1023 and sum(r['s1_total_floor_obstruction'] for r in active)==410
    assert sum(r['s1_other_obstruction'] for r in active)==5
    summary = dict(source_proposals=len(ids),primary_B_binding=len(active),excluded=len(ids)-len(active),
                   primary_vote_rows=sum(len(t.votes) for t in tallies.values()),unique_participating_wallets=len(unique_wallets),
                   s1_total_floor_obstructions=410,s1_other_obstructions=5,single_wallet_switch_proposals=single_count,
                   total_floor_obstruction_with_finite_s2=sum(r['s1_total_floor_obstruction'] and r['s2_finite_supply_unknown'] for r in active),
                   singleton_by_s3_status=dict(Counter(r['s3_status'] for r in active if r['single_wallet_switch_exists'])),
                   zero_total_proposals=sum(r['concentration_status']!='DEFINED' for r in active),
                   default_gap=sum(r['default_definition_gap']=='True' for r in active),
                   official_mismatches=sum(r['original_governance_match']=='False' for r in active),
                   usd_thresholds_identified=0,current_rule_coverage_recent=0,network_used_by_analysis=False,
                   protected_files_unchanged=protected)
    # Summary distributions always separate endpoint type and upper bounds.
    groups=[]
    for dimension in ('ALL','proposal_type','phase','default_definition_gap'):
        values=['ALL'] if dimension=='ALL' else sorted({r[dimension] for r in active})
        for value in values:
            selection=active if dimension=='ALL' else [r for r in active if r[dimension]==value]
            for i,scenario in enumerate(SCENARIOS,1):
                for status in sorted({r[f's{i}_status'] for r in selection}):
                    subset=[r for r in selection if r[f's{i}_status']==status]
                    out=dict(group=dimension,value=value,scenario=scenario,status=status,n=len(subset),denominator_all_group=len(selection))
                    for metric in (f's{i}_vp',f's{i}_over_total','gini','hhi','top1_share','gap_over_threshold'):
                        vals=[exact_metrics[r['snapshot_id']][metric] for r in subset if exact_metrics[r['snapshot_id']][metric] is not None]
                        out[metric+'_n']=len(vals)
                        for label,p in [('q25',F(1,4)),('median',F(1,2)),('q75',F(3,4))]:
                            out[metric+'_'+label]=show(quantile(vals,p))
                    out['single_wallet_switch_proposals']=sum(r['single_wallet_switch_exists'] for r in subset)
                    groups.append(out)
    associations=[]
    for dimension in ('ALL','proposal_type','phase'):
        values=['ALL'] if dimension=='ALL' else sorted({r[dimension] for r in active})
        for value in values:
            selection=active if dimension=='ALL' else [r for r in active if r[dimension]==value]
            for i in (1,2,3):
                for status in ('EXACT_MINIMUM','INFIMUM_ONLY','FEASIBLE_UPPER_BOUND'):
                    for feature in ('hhi','gini','top1_share'):
                        subset=[r for r in selection if r[f's{i}_status']==status and exact_metrics[r['snapshot_id']][f's{i}_over_total'] is not None
                                and exact_metrics[r['snapshot_id']][feature] is not None]
                        rho=spearman([exact_metrics[r['snapshot_id']][feature] for r in subset],
                                     [exact_metrics[r['snapshot_id']][f's{i}_over_total'] for r in subset])
                        associations.append(dict(group=dimension,value=value,scenario=SCENARIOS[i-1],status=status,feature=feature,
                                                 n=len(subset),spearman_rho='' if rho is None else format(rho,'.12g'),
                                                 inference='DESCRIPTIVE_ONLY_NO_P_VALUE',undefined_reason='N_LT_3_OR_CONSTANT' if rho is None else ''))
    # Capacity b is a share of observed VP, evaluated at every observed normalized breakpoint.
    curves=[]
    for i in (1,2):
        for gap_flag in ('ALL','False','True'):
            selection=[r for r in active if gap_flag=='ALL' or r['default_definition_gap']==gap_flag]
            eligible=[(exact_metrics[r['snapshot_id']][f's{i}_over_total'],r[f's{i}_margin_attained']=='True') for r in selection]
            points=sorted({m for m,_ in eligible if m is not None})
            for b in points:
                curves.append(dict(scenario=SCENARIOS[i-1],default_gap_group=gap_flag,capacity_share=show(b),
                                   capacity_share_exact=f'{b.numerator}/{b.denominator}',denominator_proposals=len(selection),
                                   denominator_normalizable=sum(exact_metrics[r['snapshot_id']]['total']>0 for r in selection),
                                   normalization_undefined=sum(exact_metrics[r['snapshot_id']]['total']==0 for r in selection),
                                   strictly_below=sum(m is not None and m<b for m,_ in eligible),
                                   reachable_at_capacity=sum(capacity_reachable(m,a,b) for m,a in eligible),
                                   reachable_immediately_above=sum(m is not None and m<=b for m,_ in eligible),
                                   interpretation='CONDITIONAL_COVERAGE_NOT_ATTACK_PROBABILITY'))
    write_csv(output/'CH3_3_3_2_RESULTS.csv',results)
    write_csv(output/'GROUP_METRICS.csv',groups)
    write_csv(output/'CONCENTRATION_ASSOCIATIONS.csv',associations)
    write_csv(output/'CAPACITY_CURVES.csv',curves)
    write_csv(output/'S1_OTHER_OBSTRUCTIONS.csv',[r for r in active if r['s1_other_obstruction']])
    ranked = sorted([r for r in active if exact_metrics[r['snapshot_id']]['gap_over_threshold'] is not None],
                    key=lambda r:(abs(exact_metrics[r['snapshot_id']]['gap_over_threshold']),r['snapshot_id']))
    write_csv(output/'THRESHOLD_PROXIMITY.csv',[
        dict(rank_by_absolute_gap=i+1,**{k:r[k] for k in ('snapshot_id','proposal_type','phase','original_outcome',
             'threshold_vp','governance_winner_vp','signed_winner_threshold_gap_vp','signed_gap_over_threshold',
             'default_definition_gap','s1_status','s2_status')}) for i,r in enumerate(ranked)])
    dump(output/'SUMMARY.json',summary)
    dump(output/'INPUT_AUDIT.json',audit)
    dump(output/'OUTPUT_MANIFEST.json',{p.name:sha(p) for p in output.glob('*.csv')})
    assert check_sources()==protected
    print(json.dumps(summary,indent=2))
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT)
    main(parser.parse_args().output)
