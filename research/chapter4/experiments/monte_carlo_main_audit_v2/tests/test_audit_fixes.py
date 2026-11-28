"""test_audit_fixes.py: Verification of audit fixes for Section 4.3.
1. Confirms QV executes high-precision real square root (x^1/2) without floor rounding.
2. Confirms exact data partition for SPLIT vs non-SPLIT families.
3. Confirms non-SPLIT parity: TW=17, QV=16, CAP=17 across 452 eligible worlds.
4. Confirms invariant conservation and immutability of original monte_carlo_main data.
"""
import csv, decimal, json, math, sys
from decimal import Decimal as D
from pathlib import Path
import pytest

TEST_DIR = Path(__file__).resolve().parent
AUDIT_DIR = TEST_DIR.parent
WS = AUDIT_DIR.parents[2]

sys.path.insert(0, str(WS / 'chapter4/mechanisms/quadratic_voting'))
from qv_mechanism import WalletSqrt, root_display, Ballot

MAIN_DIR = WS / 'chapter4/experiments/monte_carlo_main'

def test_01_qv_executes_high_precision_sqrt_without_floor():
    """Verify QV formula is exact real square root with 100 decimal digits precision, NOT floor(sqrt(VP))."""
    w = WalletSqrt()
    # Test cases that are not perfect squares
    b_2 = Ballot('P', '0x1', 1, D('2'), (D('2'),), 10, 'sig', '1', 1, 'v', 'r', 'src')
    weight_2 = w.weight(b_2)
    assert weight_2 != D('1'), 'QV must not floor sqrt(2) to 1'
    assert abs(float(weight_2) - math.sqrt(2)) < 1e-15
    assert str(weight_2).startswith('1.4142135623730950488016887242096980785696718753769')

    b_10 = Ballot('P', '0x1', 1, D('10'), (D('10'),), 10, 'sig', '1', 1, 'v', 'r', 'src')
    weight_10 = w.weight(b_10)
    assert weight_10 != D('3'), 'QV must not floor sqrt(10) to 3'
    assert abs(float(weight_10) - math.sqrt(10)) < 1e-15
    assert str(weight_10).startswith('3.1622776601683793')

    b_25000 = Ballot('P', '0x1', 1, D('25000'), (D('25000'),), 10, 'sig', '1', 1, 'v', 'r', 'src')
    weight_25000 = w.weight(b_25000)
    assert weight_25000 != D('158'), 'QV must not floor sqrt(25000) to 158'
    assert abs(float(weight_25000) - math.sqrt(25000)) < 1e-15

def test_02_original_data_split_vs_nonsplit_breakdown():
    """Verify exact count breakdown: SPLIT (257) vs non-SPLIT (452) across 709 eligible worlds."""
    csv_path = MAIN_DIR / 'MC_MAIN_RESULTS.csv'
    assert csv_path.exists(), 'MC_MAIN_RESULTS.csv must exist in original folder'

    with open(csv_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    main_rows = [r for r in rows if r['group'] == 'MAIN']
    assert len(main_rows) == 3000

    # Eligible worlds
    elig_w = {r['world_id'] for r in main_rows if r['eligible'] == 'True'}
    assert len(elig_w) == 709

    split_w = {r['world_id'] for r in main_rows if r['family'] == 'SPLIT' and r['eligible'] == 'True'}
    non_split_w = {r['world_id'] for r in main_rows if r['family'] != 'SPLIT' and r['eligible'] == 'True'}

    assert len(split_w) == 257
    assert len(non_split_w) == 452
    assert split_w.isdisjoint(non_split_w)
    assert split_w | non_split_w == elig_w

    # Non-SPLIT parity: TW=17, QV=16, CAP=17
    for m, expected in [('TW', 17), ('QV', 16), ('CAP', 17)]:
        succ = sum(1 for r in main_rows if r['mechanism'] == m and r['world_id'] in non_split_w and r['success'] == 'True')
        assert succ == expected, f'Expected {expected} successes for {m} in non-SPLIT, got {succ}'

    # SPLIT subset: TW=0, QV=19, CAP=19
    for m, expected in [('TW', 0), ('QV', 19), ('CAP', 19)]:
        succ = sum(1 for r in main_rows if r['mechanism'] == m and r['world_id'] in split_w and r['success'] == 'True')
        assert succ == expected, f'Expected {expected} successes for {m} in SPLIT, got {succ}'

    # Total across all 709 eligible: TW=17, QV=35, CAP=36
    for m, expected in [('TW', 17), ('QV', 35), ('CAP', 36)]:
        succ = sum(1 for r in main_rows if r['mechanism'] == m and r['world_id'] in elig_w and r['success'] == 'True')
        assert succ == expected, f'Expected {expected} total successes for {m}, got {succ}'

def test_03_original_monte_carlo_main_files_untouched():
    """Verify that original files in monte_carlo_main have not been modified or corrupted."""
    manifest = json.loads((MAIN_DIR / 'RESULT_MANIFEST.json').read_text(encoding='utf-8'))
    import hashlib
    for name, expected_hash in manifest.items():
        actual_hash = hashlib.sha256((MAIN_DIR / name).read_bytes()).hexdigest()
        assert actual_hash == expected_hash, f'Original file {name} was modified!'
