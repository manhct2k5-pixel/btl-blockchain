"""Read completed experiment CSVs to compare QC1 and Sybil; no simulation."""
import argparse
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT / 'artifacts/qc2')
    args = parser.parse_args()
    out = args.root / 'comparison'
    out.mkdir(parents=True, exist_ok=True)
    if 'Segoe UI' in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams['font.family'] = 'Segoe UI'
    main = pd.read_csv(args.root / 'main/summary.csv')
    sybil = pd.read_csv(args.root / 'sybil/summary.csv')
    main['qc1_cap'] = pd.to_numeric(main.qc1_cap, errors='coerce')
    chosen = main[(main.return_policy == 'pro_rata') & (main.reaction_name == 'default') & (main.sybil_k == 1)]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), constrained_layout=True)
    for level, subset in chosen.groupby('qc1_cap', dropna=False):
        subset = subset.sort_values('delegation_cap', ascending=False)
        label = 'QC1 tắt' if pd.isna(level) else f'QC1 = {level:.0%} ngưỡng'
        for ax, metric, title in zip(axes, ['threshold_reached', 'proposal_passed'],
                                     ['Đạt ngưỡng Yes', 'Thông qua: đạt ngưỡng và Yes > No']):
            ax.plot(subset.delegation_cap * 100, subset[metric + '_mean'] * 100, 'o-', label=label)
            ax.fill_between(subset.delegation_cap * 100, subset[metric + '_ci95_low'] * 100,
                            subset[metric + '_ci95_high'] * 100, alpha=.12)
            ax.set_title(title)
            ax.set_xlabel('Trần QC2 (%) · 100% = tắt')
            ax.set_ylabel('Tỷ lệ đề xuất (%)')
            ax.set_ylim(0,101)
            ax.set_xticks([100,50,33,25,20])
            ax.set_xlim(104,16)
            ax.grid(alpha=.2)
            ax.legend()
    fig.suptitle(f'QC1 × QC2 · pro_rata, phản ứng cơ sở, {int(main.seeds.min())} seed (CI 95%)')
    fig.savefig(out / 'd_qc1_qc2.png', dpi=180)
    fig.savefig(out / 'd_qc1_qc2.svg')
    plt.close(fig)
    fig, axes = plt.subplots(1, 3, figsize=(15,5), constrained_layout=True)
    for k, subset in sybil.groupby('sybil_k'):
        subset = subset.sort_values('delegation_cap', ascending=False)
        for ax, metric, title in zip(axes, ['top1_share', 'controller_top1_share', 'lost_vp_share'],
                                     ['Tập trung theo ví', 'Tập trung theo chủ thể', 'VP mất do phần bị trả']):
            ax.plot(subset.delegation_cap * 100, subset[metric + '_mean'] * 100, 'o-', label=f'k = {k}')
            ax.set_title(title)
            ax.set_ylabel('Tỷ lệ (%)')
            ax.set_xlabel('Trần QC2 (%) · 100% = tắt')
            ax.set_xticks([100,50,33,25,20])
            ax.set_xlim(104,16)
            ax.grid(alpha=.2)
            ax.legend()
    fig.suptitle(f'QC2 · Sybil: chia một nguồn vào nhiều ví cùng chủ\npro_rata, phản ứng cơ sở, QC1 tắt; trung bình {int(sybil.seeds.min())} seed')
    fig.savefig(out / 'e_sybil.png', dpi=180)
    fig.savefig(out / 'e_sybil.svg')
    plt.close(fig)
    baseline = chosen[chosen.qc1_cap.isna() & (chosen.delegation_cap == 1)].iloc[0]
    selected = chosen[chosen.qc1_cap.isna()].sort_values('delegation_cap', ascending=False)
    rows = []
    for _, row in selected.iterrows():
        rows.append(f'| {row.delegation_cap:.0%} | {row.top1_share_mean:.2%} | {row.participation_share_mean:.2%} | '
                    f'{row.participation_share_mean / baseline.participation_share_mean:.2%} | {row.lost_vp_share_mean:.2%} |')
    text = '''# Bổ sung diễn giải QC2

Hình d so sánh QC1 bật/tắt trên cùng world. QC1 ở đây chỉ thay cách đóng góp vào ngưỡng, nên không tự làm tác tử đổi hành vi hoặc VP tham gia. Hình e so sánh các kịch bản chia cùng nguồn vào 1, 2, 5 ví. Chỉ số theo chủ thể cho thấy phần tập trung có thể bị che bởi chỉ số theo ví.

Nguồn số: `../main/summary.csv` và `../sybil/summary.csv`. Các khoảng tin cậy có trong CSV. Đây là mạng giả định, không phải bằng chứng có người dùng thật lách trần.

## Đánh đổi trong kịch bản cơ sở

| Trần | Top1 | Tham gia / nguồn | Tham gia / baseline | VP mất / nguồn |
|---|---|---|---|---|
''' + '\n'.join(rows) + '\n'
    (out / 'README.md').write_text(text, encoding='utf-8')
    print('Saved QC1 and Sybil figures:', out)


if __name__ == '__main__':
    main()
