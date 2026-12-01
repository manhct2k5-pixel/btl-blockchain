"""Run reproducible QC2 grids and publish seed-level estimates and figures."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import numpy as np
import pandas as pd
from scipy.stats import t
from qc2.mechanism import number, validate_reaction
from qc2.simulator import base_ballots, behaviour, generate_world, legacy_simulate, prepared, simulate, split_attacker

METRICS = ['top1_share', 'nakamoto', 'controller_top1_share', 'controller_nakamoto',
           'participating_vp', 'participation_share', 'threshold_reached', 'proposal_passed',
           'returned_vp', 'lost_returned_vp', 'lost_vp_share', 'returned_loss_rate',
           'explicit_abstain_vp', 'no_capacity_vp', 'self_declined_vp', 'redelegated_uncast_vp']
KEYS = ['delegation_cap', 'return_policy', 'reaction_name', 'qc1_cap', 'sybil_k']


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def load_config(path):
    config = json.loads(path.read_text(encoding='utf-8'))
    if config['schema'] != 'qc2-experiment-v1':
        raise ValueError('Unsupported QC2 config schema')
    if type(config['enabled']) is not bool or type(config['sybil_enabled']) is not bool:
        raise ValueError('enabled and sybil_enabled must be booleans')
    validate_reaction(config['reaction'])
    for values in config['experiment']['reactions'].values():
        validate_reaction(values)
    for cap in config['experiment']['caps']:
        if not 0 < number(cap) <= 1:
            raise ValueError('Delegation caps must be fractions in (0,1]')
    if not set(config['experiment']['return_policies']) <= {'pro_rata','latest_first','largest_first'}:
        raise ValueError('Unknown return policy in experiment grid')
    return config


def configuration_grid(config, single=False, sybil=False):
    e = config['experiment']
    if single:
        k = config['sybil_k'] if config['sybil_enabled'] else 1
        return [(config['delegation_cap'], config['return_policy'], 'custom', config['reaction'], config['qc1_cap'], k)]
    ks = e['sybil_values'] if sybil or config['sybil_enabled'] else [1]
    return [(cap, policy, name, values, qc1, k)
            for cap, policy, (name, values), qc1, k in itertools.product(
                e['caps'], e['return_policies'], e['reactions'].items(), e['qc1_caps'], ks)]


def estimates(seed_rows):
    frame = pd.DataFrame(seed_rows)
    result = []
    for values, group in frame.groupby(KEYS, dropna=False, sort=False):
        row = dict(zip(KEYS, values))
        row['qc1_cap'] = None if pd.isna(row['qc1_cap']) else row['qc1_cap']
        row['seeds'] = len(group)
        for metric in METRICS + ['delta_top1_share', 'delta_participation_share', 'delta_threshold_reached']:
            data = group[metric].dropna().to_numpy(dtype=float)
            n = len(data)
            mean = float(np.mean(data)) if n else None
            sd = float(np.std(data, ddof=1)) if n > 1 else None
            half = float(t.ppf(0.975, n - 1) * sd / np.sqrt(n)) if n > 1 else None
            row.update({metric + '_mean': mean, metric + '_sd': sd,
                        metric + '_ci95_low': mean - half if half is not None else None,
                        metric + '_ci95_high': mean + half if half is not None else None,
                        metric + '_valid_seeds': n})
        row['min_attack_cost_mean'] = None
        row['min_attack_cost_status'] = 'NOT_IDENTIFIED_NO_OPTIMIZATION_OR_PRICE_MODEL'
        result.append(row)
    return result


def figures(summary, out):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    # System font supports Vietnamese on the target Windows installation.
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    if 'Segoe UI' in fonts:
        plt.rcParams['font.family'] = 'Segoe UI'
    plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
    df = pd.DataFrame(summary)
    df['qc1_cap'] = pd.to_numeric(df.qc1_cap, errors='coerce')
    main = df[(df.qc1_cap.isna()) & (df.sybil_k == 1) & (df.return_policy == 'pro_rata')]
    colors = {'default': '#17756e', 'cautious': '#ad5360', 'optimistic': '#496cab', 'custom': '#17756e'}
    label = {'default': 'Cơ sở 0,4/0,3/0,3', 'cautious': 'Thận trọng 0,1/0,3/0,6',
             'optimistic': 'Lạc quan 0,6/0,3/0,1', 'custom': 'Tùy chỉnh'}

    def line(ax, sub, metric, name, scale=1):
        sub = sub.sort_values('delegation_cap', ascending=False)
        if sub.empty:
            return
        x = sub.delegation_cap.to_numpy() * 100
        y = sub[metric + '_mean'].to_numpy(dtype=float) * scale
        lo = sub[metric + '_ci95_low'].to_numpy(dtype=float) * scale
        hi = sub[metric + '_ci95_high'].to_numpy(dtype=float) * scale
        ax.plot(x, y, marker='o', label=label.get(name, name), color=colors.get(name))
        ax.fill_between(x, lo, hi, color=colors.get(name), alpha=.12)
        ax.set_xticks([100, 50, 33, 25, 20])
        ax.set_xlim(104, 16)
        ax.grid(axis='y', alpha=.2)
        ax.set_xlabel('Trần / ngưỡng thông qua (%) · 100% = tắt QC2')

    fig, axes = plt.subplots(2, 3, figsize=(16, 9), constrained_layout=True)
    specs = [('top1_share', 'Tỷ trọng VP ví lớn nhất (%)', 100), ('nakamoto', 'Nakamoto (>50% VP tham gia)', 1),
             ('participating_vp', 'VP tham gia (triệu)', 1e-6), ('threshold_reached', 'Đề xuất đạt ngưỡng (%)', 100),
             ('proposal_passed', 'Đề xuất thông qua (%)', 100), ('lost_vp_share', 'VP mất / tổng VP nguồn (%)', 100)]
    for ax, (metric, title, scale) in zip(axes.flat, specs):
        for name, sub in main.groupby('reaction_name', sort=False):
            line(ax, sub, metric, name, scale)
        ax.set_title(title)
        if metric in ('threshold_reached', 'proposal_passed'):
            ax.set_ylim(0, 101)
            ax.set_yticks([0,25,50,75,100])
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='outside lower center', ncol=3)
    seed_count = int(df.seeds.min())
    fig.suptitle(f'QC2 · Thay đổi theo mức trần — pro_rata, QC1 tắt, Sybil tắt\nTrung bình {seed_count} seed; dải màu: CI 95% theo seed (mạng tổng hợp)', fontsize=14)
    fig.savefig(out / 'a_metrics_by_cap.png', dpi=180)
    fig.savefig(out / 'a_metrics_by_cap.svg')
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)
    for name, sub in main.groupby('reaction_name', sort=False):
        sub = sub.sort_values('delegation_cap', ascending=False)
        ax.plot(sub.top1_share_mean * 100, sub.participation_share_mean * 100,
                'o-', color=colors.get(name), label=label.get(name, name))
        for _, row in sub.iterrows():
            ax.annotate(f'{row.delegation_cap:.0%}', (row.top1_share_mean * 100, row.participation_share_mean * 100),
                        xytext=(4, 5), textcoords='offset points', fontsize=8)
    ax.set_xlabel('Tỷ trọng VP của ví lớn nhất (%) · thấp hơn = ít tập trung hơn')
    ax.set_ylabel('VP tham gia / tổng VP nguồn (%)')
    ax.set_title('QC2 · Đánh đổi tập trung và tham gia\npro_rata, QC1 tắt, Sybil tắt · mạng tổng hợp')
    ax.legend()
    ax.grid(alpha=.2)
    fig.savefig(out / 'b_concentration_participation.png', dpi=180)
    fig.savefig(out / 'b_concentration_participation.svg')
    plt.close(fig)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), constrained_layout=True)
    for ax, policy in zip(axes, ['pro_rata', 'latest_first', 'largest_first']):
        subset = df[(df.qc1_cap.isna()) & (df.sybil_k == 1) & (df.return_policy == policy)]
        for name, sub in subset.groupby('reaction_name', sort=False):
            line(ax, sub, 'lost_vp_share', name, 100)
        ax.set_title(policy)
        ax.set_ylabel('VP mất / tổng VP nguồn (%)')
    fig.legend(handles, labels, loc='outside lower center', ncol=3)
    fig.suptitle('QC2 · Độ nhạy theo phản ứng và chính sách trả VP (CI 95% theo seed)', fontsize=14)
    fig.savefig(out / 'c_reaction_sensitivity.png', dpi=180)
    fig.savefig(out / 'c_reaction_sensitivity.svg')
    plt.close(fig)
    return df


def report(summary, config, out):
    """State an explicit decision criterion, then derive recommendations from runs."""
    df = pd.DataFrame(summary)
    df['qc1_cap'] = pd.to_numeric(df.qc1_cap, errors='coerce')
    base = df[(df.qc1_cap.isna()) & (df.sybil_k == 1) & (df.return_policy == 'pro_rata') & (df.reaction_name == 'default')]
    table = []
    def percent_sd(value):
        return f'{value:.2%}' if pd.notna(value) else 'chưa đủ seed'

    def scalar_sd(value):
        return f'{value:.2f}' if pd.notna(value) else 'chưa đủ seed'
    recommendation = 'Không đủ cấu hình để chọn mức trần theo tiêu chí đã khai báo.'
    threshold_note = ('Trong lưới này, mọi cấu hình đều có tỷ lệ đạt ngưỡng 100%. QC1 không đổi kết quả '
                      'thông qua khi các đề xuất đều dư ngưỡng; cần thêm các world gần ngưỡng để đánh giá '
                      'đánh đổi của QC1. Không dùng kết quả này để kết luận QC1 có hay không có hiệu quả thực tế.'
                      if (df.threshold_reached_mean == 1).all() else
                      'Tỷ lệ đạt ngưỡng và tỷ lệ thông qua được báo riêng; xem so sánh QC1 trong CSV và hình d.')
    if not base.empty and (base.delegation_cap == 1).any():
        baseline = base[base.delegation_cap == 1].iloc[0]
        candidates = base[(base.delegation_cap < 1) & base.top1_share_mean.notna() &
                          (base.participation_share_mean > 0) &
                          (base.participation_share_mean >= baseline.participation_share_mean * .95)]
        if not candidates.empty:
            best = candidates.sort_values(['top1_share_mean', 'participation_share_mean', 'delegation_cap'],
                                          ascending=[True, False, False]).iloc[0]
            recommendation = (f'Theo tiêu chí giữ ít nhất 95% VP tham gia baseline và giảm tỷ trọng ví lớn nhất, '
                              f'mức trần được chọn trong kịch bản cơ sở là **{best.delegation_cap:.0%}**. '
                              f'Top1 = {best.top1_share_mean:.2%}; tham gia = {best.participation_share_mean:.2%} tổng nguồn. '
                              'Đây là lựa chọn có điều kiện trong mô hình, không phải ngưỡng tối ưu thực tế.')
        else:
            recommendation = 'Không mức trần QC2 nào giữ được ít nhất 95% VP tham gia baseline trong kịch bản cơ sở; chưa chọn mức cân bằng theo tiêu chí này.'
        for _, r in base.sort_values('delegation_cap', ascending=False).iterrows():
            table.append(f'| {r.delegation_cap:.0%} | {r.top1_share_mean:.2%} ± {percent_sd(r.top1_share_sd)} | '
                         f'{r.nakamoto_mean:.2f} ± {scalar_sd(r.nakamoto_sd)} | {r.participation_share_mean:.2%} | '
                         f'{r.threshold_reached_mean:.2%} | {r.lost_vp_share_mean:.2%} |')
    # README requested by user: repository documentation, not a standalone prose artifact.
    text = f'''# QC2 — kết quả thực nghiệm

Nguồn số: `summary.csv`, `seed_results.csv`, `proposal_results.csv`, `manifest.json` trong cùng thư mục.
Mạng và phản ứng là **giả định tổng hợp** dựa trên các tỷ trọng người dùng cung cấp; không phải phục hồi lịch sử ủy quyền.

## Chọn mức trần

{recommendation}

Tiêu chí 95% là quy tắc quyết định công khai, không tối ưu hóa theo nhãn kết quả thực tế. Bảng sau dùng pro_rata, phản ứng cơ sở, QC1/Sybil tắt. ± là độ lệch chuẩn giữa seed; CI 95% chi tiết nằm trong CSV.

| Trần | Top1 | Nakamoto | VP tham gia / nguồn | Đạt ngưỡng | VP mất / nguồn |
|---|---|---|---|---|---|
{chr(10).join(table)}

{threshold_note}

## Diễn giải và giới hạn

- QC2 chỉ giới hạn VP nhận ủy quyền; VP tự có của người nhận không bị cắt. Phần trả lại vẫn thuộc người ủy quyền.
- VP không tham gia là mất khỏi cuộc bỏ phiếu, không bị đốt khỏi sổ nguồn. `lost_vp_share` chỉ đo mất do xử lý phần bị trả; không cộng phần vắng mặt vốn có ở baseline.
- `returned_loss_rate` dùng VP bị trả làm mẫu số; baseline không có VP trả nên để trống, không gán 0. `explicit_abstain_vp`, `no_capacity_vp`, `self_declined_vp`, `redelegated_uncast_vp` tách bốn nguyên nhân.
- Nakamoto là số ví nhỏ nhất nắm **hơn 50%** VP đang tham gia; không phải hơn 50% tổng nguồn. Chỉ số theo chủ thể được xuất riêng để kiểm tra Sybil.
- QC1 được thêm mới: mỗi ví đóng góp tối đa `qc1_cap × threshold` vào ngưỡng Yes. Đa số Yes > No vẫn dùng VP đầy đủ. Đây là định nghĩa thí nghiệm được khai báo.
- Giá trị cap=100% hoặc `enabled=false` đi thẳng vào baseline, không áp trần và không lấy thêm số ngẫu nhiên.
- CI 95% dùng phân phối t trên trung bình từng seed; các đề xuất trong cùng seed không được coi là mẫu độc lập. Các cấu hình dùng cùng world/stream để ghép cặp.
- Chi phí tấn công tiền tối thiểu chưa xác định. Lõi cũ hạch toán một kế hoạch khai báo, không cung cấp bộ tối ưu tiền tối thiểu cho mạng QC2. Các ô này được để trống; không thay bằng VP hay 0.
- Số người ủy quyền, cạnh, thời điểm, xác suất tham gia và sở thích là giả định. Các tỷ trọng 57,4%, 104 người nhận, 57% top5, 18,2% top1 do người dùng cung cấp; 90,1% là kịch bản stress tùy chọn, không trộn mặc định vào mọi proposal.
- Sybil chia nguồn vào k ví cùng chủ thể, bảo toàn VP, lựa chọn và khả năng tham gia. Việc thực hiện vật lý, chi phí và khả năng mở ví chưa được xác minh.
- Mô hình áp cơ chế trước khi chốt phiếu. Không sửa quyền của snapshot lịch sử đã đóng.
- Nguồn mã đúng lúc chạy toàn bộ 30 seed được giữ trong `../source_at_run/`, chỉ mục hash `../RUN_SOURCE.json`. Bản mã hiện hành có kiểm tra bổ sung đầu vào; kiểm tra tương đương và tái lập nằm trong `../VALIDATION.json`.

## Hình

- `a_metrics_by_cap.png` / `.svg`: chỉ số theo trần (đường phản ứng, CI 95%).
- `b_concentration_participation.png` / `.svg`: đánh đổi tập trung và tham gia.
- `c_reaction_sensitivity.png` / `.svg`: độ nhạy theo phản ứng và chính sách trả.
'''
    (out / 'README.md').write_text(text, encoding='utf-8')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--config', type=Path, default=ROOT / 'qc2/config.example.json')
    ap.add_argument('--output', type=Path, default=ROOT / 'artifacts/qc2/main')
    ap.add_argument('--seeds', type=int)
    ap.add_argument('--single', action='store_true', help='Run config settings instead of the experiment grid')
    ap.add_argument('--sybil', action='store_true', help='Expand grid over k=1,2,5')
    ap.add_argument('--delegation-cap', type=float)
    ap.add_argument('--return-policy', choices=['pro_rata', 'latest_first', 'largest_first'])
    ap.add_argument('--reaction', nargs=3, type=float)
    ap.add_argument('--qc1-cap', type=float)
    ap.add_argument('--disabled', action='store_true')
    ap.add_argument('--delegated-share', type=float, help='e.g. 0.901 stress scenario')
    ap.add_argument('--no-figures', action='store_true')
    args = ap.parse_args(argv)
    config = load_config(args.config)
    for field in ('delegation_cap', 'return_policy', 'reaction', 'qc1_cap'):
        if getattr(args, field) is not None:
            config[field] = getattr(args, field)
    if args.disabled:
        config['enabled'] = False
    if args.sybil:
        config['sybil_enabled'] = True
    if args.delegated_share is not None:
        config['world']['delegated_share'] = args.delegated_share
    n = args.seeds if args.seeds is not None else config['experiment']['seeds']
    if n < 1:
        ap.error('seeds must be positive')
    config['experiment']['seeds'] = n
    cells = configuration_grid(config, args.single, args.sybil)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / 'effective_config.json', config)
    seeds = range(config['experiment']['first_seed'], config['experiment']['first_seed'] + n)
    proposal_rows, seed_rows = [], []
    started = time.perf_counter()
    for offset, seed in enumerate(seeds):
        base_world = generate_world(seed, config)
        worlds = {k: split_attacker(base_world, k) for k in sorted({cell[-1] for cell in cells})}
        reference = {}
        for k, world in worlds.items():
            for qc1 in {cell[-2] for cell in cells}:
                reference[k, qc1] = [legacy_simulate(world, p, qc1) for p in range(world.proposal_count)]
                for p, expected in enumerate(reference[k, qc1]):
                    assert simulate(world, p, enabled=False, delegation_cap=.2, qc1_cap=qc1) == expected
                    assert simulate(world, p, enabled=True, delegation_cap=1, qc1_cap=qc1) == expected
        for cap, policy, name, reaction, qc1, k in cells:
            world = worlds[k]
            prefix = dict(seed=seed, delegation_cap=cap, return_policy=policy, reaction_name=name,
                          p_self_vote=reaction[0], p_redelegate=reaction[1], p_abstain=reaction[2],
                          qc1_cap=qc1, sybil_k=k, enabled=config['enabled'])
            rows = []
            for p in range(world.proposal_count):
                r = simulate(world, p, delegation_cap=cap, return_policy=policy, reaction=reaction,
                             qc1_cap=qc1, enabled=config['enabled'])
                if cap == 1 or not config['enabled']:
                    assert r == reference[k, qc1][p], 'Disabled QC2 changed the baseline'
                r.update(delta_top1_share=(r['top1_share'] - reference[k, qc1][p]['top1_share'])
                         if r['top1_share'] is not None and reference[k, qc1][p]['top1_share'] is not None else None,
                         delta_participation_share=r['participation_share'] - reference[k, qc1][p]['participation_share'],
                         delta_threshold_reached=r['threshold_reached'] - reference[k, qc1][p]['threshold_reached'])
                rows.append(r)
                proposal_rows.append(dict(**prefix, proposal=p, **r))
            avg = dict(prefix)
            for metric in METRICS + ['delta_top1_share', 'delta_participation_share', 'delta_threshold_reached']:
                values = [r[metric] for r in rows if r[metric] is not None]
                avg[metric] = float(np.mean(values)) if values else None
            seed_rows.append(avg)
        prepared.cache_clear()
        behaviour.cache_clear()
        base_ballots.cache_clear()
        legacy_simulate.cache_clear()
        print(f'QC2 seed {offset+1}/{n}: {len(seed_rows)} config-seed runs; {time.perf_counter()-started:.1f}s', flush=True)
    summary = estimates(seed_rows)
    for name, rows in [('proposal_results.csv', proposal_rows), ('seed_results.csv', seed_rows), ('summary.csv', summary)]:
        pd.DataFrame(rows).to_csv(output / name, index=False, encoding='utf-8-sig')
    if not args.no_figures:
        figures(summary, output)
    report(summary, config, output)
    code = [ROOT / 'qc2/mechanism.py', ROOT / 'qc2/simulator.py', Path(__file__).resolve()]
    manifest = dict(status='PASS', created_utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                    evidence=config['evidence'], config_sha256=hashlib.sha256(canonical(config).encode()).hexdigest(),
                    code_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in code},
                    independent_seeds=n, configurations=len(cells), config_seed_runs=len(seed_rows),
                    proposal_evaluations=len(proposal_rows), paired_random_streams=True,
                    disabled_qc2_exact_match_checked=True, elapsed_seconds=time.perf_counter()-started,
                    uncertainty='mean and sample SD, t-based 95% CI over seed averages; no proposal-level pseudoreplication',
                    minimum_attack_cost='UNAVAILABLE_NOT_ZERO', recommendation_criterion='minimize top1 while retaining >=95% baseline participation',
                    outputs={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in output.iterdir() if p.is_file() and p.name != 'manifest.json'})
    write_json(output / 'manifest.json', manifest)
    print(canonical(manifest), flush=True)
    return summary


if __name__ == '__main__':
    main()
