"""Exact toy/historical decisions and paired synthetic classroom experiments."""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
import gzip
import json
from pathlib import Path
import numpy as np
import pandas as pd
from qc1_v3.mechanism import ALPHAS, concentration, decide, evaluate, whale_index

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = {
    'new_dependency': dict(title='Giới hạn tạo phụ thuộc mới', prompt='Ba ví đều bỏ phiếu Thuận. Thử rút ví lớn nhất: kết quả có đổi không?',
        weights=[100, 60, 60], choices=[1, 1, 1], threshold=100, wallet_ids=['Ví A', 'Ví B', 'Ví C'], suggested_alpha='1/3'),
    'whale_decides': dict(title='Một ví lớn quyết định kết quả', prompt='Ví A nắm phần lớn VP. Liệu các ví còn lại có đủ để thông qua đề xuất?',
        weights=[120, 30, 20, 10], choices=[1, 1, 0, 1], threshold=100, wallet_ids=['Ví A', 'Ví B', 'Ví C', 'Ví D'], suggested_alpha='1'),
    'stall': dict(title='Giới hạn thấp làm đề xuất bị chặn', prompt='Giảm trần xuống 10%. Đề xuất không còn phụ thuộc ví lớn hay đã không thể thông qua?',
        weights=[100, 20], choices=[1, 1], threshold=100, wallet_ids=['Ví A', 'Ví B'], suggested_alpha='1/10'),
    'majority': dict(title='Phiếu Chống vẫn giữ nguyên VP', prompt='QC1 chỉ giới hạn đóng góp vào ngưỡng. So sánh đa số Thuận và Chống theo VP gốc.',
        weights=[100, 40, 40], choices=[1, 0, 0], threshold=50, wallet_ids=['Ví A', 'Ví B', 'Ví C'], suggested_alpha='1/2'),
}


def _decision(weights, choices, threshold, alpha, baseline=False, target=None):
    d = decide(weights, choices, threshold, alpha)
    without = decide([v for i,v in enumerate(weights) if i != target],
                     [c for i,c in enumerate(choices) if i != target], threshold, alpha) if target is not None else d
    return dict(passed=bool(d['passed']), majority=bool(d['majority']), threshold_met=bool(d['threshold_met']),
                raw_yes=float(d['yes']), raw_no=float(d['no']),
                effective_yes=float(d['yes'] if baseline else d['effective_yes']),
                pivotal=bool(d['passed'] != without['passed']))


def lesson_snapshot(card, alpha, removed_index=None):
    """Keep the original whale identity, including after removal; exact pass tests.

    Floats are display values only. No second whale is chosen when one is removed.
    An optional index removes one specified ballot without reallocating its VP.
    """
    a = Fraction(str(alpha))
    if not 0 < a <= 1:
        raise ValueError('α phải lớn hơn 0 và không quá 1.')
    w, c, t = list(card['weights']), list(card['choices']), card['threshold']
    decide(w,c,t,a)  # Validate before constructing UI values.
    ids = list(card.get('wallet_ids', [f'Ví {i+1}' for i in range(len(w))]))
    if len(ids) != len(w):
        raise ValueError('Danh sách ví và phiếu không khớp.')
    if removed_index is not None and (type(removed_index) is not int or not 0 <= removed_index < len(w)):
        raise ValueError('Chỉ số ví cần rút không hợp lệ.')
    j = whale_index(w)
    before = {'M0': _decision(w,c,t,'1',baseline=True,target=j), 'QC1': _decision(w,c,t,a,target=j)}
    kept = [i for i in range(len(w)) if i != removed_index]
    cw, cc = [w[i] for i in kept], [c[i] for i in kept]
    cj = kept.index(j) if j is not None and j in kept else None
    current = {'M0': _decision(cw,cc,t,'1',baseline=True,target=cj), 'QC1': _decision(cw,cc,t,a,target=cj)}
    cap = a * Fraction(str(t))
    wallets = [dict(wallet=str(ident), vp=float(v), choice=int(choice), removed=i == removed_index,
                    effective_m0=float(v) if choice == 1 and i != removed_index else 0.,
                    effective_qc1=float(min(Fraction(str(v)),cap)) if choice == 1 and i != removed_index else 0.)
               for i,(ident,v,choice) in enumerate(zip(ids,w,c))]
    b,q = before['M0'],before['QC1']
    transition = 'blocked' if b['passed'] and not q['passed'] else (
        'new_dependency' if not b['pivotal'] and q['pivotal'] else (
        'reduced_dependency' if b['pivotal'] and not q['pivotal'] else 'unchanged'))
    return dict(alpha=str(a), threshold=float(t), cap=float(cap), whale_index=j, removed_index=removed_index,
                wallets=wallets, before=before, current=current, transition=transition,
                scope='historical_fixed_ballots' if card.get('evidence') == 'B' else 'illustrative_example')


@lru_cache(maxsize=1)
def load_history():
    locations = [ROOT/'RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz',
                 ROOT/'RESEARCH_HANDOVER_V3/data/inherited/data/proposal_cards.json.gz']
    for path in locations:
        if path.exists():
            with gzip.open(path,'rt',encoding='utf-8') as f:
                return [p for p in json.load(f) if p.get('evidence') == 'B' and sum(p['weights']) > 0]
    return []


def replay_history(alpha, type='Tất cả', year=None):
    if alpha not in ALPHAS:
        raise ValueError('α không thuộc lưới nghiên cứu.')
    selected = [p for p in load_history() if (type in ('Tất cả','ALL') or p['type'] == type)
                and (year is None or int(p['year']) == int(year))]
    rows = []
    for p in selected:
        b = evaluate(p['weights'],p['choices'],p['threshold'],'1')
        q = evaluate(p['weights'],p['choices'],p['threshold'],alpha)
        rows.append(dict(id=p['id'],type=p['type'],year=p['year'],baseline_pass=bool(b['passed']),passed=bool(q['passed']),
                         baseline_pivotal=bool(b['withdrawal']),withdrawal=bool(q['withdrawal']),
                         blocked=bool(b['passed'] and not q['passed']),new_pivotal=bool(not b['withdrawal'] and q['withdrawal'])))
    frame = pd.DataFrame(rows,columns=['id','type','year','baseline_pass','passed','baseline_pivotal','withdrawal','blocked','new_pivotal'])
    summary = dict(n=len(selected),m0_pass=int(frame.baseline_pass.sum()),qc1_pass=int(frame.passed.sum()),
                   m0_pivotal=int(frame.baseline_pivotal.sum()),qc1_pivotal=int(frame.withdrawal.sum()),
                   blocked=int(frame.blocked.sum()),new_pivotal=int(frame.new_pivotal.sum()))
    return dict(cards=selected,rounds=frame,summary=summary,alpha=alpha,type=type,year=year)


def export_json(result):
    def clean(value):
        if isinstance(value,pd.DataFrame):
            return clean(value.to_dict('records'))
        if isinstance(value,dict):
            return {str(k):clean(v) for k,v in value.items()}
        if isinstance(value,(list,tuple,np.ndarray)):
            return [clean(v) for v in value]
        if isinstance(value,np.generic):
            return clean(value.item())
        if isinstance(value,Fraction):
            return str(value)
        if isinstance(value,float) and not np.isfinite(value):
            return None
        return value
    return json.dumps(clean(result),ensure_ascii=False,indent=2,allow_nan=False)

def run_live_abm(
    n_wallets: int,
    n_proposals: int,
    conc_level: str,
    part_level: str,
    yes_prob: float,
    threshold: int,
    alpha: str,
    response: float,
    seed: int,
) -> dict:
    """Run paired deterministic wallet-level ABM comparing M0 and QC1."""
    # Validate before allocating arrays; the legacy UI used to silently truncate
    # fractional counts and let invalid probabilities reach the random generator.
    from .batch import normalize_config
    checked = normalize_config(dict(n_wallets=n_wallets, n_proposals=n_proposals,
        concentrations=[conc_level], participations=[part_level], yes_prob=yes_prob,
        thresholds=[threshold], alphas=[alpha], responses=[response], seeds=[seed], abstain_prob=0))
    n_wallets, n_proposals = checked['n_wallets'], checked['n_proposals']
    threshold, alpha, seed = checked['thresholds'][0], checked['alphas'][0], checked['seeds'][0]
    # The six-point legacy curve intentionally remains the original classroom grid.
    if alpha not in ALPHAS:
        raise ValueError('Chọn α thuộc lưới sáu mức; dùng khảo sát hàng loạt để nhập α tùy chỉnh.')
    rng = np.random.default_rng(int(seed))
    sigma = {'Thấp': 0.85, 'Trung bình': 1.45, 'Cao': 2.15}[conc_level]
    base_p = {'Thấp': 0.30, 'Trung bình': 0.50, 'Cao': 0.72}[part_level]

    raw_vp = rng.lognormal(mean=0.0, sigma=sigma, size=int(n_wallets))
    # Keep the population budget independent of T and conserve VP exactly.
    total_pool = 3_000_000
    wallet_vp = rng.multinomial(total_pool, raw_vp / raw_vp.sum())
    order = np.argsort(-wallet_vp)
    wallet_vp = wallet_vp[order]
    wallet_ids = [f'Ví #{i + 1:02d}' for i in range(int(n_wallets))]

    # Wallet-specific propensity (heterogeneous agents)
    wallet_p = np.clip(rng.normal(base_p, 0.12, size=int(n_wallets)), 0.08, 0.95)
    wallet_y = np.clip(rng.normal(yes_prob, 0.15, size=int(n_wallets)), 0.10, 0.95)
    proposal_state = rng.bit_generator.state

    rounds_rows = []
    round_details = {}
    a_frac = float(Fraction(alpha))

    for prop_idx in range(1, int(n_proposals) + 1):
        u_part = rng.random(int(n_wallets))
        u_choice = rng.random(int(n_wallets))

        for mech_name, mech_alpha in (('M0', '1'), ('QC1', alpha)):
            if mech_name == 'QC1' and response != 0.0:
                loss = (np.minimum(wallet_vp, threshold) - np.minimum(wallet_vp, a_frac * threshold)) / np.maximum(wallet_vp, 1)
                eff_p = np.clip(wallet_p + response * loss, 0.0, 1.0)
            else:
                eff_p = wallet_p

            active = u_part < eff_p
            w_act = wallet_vp[active].tolist()
            c_act = (u_choice[active] < wallet_y[active]).astype(int).tolist()
            ids_act = [wallet_ids[i] for i, flag in enumerate(active) if flag]

            ev = evaluate(w_act, c_act, threshold, mech_alpha) if w_act else {
                'passed': False, 'majority': False, 'threshold_met': False,
                'yes': 0, 'no': 0, 'effective_yes': 0, 'withdrawal': False,
            }
            conc = concentration(w_act) if w_act else {'nakamoto': None, 'top1': 0, 'hhi': 0}

            rounds_rows.append({
                'Đề xuất': prop_idx,
                'Cơ chế': mech_name,
                'Ví tham gia': len(w_act),
                'Tổng Thuận': float(ev['yes']),
                'Tổng Chống': float(ev['no']),
                'VP tính ngưỡng': float(ev['yes'] if mech_name == 'M0' else ev['effective_yes']),
                'Thông qua': bool(ev['passed']),
                'Ví lớn quyết định': bool(ev['withdrawal']),
                'Nakamoto': conc['nakamoto'] or 0,
            })

            round_details[(prop_idx, mech_name)] = pd.DataFrame({
                'Ví': ids_act,
                'VP gốc': w_act,
                'Lựa chọn': ['Thuận (Yes)' if z == 1 else 'Chống (No)' for z in c_act],
                'VP tính ngưỡng': [
                    (float(v) if mech_name == 'M0' else min(float(v), float(Fraction(mech_alpha)) * threshold)) if z == 1 else 0.0
                    for v, z in zip(w_act, c_act)
                ],
            })

    rounds_df = pd.DataFrame(rounds_rows)

    # Sweep across all 6 ALPHAS on the exact same draws (when response==0) or current setup
    curve_rows = []
    for a_str in ALPHAS:
        af = float(Fraction(a_str))
        # Re-evaluate using cached M0-active stream or response-adjusted stream
        rng_sweep = np.random.default_rng(int(seed))
        rng_sweep.bit_generator.state = proposal_state
        pass_cnt, piv_cnt = 0, 0
        for _ in range(int(n_proposals)):
            up = rng_sweep.random(int(n_wallets))
            uc = rng_sweep.random(int(n_wallets))
            if a_str != '1' and response != 0.0:
                loss = (np.minimum(wallet_vp, threshold) - np.minimum(wallet_vp, af * threshold)) / np.maximum(wallet_vp, 1)
                ep = np.clip(wallet_p + response * loss, 0.0, 1.0)
            else:
                ep = wallet_p
            act = up < ep
            wa = wallet_vp[act].tolist()
            ca = (uc[act] < wallet_y[act]).astype(int).tolist()
            if wa:
                ev = evaluate(wa, ca, threshold, a_str)
                pass_cnt += int(ev['passed'])
                piv_cnt += int(ev['withdrawal'])
        curve_rows.append({
            'alpha': a_str,
            'pass_rate': pass_cnt / int(n_proposals),
            'pivotal_rate': piv_cnt / int(n_proposals),
        })

    return {
        'wallets': pd.DataFrame({'Ví': wallet_ids, 'VP gốc': wallet_vp}),
        'rounds': rounds_df,
        'details': round_details,
        'curve': pd.DataFrame(curve_rows),
        'threshold': threshold,
        'alpha': alpha,
        'n_proposals': int(n_proposals),
        'config': dict(n_wallets=int(n_wallets), n_proposals=int(n_proposals), conc_level=conc_level,
                       part_level=part_level, yes_prob=float(yes_prob), threshold=int(threshold),
                       alpha=alpha, response=float(response), seed=int(seed), total_vp=total_pool),
    }
