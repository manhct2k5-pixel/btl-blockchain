"""Final-phase tests require actual audit artifacts; missing files always fail."""
import csv,json,sys
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from audit_common import *

def table():
    with (ROOT/'TYPE_B_WORLD_LEVEL_RESULTS.csv').open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def test_all_56_cells_reexecuted_and_not_favorable_subset():
    s=read(ROOT/'TYPE_B_RECALCULATED_SUMMARY.json')
    assert len(s)==56 and all(r['original_counts_match'] for r in s)
    assert len(table())==27034
    for r in s:
        assert r['worlds']==r['eligible']+r['infeasible']+r['not_ready']
        assert r['eligible']==r['attempted']+r['declined']
def test_world_rows_aggregate_independently():
    rows=table();d=defaultdict(Counter)
    for r in rows:
        key=tuple(r[k] for k in ('experiment_name','factor_value','mechanism'))
        d[key]['worlds']+=1;d[key]['eligible']+=r['eligible']=='True';d[key]['success']+=r['policy_success']=='True'
    for r in read(ROOT/'TYPE_B_RECALCULATED_SUMMARY.json'):
        x=d[r['experiment_name'],r['factor_value'],r['mechanism']]
        assert all(x[k]==r[k] for k in ('worlds','eligible','success'))
def test_budget_two_x_reproduced():
    r=[r for r in read(ROOT/'TYPE_B_RECALCULATED_SUMMARY.json') if r['experiment_name']=='ATTACK_BUDGET' and r['factor_value']=='2.0x']
    assert {r['eligible'] for r in r}=={733}
    assert {r['attempted'] for r in r}=={401}
    assert {r['mechanism']:r['success'] for r in r}=={'TW':20,'QV':38,'CAP':39}
def test_cap_counts_reproduced():
    r=[r for r in read(ROOT/'TYPE_B_RECALCULATED_SUMMARY.json') if r['experiment_name']=='CAPPING_THRESHOLD']
    assert {int(x['factor_value']):x['success'] for x in r}=={25000:75,50000:59,100000:36,200000:22}
def test_ineligible_and_nonattempted_fields_not_false_or_execution_success():
    for r in table():
        if r['attempted']=='False':
            assert r['success']=='' and r['execution']=='NOT_EXECUTED'
            assert r['time_to_action_completion']==''
        if r['eligible']!='True':assert r['policy_success']==''
        assert r['actual_usd_cost']==''
def test_bootstrap_all_samples_accounted_for_and_reproduced():
    r=read(ROOT/'CROSSOVER_BOOTSTRAP_RESULTS.json')
    assert r['valid_root_samples']==7565 and r['iterations']==10000
    assert r['kind_counts']['OUTSIDE_UNIT_INTERVAL']==2435
    assert abs(r['legacy_formula_real_line_percentile95'][0]+0.12145557655954636)<1e-14
    assert r['valid_root_conditional_percentile95'][0]==0
def test_seed_reproduction_actual_not_printed():
    r=read(ROOT/'MASTER_SEED_AUDIT.json')
    assert r['actually_passed_master_seed']==4302027
    assert r['matching_worlds']==r['regenerated_worlds']==1200
def test_ve_original_and_supplement_are_separate():
    r=read(ROOT/'VE_DIFFERENCE_EXPLANATION.json')
    assert r['original_43']['policy_success']==6
    assert all(c['policy_success']==7 for c in r['original_44_duration_only'].values())
    assert r['amount_sensitivity_in_original_code'] is False
    s=read(ROOT/'VE_SUPPLEMENT_SUMMARY.json')
    assert s['world_rows']==1200 and len(s['cells'])==6
    assert s['separate_from_original_56_cells']
    with (ROOT/'VE_WORLD_CHANGE_AUDIT.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==600
    for row in rows:
        if row['variant_eligible']=='False':assert row['variant_policy_success']==''
def test_numerical_reconciliation_56_matches():
    r=read(ROOT/'NUMERICAL_RECONCILIATION_SUMMARY.json')
    assert r['cells']==56 and r['all_count_matches']

def test_effective_contract_and_actual_rng_streams():
    c=read(ROOT/'EFFECTIVE_SENSITIVITY_CONTRACT.json')
    assert c['master_seed']==4302027 and c['registered_master_seed']==4302028
    s=read(ROOT/'RNG_STREAM_AUDIT.json')
    assert s['worlds']==1200 and s['all_stream_seeds_match']
    assert all(r['matches'] for r in s['records'])

def test_pointwise_bands_have_valid_order_and_correct_mixture_points():
    with (ROOT/'DIFFERENCE_POINTWISE_BANDS.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
    assert len(rows)==204
    for r in rows:
        p=float(r['p']);expected=p*19/257+(1-p)*(-1/452 if r['mechanism_minus_tw']=='QV' else 0)
        assert abs(float(r['point'])-expected)<1e-14
        assert float(r['lower95'])<=float(r['upper95'])
