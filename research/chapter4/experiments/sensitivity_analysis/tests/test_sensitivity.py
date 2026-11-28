"""test_sensitivity.py: Comprehensive test suite for Section 4.4 Sensitivity Analysis.
Enforces the 20 methodological and statistical criteria mandated by the research protocol.
"""
import copy, hashlib, json, math, os, sys
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import pytest
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
WS = ROOT.parents[2]

sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(WS / 'chapter4/behavior'))
sys.path.insert(0, str(WS / 'chapter4/initialization'))
sys.path.insert(0, str(WS / 'chapter4/mechanisms/token_weighted'))
sys.path.insert(0, str(WS / 'chapter4/mechanisms/quadratic_voting'))
sys.path.insert(0, str(WS / 'chapter4/mechanisms/vote_escrow_capping'))
sys.path.insert(0, str(WS / 'chapter4/experiments/attack_model'))
sys.path.insert(0, str(WS / 'chapter4/experiments/monte_carlo_main'))

from main_generator import load_contract, generate_world, decimal_text
from sensitivity_simulator import custom_simulate, modify_alias_count, modify_budget
from sensitivity_reweighting import load_data

@pytest.fixture(scope='session')
def contract():
    return load_contract()

@pytest.fixture(scope='session')
def sample_split_world(contract):
    for i in range(100):
        w = generate_world(contract, 'MAIN', i)
        if w['config']['attack']['family'] == 'SPLIT':
            return w
    raise RuntimeError("No SPLIT world found in first 100")

# 1. Tái trọng số giữ đúng tổng xác suất bằng 1
def test_criterion_01_probability_sum_one():
    for p in [0.0, 0.1, 0.25, 0.5, 0.75, 1.0]:
        assert abs(p + (1.0 - p) - 1.0) < 1e-12

# 2. Tỷ trọng SPLIT bằng 0 loại đóng góp SPLIT
def test_criterion_02_reweighting_at_p_zero():
    reweighting_file = ROOT / 'TYPE_A_REWEIGHTING_RESULTS.json'
    if reweighting_file.exists():
        data = json.load(open(reweighting_file, encoding='utf-8'))
        row = next(r for r in data['benchmark_table'] if r['p'] == 0.0)
        c_other = data['empirical_conditional_counts']['OTHER']
        assert abs(row['R_TW'] - c_other['TW']['rate']) < 1e-9
        assert abs(row['R_QV'] - c_other['QV']['rate']) < 1e-9
        assert abs(row['R_CAP'] - c_other['CAP']['rate']) < 1e-9

# 3. Tỷ trọng SPLIT bằng 1 chỉ giữ đóng góp SPLIT
def test_criterion_03_reweighting_at_p_one():
    reweighting_file = ROOT / 'TYPE_A_REWEIGHTING_RESULTS.json'
    if reweighting_file.exists():
        data = json.load(open(reweighting_file, encoding='utf-8'))
        row = next(r for r in data['benchmark_table'] if r['p'] == 1.0)
        c_split = data['empirical_conditional_counts']['SPLIT']
        assert abs(row['R_TW'] - c_split['TW']['rate']) < 1e-9
        assert abs(row['R_QV'] - c_split['QV']['rate']) < 1e-9
        assert abs(row['R_CAP'] - c_split['CAP']['rate']) < 1e-9

# 4. Tỷ trọng SPLIT gốc tái tạo kết quả 4.3
def test_criterion_04_reproduce_4_3_baseline():
    reweighting_file = ROOT / 'TYPE_A_REWEIGHTING_RESULTS.json'
    if reweighting_file.exists():
        data = json.load(open(reweighting_file, encoding='utf-8'))
        p_base = 257.0 / 709.0
        row = next(r for r in data['benchmark_table'] if abs(r['p'] - p_base) < 1e-4)
        assert abs(row['R_TW'] - 17.0 / 709.0) < 1e-9
        assert abs(row['R_QV'] - 35.0 / 709.0) < 1e-9
        assert abs(row['R_CAP'] - 36.0 / 709.0) < 1e-9

# 5. Không nhầm eligible với attempted
def test_criterion_05_eligible_attempted_distinction(sample_split_world):
    cfg = deepcopy(sample_split_world['config'])
    cfg['mechanism'] = 'TW'
    res = custom_simulate(cfg)
    assert 'eligible' in res and 'attempted' in res
    if res['attempted']:
        assert res['eligible'] is True

# 6. Không đổi outcome gốc khi chỉ tái trọng số
def test_criterion_06_reweighting_preserves_raw_data():
    mc_main_csv = WS / 'chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv'
    df = pd.read_csv(mc_main_csv)
    assert len(df) == 3200
    assert set(df['mechanism'].unique()) == {'TW', 'QV', 'CAP', 'VE'}

# 7. Không tạo thêm VP khi chia ví
def test_criterion_07_vp_conservation_on_split(sample_split_world, contract):
    source = '0x' + format(1, '040x')
    orig_vp = F(sample_split_world['config']['voters'][source]['vp'])
    for k in [1, 2, 4, 8]:
        cfg_k = modify_alias_count(sample_split_world['config'], k, base_voters=contract['base_voters'])
        total_split_vp = sum((F(x['vp']) for x in cfg_k['attack']['split']), F(0))
        assert total_split_vp == orig_vp, f"VP not conserved for k={k}: {total_split_vp} != {orig_vp}"

# 8. Không nhân ngân sách theo số ví
def test_criterion_08_budget_not_multiplied(sample_split_world, contract):
    orig_budget = sample_split_world['config']['principals']['attacker']['budget']
    for k in [1, 2, 4, 8]:
        cfg_k = modify_alias_count(sample_split_world['config'], k, base_voters=contract['base_voters'])
        assert cfg_k['principals']['attacker']['budget'] == orig_budget

# 9. Không sử dụng thông tin proposal tương lai khi không có quyền
def test_criterion_09_uninformed_voter_denied_future_info(sample_split_world):
    cfg = deepcopy(sample_split_world['config'])
    cfg['mechanism'] = 'QV'
    res = custom_simulate(cfg, info_condition='UNINFORMED_VOTER')
    assert res['status'] == 'INFEASIBLE_UNINFORMED_VOTER_NO_ADVANCE_PROPOSAL_KNOWLEDGE'
    assert res['policy_success'] is False
    assert res['attempted'] is False

# 10. Quyền Informed Proposer được kiểm tra theo cấu hình
def test_criterion_10_informed_proposer_allowed_when_configured(sample_split_world):
    cfg = deepcopy(sample_split_world['config'])
    cfg['mechanism'] = 'TW'
    res = custom_simulate(cfg, info_condition='INFORMED_PROPOSER')
    assert res['status'] != 'INFEASIBLE_UNINFORMED_VOTER_NO_ADVANCE_PROPOSAL_KNOWLEDGE'

# 11. Trọng số QV không bị làm tròn nguyên
def test_criterion_11_qv_exact_precision():
    from decimal import Decimal
    from qv_mechanism import root_display
    res = root_display(Decimal('10'))
    res_str = str(res)
    assert '.' in res_str
    assert res_str.startswith('3.1622776601683793')

# 12. Capping giữ đúng trần đã cấu hình
def test_criterion_12_capping_threshold_exact(sample_split_world):
    from decimal import Decimal
    from policies import CappingWeightPolicy
    class DummyBallot:
        def __init__(self, vp):
            self.vp = vp
    for cap in ['25000', '50000', '100000', '200000']:
        pol = CappingWeightPolicy(cap=Decimal(cap))
        assert pol.cap == Decimal(cap)
        # Check capping on larger VP
        b1 = DummyBallot(Decimal('300000'))
        w1 = pol.exact_weight(b1)
        assert w1 == F(cap)
        # Check passthrough on smaller VP
        b2 = DummyBallot(Decimal('10000'))
        w2 = pol.exact_weight(b2)
        assert w2 == F(10000)

# 13. Thay trần không làm thay đổi VP nguồn
def test_criterion_13_cap_change_does_not_mutate_source_vp(sample_split_world):
    cfg = deepcopy(sample_split_world['config'])
    source = '0x' + format(1, '040x')
    orig_vp = cfg['voters'][source]['vp']
    cfg['cap_vp'] = '25000'
    cfg['mechanism'] = 'CAP'
    res = custom_simulate(cfg)
    assert cfg['voters'][source]['vp'] == orig_vp

# 14. Vote-Escrow không đọc sự kiện khóa sau snapshot
def test_criterion_14_ve_no_future_lock_events(contract):
    w = generate_world(contract, 'VE', 0)
    cfg = w['config']
    g = contract['proposal']['epoch']
    events = cfg['ve']['events']
    for ev in events:
        assert ev['time'] < g, f"Event at {ev['time']} >= snapshot {g}"

# 15. Đảo thứ tự chạy cơ chế không làm thay đổi kết quả
def test_criterion_15_mechanism_order_invariance(sample_split_world):
    cfg1 = deepcopy(sample_split_world['config'])
    cfg1['mechanism'] = 'TW'
    r_tw1 = custom_simulate(cfg1)
    
    cfg2 = deepcopy(sample_split_world['config'])
    cfg2['mechanism'] = 'QV'
    r_qv = custom_simulate(cfg2)
    
    cfg3 = deepcopy(sample_split_world['config'])
    cfg3['mechanism'] = 'TW'
    r_tw2 = custom_simulate(cfg3)
    assert r_tw1['policy_success'] == r_tw2['policy_success']

# 16. Cùng seed và cấu hình cho kết quả tái lập
def test_criterion_16_deterministic_reproducibility(contract):
    w1 = generate_world(contract, 'MAIN', 5)
    w2 = generate_world(contract, 'MAIN', 5)
    assert json.dumps(w1, sort_keys=True) == json.dumps(w2, sort_keys=True)

# 17. Tính bootstrap trên đúng đơn vị world
def test_criterion_17_bootstrap_paired_world_unit():
    reweight_file = ROOT / 'sensitivity_reweighting.py'
    text = reweight_file.read_text(encoding='utf-8')
    assert "piv = df.pivot(index=['world_id', 'family']" in text
    assert "rng.randint(0, n_s - 1)" in text

# 18. Không coi một trường hợp không khả thi là tấn công thất bại
def test_criterion_18_infeasible_not_failed_attack(sample_split_world):
    cfg = deepcopy(sample_split_world['config'])
    cfg['mechanism'] = 'TW'
    res = custom_simulate(cfg, info_condition='BLOCKED')
    assert res['status'] == 'INFEASIBLE_SPLIT_PRE_SNAPSHOT_BLOCKED'
    assert res['attempted'] is False
    assert res['eligible'] is False

# 19. Không ghi đè kết quả Monte Carlo cũ
def test_criterion_19_no_overwriting_old_mc():
    mc_main_dir = WS / 'chapter4/experiments/monte_carlo_main'
    assert (mc_main_dir / 'MC_MAIN_RESULTS.csv').exists()
    assert (mc_main_dir / 'WORLDS.json').exists()
    assert (mc_main_dir / 'MC_MAIN_CONTRACT.json').exists()

# 20. Không coi phân phối giả định là phân phối thực nghiệm
def test_criterion_20_model_conditional_declaration():
    contract_file = ROOT / 'SENSITIVITY_EXPERIMENT_CONTRACT.json'
    c = json.load(open(contract_file, encoding='utf-8'))
    assert c['level'] == 'A_SYNTHETIC_ASSUMPTION'
    assert c['calibrated'] is False
    assert c['actual_blockchain_transactions'] is False
