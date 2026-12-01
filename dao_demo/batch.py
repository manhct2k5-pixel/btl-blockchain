"""Prespecified classroom sensitivity extension; does not replace the V3 ABM.

Integer VP and rational alpha permit exact vectorized threshold comparisons.
Random streams depend on seed only, never on T, alpha or response strength.
"""
from __future__ import annotations

from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from itertools import product
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
import math
import platform
from importlib.metadata import version

import numpy as np
import pandas as pd

from .engine import export_json

LEVELS = ['Thấp', 'Trung bình', 'Cao']
HISTORICAL_T = {500_000: 'POI · giai đoạn có căn cứ cấp B trong V3',
                1_000_000: 'Draft · quy tắc lịch sử cấp B',
                6_000_000: 'Governance · quy tắc lịch sử cấp B'}
DEFAULT_CONFIG = dict(thresholds=list(HISTORICAL_T),
    alphas=['1', '1/2', '1/3', '1/4', '1/5', '1/10'],
    concentrations=LEVELS.copy(), participations=LEVELS.copy(), responses=[0.0],
    n_wallets=35, n_proposals=20, total_vp=12_000_000,
    yes_prob=.68, abstain_prob=.05, seeds=list(range(2026, 2036)), ci_resamples=1000)
DATA = Path(__file__).parent / 'data'
GROUP = ['threshold', 'alpha', 'concentration', 'participation', 'response']
COUNTS = ['m0_pass', 'qc1_pass', 'm0_pivotal', 'qc1_pivotal', 'blocked',
          'new_pivotal', 'lost_pivotal_blocked', 'lost_pivotal_other', 'identity_changed']


def _integer(value, name, low, high):
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f'{name}: cần số nguyên.')
    try:
        parsed = Fraction(str(value))
    except (ValueError, ZeroDivisionError, TypeError) as exc:
        raise ValueError(f'{name}: cần số nguyên.') from exc
    if parsed.denominator != 1 or not low <= parsed <= high:
        raise ValueError(f'{name}: cần số nguyên trong [{low:,}, {high:,}].')
    return int(parsed)


def _items(value):
    return [p.strip() for p in value.split(',') if p.strip()] if isinstance(value, str) else list(value)


def normalize_config(config=None):
    c = deepcopy(DEFAULT_CONFIG)
    if config:
        unknown = set(config) - set(c)
        if unknown:
            raise ValueError('Tham số không được hỗ trợ: ' + ', '.join(sorted(unknown)))
        c.update(deepcopy(config))
    try:
        c['thresholds'] = list(dict.fromkeys(_integer(t, 'T', 0, 10**9) for t in _items(c['thresholds'])))
        alphas = [Fraction(str(a).strip()) for a in _items(c['alphas'])]
        if any(not 0 < a <= 1 or a.denominator > 10**6 for a in alphas):
            raise ValueError('α phải thuộc (0,1], mẫu số không quá 1.000.000; dùng 1/3 thay cho số thập phân dài.')
        c['alphas'] = list(dict.fromkeys(map(str, alphas)))
        for key in ['concentrations', 'participations']:
            c[key] = list(dict.fromkeys(_items(c[key])))
            if any(v not in LEVELS for v in c[key]):
                raise ValueError('Mức tập trung/tham gia phải là Thấp, Trung bình hoặc Cao.')
        responses = _items(c['responses'])
        if any(isinstance(v, (bool, np.bool_)) for v in responses):
            raise ValueError('Phản ứng hành vi phải là số trong [-1,1].')
        c['responses'] = list(dict.fromkeys(float(v) for v in responses))
        if any(not math.isfinite(v) or not -1 <= v <= 1 for v in c['responses']):
            raise ValueError('Phản ứng hành vi phải là số hữu hạn trong [-1,1].')
        c['seeds'] = list(dict.fromkeys(_integer(v, 'Seed', 0, 2**32-1) for v in _items(c['seeds'])))
        for key in ['thresholds', 'alphas', 'concentrations', 'participations', 'responses', 'seeds']:
            if not c[key]:
                raise ValueError(f'Danh sách {key} không được rỗng.')
        if len(c['thresholds']) > 12 or len(c['alphas']) > 12 or len(c['seeds']) > 1000 or len(c['responses']) > 7:
            raise ValueError('Tối đa 12 T, 12 α, 1.000 seed và 7 mức phản ứng.')
        for key, lo, hi in [('n_wallets', 1, 500), ('n_proposals', 1, 2000),
                            ('total_vp', 1, 10**9), ('ci_resamples', 100, 5000)]:
            c[key] = _integer(c[key], key, lo, hi)
        for key in ['yes_prob', 'abstain_prob']:
            if isinstance(c[key], (bool, np.bool_)):
                raise ValueError('Xác suất phải là số trong [0,1].')
            c[key] = float(c[key])
            if not math.isfinite(c[key]) or not 0 <= c[key] <= 1:
                raise ValueError('Xác suất phải là số hữu hạn trong [0,1].')
        if c['yes_prob'] + c['abstain_prob'] > 1:
            raise ValueError('Xác suất Thuận + phiếu trắng không được vượt 1.')
    except (TypeError, ZeroDivisionError, OverflowError) as exc:
        raise ValueError('Cấu hình không hợp lệ; kiểm tra danh sách, số và phân số.') from exc
    size = workload(c)
    if size['proposal_rows'] > 2_000_000 or size['wallet_evaluations'] > 150_000_000:
        raise ValueError('Lượt chạy quá lớn: tối đa 2 triệu dòng và 150 triệu phép tính ví. Giảm số seed/đề xuất/tổ hợp.')
    return c


def workload(config):
    contexts = len(config['concentrations']) * len(config['participations']) * len(config['responses'])
    cells = len(config['thresholds']) * len(config['alphas'])
    rows = contexts * cells * len(config['seeds']) * config['n_proposals']
    return dict(proposal_rows=rows, wallet_evaluations=rows*config['n_wallets'],
                scenario_count=contexts, cells=cells, seeds=len(config['seeds']))


def exact_vector_measure(weights, choices, threshold, alpha='1', reference=None):
    """choices is proposal×wallet, -1 absent,0 No,1 Yes,2 abstain.

    Each withdrawal keeps the full-ballot whale fixed. reference optionally
    measures withdrawal of the baseline address (diagnostic, not main metric).
    """
    w = np.asarray(weights)
    votes = np.asarray(choices)
    if w.ndim != 1 or votes.ndim != 2 or votes.shape[1] != len(w):
        raise ValueError('Kích thước phiếu không hợp lệ.')
    if w.dtype.kind not in 'iu' or np.any(w < 0) or sum(map(int, w)) > 10**9:
        raise ValueError('Bộ tính nhanh cần VP nguyên không âm, tổng không quá 1 tỷ.')
    if votes.dtype.kind not in 'iu' or np.any(~np.isin(votes, [-1, 0, 1, 2])):
        raise ValueError('Mã phiếu không hợp lệ.')
    t = _integer(threshold, 'T', 0, 10**9)
    a = Fraction(str(alpha))
    if not 0 < a <= 1 or a.denominator > 10**6:
        raise ValueError('α không hợp lệ.')
    w = w.astype(np.int64)
    yes, no, active = votes == 1, votes == 0, votes >= 0
    raw_yes, raw_no = yes @ w, no @ w
    scaled = np.minimum(w*a.denominator, a.numerator*t)
    effective = yes @ scaled
    passed = (raw_yes > raw_no) & (effective >= t*a.denominator)
    participating = active @ w
    if len(w):
        active_w = np.where(active, w[None, :], -1)
        whale = active_w.argmax(axis=1)
        largest = active_w[np.arange(len(votes)), whale]
        whale = np.where((participating > 0) & (largest*10 >= participating), whale, -1)
    else:
        whale = np.full(len(votes), -1, dtype=int)

    def without(target):
        target = np.asarray(target, dtype=int)
        if target.shape != (len(votes),) or np.any(target < -1) or np.any(target >= len(w)):
            raise ValueError('Ví tham chiếu không hợp lệ.')
        if not len(w):
            return passed.copy()
        safe = np.maximum(target, 0)
        present = (target >= 0) & active[np.arange(len(votes)), safe]
        wy = present & yes[np.arange(len(votes)), safe]
        wn = present & no[np.arange(len(votes)), safe]
        return ((raw_yes - wy*w[safe]) > (raw_no - wn*w[safe])) & (
            effective - wy*scaled[safe] >= t*a.denominator)

    withdrawal = without(whale)
    ref_without = without(whale if reference is None else reference)
    return dict(passed=passed, pivotal=passed != withdrawal, without=withdrawal,
                reference_pivotal=passed != ref_without, whale=whale,
                raw_yes=raw_yes, raw_no=raw_no,
                effective_yes=effective/a.denominator, participating_vp=participating)


def _rates(row):
    n = row['n']
    baseline = row['m0_pivotal']
    r = 1 - row['qc1_pivotal']/baseline if baseline else np.nan
    loss = (row['m0_pass']-row['qc1_pass'])/n
    # Exact counts establish gates, including R=20% and L=5pp boundaries.
    h1 = bool(baseline and 5*row['qc1_pivotal'] <= 4*baseline)
    h2 = bool(20*(row['m0_pass']-row['qc1_pass']) <= n)
    return dict(R=r, L=loss, h1=h1, h2_proxy=h2, joint=h1 and h2)


def _bootstrap(group, config):
    if len(group) < 2:
        return dict(R_low=np.nan, R_high=np.nan, L_low=np.nan, L_high=np.nan,
                    h1_margin_low=np.nan, h1_margin_high=np.nan, mc_supported=False)
    # Identical resampling indices for every cell of the same seed list.
    rng = np.random.default_rng(np.random.SeedSequence([932871, *config['seeds']]))
    ix = rng.integers(0, len(group), (config['ci_resamples'], len(group)))
    values = group[['n','m0_pass','qc1_pass','m0_pivotal','qc1_pivotal']].to_numpy(float)
    draws = values[ix].sum(axis=1)
    n, bp, qp, bv, qv = draws.T
    rr = np.divide(bv-qv, bv, out=np.full(len(bv), np.nan), where=bv > 0)
    ll = (bp-qp)/n
    margin = (.8*bv-qv)/n
    rci = np.quantile(rr[np.isfinite(rr)], [.025, .975]) if np.isfinite(rr).all() else [np.nan, np.nan]
    lci, mci = np.quantile(ll, [.025, .975]), np.quantile(margin, [.025, .975])
    return dict(R_low=rci[0], R_high=rci[1], L_low=lci[0], L_high=lci[1],
                h1_margin_low=mci[0], h1_margin_high=mci[1],
                mc_supported=bool(np.isfinite(rci).all() and mci[0] >= 0 and lci[1] <= .05))


def summarize(seed_results, config):
    scenarios = []
    for key, group in seed_results.groupby(GROUP, sort=False, dropna=False):
        sums = group[['n']+COUNTS].sum().to_dict()
        row = {**dict(zip(GROUP, key)), **sums, **_rates(sums)}
        for count in COUNTS[:4]:
            row[count+'_rate'] = sums[count]/sums['n']
        row.update(n_seeds=len(group), defined=bool(sums['m0_pivotal']),
                   seed_joint_fraction=float(group.joint.mean()),
                   mean_participating_vp=float(group.mean_participating_vp.mean()),
                   t_available_ratio=float(group.t_available_ratio.iloc[0]))
        row['t_participating_ratio'] = row['threshold']/row['mean_participating_vp'] if row['mean_participating_vp'] else np.nan
        row.update(_bootstrap(group, config))
        scenarios.append(row)
    sf = pd.DataFrame(scenarios)
    cells = []
    for (t, a), group in sf.groupby(['threshold', 'alpha'], sort=False):
        defined, h1, h2 = bool(group.defined.all()), bool(group.h1.all()), bool(group.h2_proxy.all())
        row = dict(threshold=t, alpha=a, n_scenarios=len(group), n_defined=int(group.defined.sum()),
                   n_joint=int(group.joint.sum()), worst_R=group.R.min() if defined else np.nan,
                   worst_L=group.L.max(), h1_all=h1, h2_all=h2,
                   feasible=defined and h1 and h2,
                   status='gray' if not defined else 'green' if h1 and h2 else 'amber' if h1 or h2 else 'red',
                   mc_supported_all=bool(defined and group.mc_supported.all()),
                   min_seed_joint_fraction=float(group.seed_joint_fraction.min()))
        for col in COUNTS[4:]:
            row[col] = int(group[col].sum())
        for col in ['m0_pass_rate','qc1_pass_rate','m0_pivotal_rate','qc1_pivotal_rate']:
            row['mean_'+col] = float(group[col].mean())
        cells.append(row)
    cf = pd.DataFrame(cells)
    recommendations = []
    for t, group in cf.groupby('threshold', sort=False):
        selected = group[group.feasible]
        undefined = int((group.status == 'gray').sum())
        options = ', '.join(selected.alpha.tolist())
        if len(selected):
            conclusion = f'Các mức α rời rạc {options} đáp ứng đồng thời H1 và chỉ tiêu đại diện H2 trong mọi kịch bản đã chọn; chưa suy ra khoảng liên tục hoặc tối ưu cho DAO.'
        elif undefined:
            conclusion = 'Chưa đủ điều kiện đánh giá toàn bộ lưới: có kịch bản M0 không có ví lớn quyết định, nên mức giảm tương đối R không xác định. Chưa tìm thấy mức đủ điều kiện trong các ô còn lại.'
        else:
            conclusion = 'Không tìm được Alpha phù hợp trong phạm vi khảo sát: không mức nào đồng thời đạt giảm phụ thuộc ≥20% và giảm thông qua ≤5 điểm phần trăm trong mọi kịch bản.'
        stability = ('Tất cả phương án khả thi có khoảng Monte Carlo hỗ trợ ở mọi kịch bản.'
                     if len(selected) and selected.mc_supported_all.all()
                     else 'Chưa có phương án khả thi được khoảng Monte Carlo hỗ trợ ở mọi kịch bản; xem chi tiết seed và khoảng bất định.')
        recommendations.append(dict(threshold=t, feasible_alphas=options, n_feasible=len(selected),
            n_undefined_cells=undefined, n_scenarios=int(group.n_scenarios.max()),
            conclusion=conclusion, stability=stability))
    rf = pd.DataFrame(recommendations)
    return sf, cf, rf


def run_batch(config=None, progress=None):
    c = normalize_config(config)
    seed_rows, round_frames = [], []
    jobs = len(c['seeds'])*len(c['concentrations'])*len(c['participations'])*len(c['thresholds'])*len(c['responses'])*len(c['alphas'])
    completed = 0
    for seed in c['seeds']:
        streams = np.random.SeedSequence(seed).spawn(4)
        z = np.random.default_rng(streams[0]).normal(size=c['n_wallets'])
        latent = np.random.default_rng(streams[1]).normal(size=(2, c['n_wallets']))
        rng = np.random.default_rng(streams[2])
        u_part = rng.random((c['n_proposals'], c['n_wallets']))
        u_vote = rng.random((c['n_proposals'], c['n_wallets']))
        draw_hash = sha256(u_part.tobytes()+u_vote.tobytes()).hexdigest()[:16]
        wallet_y = np.clip(c['yes_prob'] + .15*latent[1], 0, 1-c['abstain_prob'])
        ballot = np.where(u_vote < wallet_y, 1, np.where(u_vote < wallet_y+c['abstain_prob'], 2, 0))
        for conc in c['concentrations']:
            sigma = dict(zip(LEVELS, [.85, 1.45, 2.15]))[conc]
            mass = np.exp(sigma*z)
            w = np.random.default_rng(streams[3]).multinomial(c['total_vp'], mass/mass.sum())
            for part in c['participations']:
                p = np.clip(dict(zip(LEVELS, [.30,.50,.72]))[part] + .12*latent[0], .08, .95)
                baseline_votes = np.where(u_part < p, ballot, -1)
                for t in c['thresholds']:
                    b = exact_vector_measure(w, baseline_votes, t)
                    for response, alpha in product(c['responses'], c['alphas']):
                        a = Fraction(alpha)
                        # Participation-only sensitivity; no VP transfer or added VP.
                        delta = (np.minimum(w,t)-np.minimum(w,float(a*t)))/np.maximum(w,1)
                        adjusted_p = np.clip(p+response*delta, 0, 1)
                        votes = np.where(u_part < adjusted_p, ballot, -1)
                        q = exact_vector_measure(w, votes, t, alpha, reference=b['whale'])
                        blocked = b['passed'] & ~q['passed']
                        new = ~b['pivotal'] & q['pivotal']
                        lost = b['pivotal'] & ~q['pivotal']
                        flags = dict(m0_pass=b['passed'], qc1_pass=q['passed'],
                            m0_pivotal=b['pivotal'], qc1_pivotal=q['pivotal'], blocked=blocked,
                            new_pivotal=new, lost_pivotal_blocked=lost & blocked,
                            lost_pivotal_other=lost & ~blocked, identity_changed=b['whale'] != q['whale'])
                        labels = dict(threshold=t, alpha=alpha, concentration=conc, participation=part,
                                      response=response, seed=seed)
                        row = dict(**labels, n=c['n_proposals'], **{k:int(v.sum()) for k,v in flags.items()},
                            mean_participating_vp=float(b['participating_vp'].mean()),
                            t_available_ratio=t/c['total_vp'])
                        row['t_participating_ratio'] = t/row['mean_participating_vp'] if row['mean_participating_vp'] else np.nan
                        row.update(_rates(row))
                        seed_rows.append(row)
                        round_frames.append(pd.DataFrame({**labels, 'proposal':np.arange(1,c['n_proposals']+1),
                            **flags, 'm0_whale':b['whale'], 'qc1_whale':q['whale'],
                            'qc1_reference_pivotal':q['reference_pivotal'],
                            'm0_yes':b['raw_yes'], 'm0_no':b['raw_no'], 'qc1_yes':q['raw_yes'],
                            'qc1_no':q['raw_no'], 'qc1_effective_yes':q['effective_yes'],
                            'm0_participating_vp':b['participating_vp'],
                            'qc1_participating_vp':q['participating_vp'], 'paired_draw_hash':draw_hash}))
                        completed += 1
                        if progress and (completed % max(1,jobs//100) == 0 or completed == jobs):
                            progress(completed, jobs, f'T={t:,} · α={alpha} · seed={seed}')
    seeds = pd.DataFrame(seed_rows)
    scenarios, cells, recommendations = summarize(seeds, c)
    return dict(config=c, seed_results=seeds, scenario_results=scenarios, cells=cells,
                recommendations=recommendations, rounds=pd.concat(round_frames, ignore_index=True),
                conclusion=[f"T={r.threshold:,.0f} VP: {r.conclusion}" for r in recommendations.itertuples()],
                metadata=dict(model='classroom_T_alpha_extension_v1', source='active_run',
                    python=platform.python_version(),
                    packages={name:version(name) for name in ['numpy','pandas','streamlit','plotly']},
                    source_sha256={name:sha256((Path(__file__).parents[1]/name).read_bytes()).hexdigest()
                                   for name in ['dao_demo/batch.py','dao_demo/engine.py','qc1_v3/mechanism.py']},
                    uncertainty='95% paired seed bootstrap; Monte Carlo only; no multiplicity adjustment',
                    normal_proposal_labels=False, historical_rules_grade='B',
                    whale_policy='Largest participating wallet >=10% per mechanism; fixed before withdrawal. Response can change identity; same-M0-address diagnostic also exported.',
                    pairing='Seed-only population/propensity/ballot substreams; T/alpha/response never reseed.',
                    denominator='All generated proposals, including zero participation; R undefined when M0 pivotal=0.'))


def export_batch_zip(result):
    buf = BytesIO()
    files = {'config.json':export_json(result['config']).encode('utf-8'),
             'metadata.json':export_json(result['metadata']).encode('utf-8'),
             'conclusion.json':export_json(result['conclusion']).encode('utf-8')}
    if result['metadata'].get('source') == 'bundled_reference':
        raw = DATA/'reference_rounds.csv.gz'
        if raw.exists():
            files['rounds.csv.gz'] = raw.read_bytes()
        else:
            files['RAW_ROUNDS_NOT_INCLUDED.txt'] = b'Raw rounds absent; rerun config.json to reproduce. Summary only.'
    for key in ['seed_results','scenario_results','cells','recommendations','rounds']:
        frame = result.get(key)
        if frame is not None and not frame.empty:
            files[key+'.csv'] = frame.to_csv(index=False).encode('utf-8-sig')
    manifest = {name:sha256(data).hexdigest() for name,data in files.items()}
    files['MANIFEST_SHA256.json'] = json.dumps(manifest,indent=2).encode()
    with ZipFile(buf,'w',ZIP_DEFLATED) as z:
        for name,data in files.items():
            z.writestr(name,data)
    return buf.getvalue()


def load_reference():
    path = DATA/'reference_summary.json'
    if not path.exists():
        return None
    result = json.loads(path.read_text(encoding='utf-8'))
    for key in ['seed_results','scenario_results','cells','recommendations']:
        result[key] = pd.DataFrame(result[key])
        if 'alpha' in result[key]:
            result[key]['alpha'] = result[key]['alpha'].astype(str)
        for col in ['R','R_low','R_high','worst_R','L_low','L_high','t_participating_ratio']:
            if col in result[key]:
                result[key][col] = pd.to_numeric(result[key][col], errors='coerce')
    result['rounds'] = pd.DataFrame()
    result['metadata']['source'] = 'bundled_reference'
    return result
