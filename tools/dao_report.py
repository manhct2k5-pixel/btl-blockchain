"""Readable offline report shared by the historical and live-dataset generators."""
from html import escape
import json
from decimal import Decimal


def vi(value):
    return f'{value:,}'.replace(',', '.')


def render_report(path, *, summary, comparisons, total, votes, wallets, cap, legacy=False):
    n = summary[0]['assessed_proposals']
    by = {r['mechanism']: r for r in summary}
    title = 'Bộ dữ liệu lịch sử' if legacy else 'Dữ liệu từ 2023 đến 30/11/2026'
    cap_text = format(Decimal(str(cap)).normalize(), ',f').replace(',', '_').replace('.', ',').replace('_', '.')
    methods = {
        'TW': ('TW · Giữ nguyên VP', 'VP càng lớn, phiếu càng nặng.', 'Sức nặng = VP của ví'),
        'QV': ('QV · Căn bậc hai VP', 'Giảm khoảng cách sức nặng giữa ví lớn và ví nhỏ.', 'Sức nặng = √VP của ví'),
        'CAP': ('Capping · Giới hạn mỗi ví', f'Mỗi ví được tính tối đa {cap_text} VP.', f'Sức nặng = min(VP, {cap_text})'),
    }
    transitions = {}
    for mechanism in ('QV', 'CAP'):
        key = mechanism.lower() + '_outcome'
        a = sum(r['tw_outcome'] == 'REJECTED' and r[key] == 'ACCEPTED' for r in comparisons)
        b = sum(r['tw_outcome'] == 'ACCEPTED' and r[key] == 'REJECTED' for r in comparisons)
        assert a + b == by[mechanism]['changed_vs_tw']
        transitions[mechanism] = dict(to_accept=a, to_reject=b, unchanged=n-a-b, changed=a+b, net=a-b)
    explanations = {'TW': 'TW là mốc để đối chiếu: dùng nguyên VP của từng ví, nên không có đề xuất nào “đổi so với TW”.'}
    for mechanism, t in transitions.items():
        explanations[mechanism] = (f'{methods[mechanism][0]} làm đổi kết quả {t["changed"]}/{n} đề xuất '
                                  f'({t["changed"]/n*100:.1f}%). Trong đó {t["to_accept"]} từ từ chối sang chấp nhận, '
                                  f'{t["to_reject"]} theo chiều ngược lại. Số đề xuất được chấp nhận thay đổi ròng {t["net"]:+d}.') if n else 'Chưa có đề xuất đủ điều kiện để so sánh.'
    bars = []
    for mechanism in ('TW', 'QV', 'CAP'):
        r = by[mechanism]
        segments = ''.join(f'<span class="segment {css}" style="width:{r[key]/n*100 if n else 0:.6f}%" aria-hidden="true">{vi(r[key])}</span>'
                           for key, css in [('accepted','yes'),('rejected','no')])
        bars.append(f'''<article class="result-row" data-mechanism="{mechanism}">
          <div class="row-head"><h3>{methods[mechanism][0]}</h3><span>{methods[mechanism][2]}</span></div>
          <div class="bar" role="img" aria-label="{mechanism}: {r['accepted']} chấp nhận, {r['rejected']} từ chối trên {n} đề xuất">{segments}</div>
          <div class="bar-labels"><span><i class="dot yes"></i><strong>{vi(r['accepted'])}</strong> chấp nhận <small>({r['accepted']/n*100 if n else 0:.1f}%)</small></span>
          <span><i class="dot no"></i><strong>{vi(r['rejected'])}</strong> từ chối <small>({r['rejected']/n*100 if n else 0:.1f}%)</small></span></div></article>''')
    changes = []
    for mechanism, t in transitions.items():
        changes.append(f'''<article class="change-panel" data-mechanism="{mechanism}">
          <div class="change-head"><h3>{'QV' if mechanism == 'QV' else 'Capping'} so với TW</h3><span class="change-total">{t['changed']} <small>đổi kết quả</small></span></div>
          <p class="minor">{t['changed']}/{vi(n)} đề xuất · {t['changed']/n*100 if n else 0:.1f}%</p>
          <div class="direction"><span><i class="dot yes"></i>Từ chối → Chấp nhận</span><strong>{t['to_accept']}</strong></div>
          <div class="track"><span class="yes" style="width:{t['to_accept']/t['changed']*100 if t['changed'] else 0:.5f}%"></span></div>
          <div class="direction"><span><i class="dot no"></i>Chấp nhận → Từ chối</span><strong>{t['to_reject']}</strong></div>
          <div class="track"><span class="no" style="width:{t['to_reject']/t['changed']*100 if t['changed'] else 0:.5f}%"></span></div>
          <p class="scale-note">Thanh biểu diễn tỷ trọng trong {t['changed']} đề xuất đổi kết quả.</p>
          <div class="unchanged"><span>Giữ nguyên kết quả</span><strong>{vi(t['unchanged'])}/{vi(n)}</strong></div>
          <p class="equation"><strong>{t['to_accept']} + {t['to_reject']} = {t['changed']}</strong> đề xuất đổi cả hai chiều.<br>
          <strong>{t['to_accept']} − {t['to_reject']} = {t['net']:+d}</strong> đề xuất chấp nhận thay đổi ròng.</p></article>''')
    assumptions = ('Cả ba dùng Yes > No; hòa bị từ chối; không áp quorum (ngưỡng tham gia tối thiểu). '
                   + ('' if legacy else 'Abstain không cộng vào bên Yes hoặc No. '))
    source = '../../../research/chapter4/mechanisms/vote_escrow_capping/CAPPING_RESULTS.csv' if legacy else 'mechanism_results.csv'
    manifest = 'CHART_MANIFEST.json' if legacy else 'RUN_MANIFEST.json'
    html = TEMPLATE.replace('__TITLE__', escape(title)).replace('__N__',vi(n)).replace('__TOTAL__',vi(total))
    replacements = {
        '__VOTES__':vi(votes), '__WALLETS__':vi(wallets), '__EXCLUDED__':vi(total-n),
        '__QV_CHANGED__':str(transitions['QV']['changed']), '__CAP_CHANGED__':str(transitions['CAP']['changed']),
        '__RESULT_BARS__':''.join(bars), '__CHANGES__':''.join(changes), '__ASSUMPTIONS__':escape(assumptions),
        '__CAP__':cap_text, '__SOURCE__':source, '__MANIFEST__':manifest,
        '__METHODS__':''.join(f'<div><b>{m}</b><h3>{a}</h3><p>{b}</p><code>{c}</code></div>' for m,(a,b,c) in methods.items()),
        '__JSON__':json.dumps(explanations, ensure_ascii=False).replace('<','\\u003c'),
        '__PROVENANCE__':('Biểu đồ đọc các kết quả lịch sử đã lưu; không chạy lại mô hình.' if legacy else 'Kết quả được tính lại từ phiếu đã tải bằng lệnh chạy mô hình.'),
        '__SCOPE__':('943 đề xuất trong tập B binding đáp ứng bộ điều kiện đối chứng đã lưu.' if legacy else 'Chỉ xét đề xuất đã đóng, điểm cuối cùng, lựa chọn Yes/No và tùy chọn Abstain; loại lựa chọn không tương thích.'),
    }
    for key, value in replacements.items():
        html = html.replace(key,value)
    path.write_text(html, encoding='utf-8')
    return transitions


TEMPLATE = '''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hiểu kết quả bỏ phiếu · __TITLE__</title>
<style>
:root{--ink:#15333f;--muted:#52636b;--paper:#f6f4ed;--line:#d7ddd7;--teal:#17756e;--rose:#ad5360;--gray:#e4e7e3}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 'Segoe UI',system-ui,sans-serif}main{max-width:1160px;margin:auto;padding:36px 36px 48px}button,a,summary{touch-action:manipulation}a{color:var(--teal);text-underline-offset:4px}a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #ad6a16;outline-offset:5px}header{border-bottom:1px solid var(--line);padding-bottom:28px}.eyebrow{font-size:12px;letter-spacing:1.6px;text-transform:uppercase;font-weight:700;color:var(--teal);margin:0 0 15px}.topline{display:flex;justify-content:space-between;gap:20px;align-items:center}.dataset{font-size:13px;color:var(--muted);border-left:2px solid var(--teal);padding-left:12px}.print{border:1px solid var(--line);background:transparent;color:var(--ink);padding:8px 14px;cursor:pointer;font:inherit;font-size:13px}h1{font-size:clamp(30px,4vw,47px);line-height:1.17;letter-spacing:-1.2px;max-width:900px;margin:18px 0 16px}h2{font-size:25px;line-height:1.3;margin:0 0 8px;letter-spacing:-.45px}h3{font-size:17px;line-height:1.4;margin:0}p{margin:0 0 12px}.intro{max-width:780px;color:var(--muted);font-size:17px}.scope{display:flex;gap:32px;flex-wrap:wrap;padding:20px 0 0;font-size:13px;color:var(--muted)}.scope b{color:var(--ink);font-size:19px;margin-right:4px}.takeaway{margin:28px 0 0;display:grid;grid-template-columns:1.15fr 1fr;border:1px solid #b6cec7;background:#eaf1eb}.takeaway-copy{padding:24px 27px}.takeaway h2{font-size:21px}.takeaway p{font-size:15px;margin:0;color:#355449}.big-numbers{display:flex;align-items:center;border-left:1px solid #b6cec7}.big-numbers>div{flex:1;padding:20px 22px}.big-numbers strong{display:block;font-size:43px;line-height:1.1;letter-spacing:-1px}.big-numbers span{font-size:14px}.big-numbers small{display:block;font-size:12px;color:var(--muted)}section{padding-top:38px}.step{display:inline-block;font-size:12px;font-weight:700;letter-spacing:1.4px;color:var(--teal);margin-bottom:10px}.section-intro{max-width:820px;color:var(--muted);font-size:15px}.methods{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:18px}.methods>div{padding:20px 22px 22px 0}.methods>div+div{padding-left:22px;border-left:1px solid var(--line)}.methods b{font-size:12px;color:var(--teal);letter-spacing:1px}.methods h3{margin:8px 0}.methods p{font-size:14px;color:var(--muted)}code{font:12px/1.5 ui-monospace,Consolas,monospace;background:#e9ece5;padding:4px 6px;display:inline-block}.focus-controls{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:20px 0 12px}.focus-controls span{font-size:13px;margin-right:8px}.focus-controls button{font:600 13px 'Segoe UI',sans-serif;padding:8px 16px;background:transparent;color:var(--ink);border:1px solid #97aaa7;cursor:pointer}.focus-controls button[aria-pressed=true]{background:var(--ink);color:white;border-color:var(--ink)}.focus-controls button:hover{border-color:var(--ink)}.insight{background:#fffefa;border-left:3px solid var(--teal);padding:15px 18px;font-size:15px;min-height:58px}.result-row{padding:24px 0;border-bottom:1px solid var(--line);transition:background .15s}.result-row.highlight{background:#e9eee7;box-shadow:0 0 0 12px #e9eee7}.row-head{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:12px}.row-head>span{font-size:12px;color:var(--muted)}.bar{height:38px;display:flex;background:var(--gray);overflow:hidden}.segment{display:flex;justify-content:center;align-items:center;color:white;font-size:14px;font-weight:700;min-width:0}.yes{background:var(--teal)}.no{background:var(--rose)}.bar-labels{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-top:9px;font-size:14px}.bar-labels small{color:var(--muted);font-size:12px}.dot{display:inline-block;width:9px;height:9px;margin-right:7px}.axis-note{font-size:12px;color:var(--muted);margin-top:10px}.changes{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:20px}.change-panel{border:1px solid var(--line);background:#fffefa;padding:25px}.change-panel.highlight{outline:2px solid var(--teal);outline-offset:3px}.change-head{display:flex;justify-content:space-between;align-items:center;gap:14px}.change-total{font-size:30px;font-weight:700;line-height:1.1;text-align:right}.change-total small{font-size:11px;font-weight:400;display:block;margin-top:5px}.minor{font-size:13px;color:var(--muted);margin-top:8px}.direction{display:flex;justify-content:space-between;gap:10px;font-size:14px;margin-top:19px}.direction strong{font-size:20px;line-height:1.2}.track{height:9px;background:#e9ece7;margin-top:7px}.track span{display:block;height:100%}.scale-note{font-size:11px;color:var(--muted);margin:12px 0}.unchanged{border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;padding-top:12px;font-size:14px}.equation{font-size:13px;line-height:1.9;background:#f0f2eb;margin:16px -8px -8px;padding:10px 12px}.reading-tip{padding:16px 0;font-size:14px;max-width:850px}.assumptions{border-left:3px solid #ac854d;padding:14px 18px;background:#f0ece1;font-size:14px;margin-top:20px}.assumptions p{margin-bottom:6px}.assumptions p:last-child{margin:0}details{border-top:1px solid var(--line);padding:18px 0}summary{cursor:pointer;font-weight:600;font-size:16px}details>div{padding-top:16px}details p{max-width:900px;font-size:14px;color:var(--muted)}.table-wrap{overflow-x:auto}table{border-collapse:collapse;min-width:560px;width:100%;font-size:14px;margin:15px 0}th,td{text-align:left;padding:12px;border-bottom:1px solid var(--line)}th{font-size:12px;color:var(--muted);background:#e9ede5}footer{margin-top:32px;border-top:1px solid var(--line);padding-top:20px;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:12px;color:var(--muted)}.links{display:flex;gap:20px;flex-wrap:wrap}.count-note{font-size:12px;color:var(--muted);margin-top:10px}@media(max-width:700px){main{padding:22px 20px 32px}.topline{align-items:flex-start}.dataset{max-width:230px}h1{font-size:34px}.scope{gap:12px 24px}.takeaway{grid-template-columns:1fr}.big-numbers{border-left:0;border-top:1px solid #b6cec7}.big-numbers>div{padding:18px 25px}.takeaway-copy{padding:22px 24px}.methods{grid-template-columns:1fr}.methods>div,.methods>div+div{padding:18px 0;border-left:0}.methods>div+div{border-top:1px solid var(--line)}.methods p{margin-bottom:7px}.changes{grid-template-columns:1fr;gap:16px}.row-head{display:block}.row-head>span{display:block;margin-top:5px}.bar-labels{font-size:12px}.bar-labels small{font-size:11px}.change-panel{padding:21px}section{padding-top:30px}h2{font-size:23px}.insight{min-height:0}.focus-controls{gap:7px}.focus-controls span{width:100%;margin-bottom:3px}.focus-controls button{padding:9px 15px}.print{padding:6px 10px;white-space:nowrap}.bar-labels strong{font-size:14px}}@media print{body{background:white}main{max-width:none;padding:0}.print,.focus-controls{display:none}.takeaway{break-inside:avoid}.changes,.methods{break-inside:avoid}section{padding-top:24px}.result-row.highlight,.change-panel.highlight{box-shadow:none;outline:none;background:transparent}details>div{display:block}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}footer a{color:black}}
</style></head><body><main>
<header><p class="eyebrow">DAO / LAB · Đọc hiểu thí nghiệm</p><div class="topline"><div class="dataset">__TITLE__</div><button class="print" onclick="window.print()">In báo cáo</button></div>
<h1>Đổi cách tính phiếu,<br>kết quả thay đổi thế nào?</h1>
<p class="intro">Giữ nguyên ví và lựa chọn bỏ phiếu. Chỉ thay sức nặng của mỗi phiếu để xem những đề xuất nào có kết quả khác.</p>
<div class="scope"><span><b>__N__/__TOTAL__</b> đề xuất được so sánh</span><span><b>__VOTES__</b> phiếu toàn bộ tập</span><span><b>__WALLETS__</b> ví từng tham gia</span></div>
<p class="count-note">__EXCLUDED__ đề xuất không đủ điều kiện so sánh. Số phiếu và ví ở trên thuộc toàn bộ tập đầu vào.</p></header>
<aside class="takeaway" aria-label="Điều cần nhớ"><div class="takeaway-copy"><h2>Điều cần nhớ</h2><p>So với TW, QV và Capping đảo kết quả của một phần đề xuất. “Đổi kết quả” gồm cả hai chiều: được chấp nhận và bị từ chối.</p></div><div class="big-numbers"><div><strong>__QV_CHANGED__</strong><span>đề xuất đổi với QV</span><small>trên __N__ đề xuất</small></div><div><strong>__CAP_CHANGED__</strong><span>đề xuất đổi với Capping</span><small>trên __N__ đề xuất</small></div></div></aside>
<section aria-labelledby="methods-title"><span class="step">01 / Hiểu ba cách tính</span><h2 id="methods-title">Một bộ phiếu, ba cách tính sức nặng</h2><p class="section-intro">VP là sức mạnh biểu quyết của một ví. Lựa chọn Yes/No của ví giữ nguyên trong cả ba cách tính.</p><div class="methods">__METHODS__</div></section>
<section aria-labelledby="outcomes-title"><span class="step">02 / Xem kết quả tổng thể</span><h2 id="outcomes-title">Bao nhiêu đề xuất được chấp nhận?</h2><p class="section-intro">Mỗi thanh gồm cùng __N__ đề xuất. Hai phần màu cộng lại bằng toàn bộ số đề xuất được so sánh.</p>
<div class="focus-controls" role="group" aria-label="Chọn cơ chế để đọc giải thích"><span>Đọc giải thích cho:</span><button data-focus="ALL" aria-pressed="true">Tổng quan</button><button data-focus="TW" aria-pressed="false">TW</button><button data-focus="QV" aria-pressed="false">QV</button><button data-focus="CAP" aria-pressed="false">Capping</button></div>
<p class="insight" id="insight" aria-live="polite">Chọn một cơ chế để xem cách đọc kết quả. Màu biểu thị chấp nhận hoặc từ chối, không đánh giá cơ chế tốt hay xấu.</p>
__RESULT_BARS__<p class="axis-note">Toàn bộ chiều dài mỗi thanh = 100% của __N__ đề xuất.</p></section>
<section aria-labelledby="changes-title"><span class="step">03 / Hiểu thay đổi hai chiều</span><h2 id="changes-title">Những đề xuất nào bị đảo kết quả?</h2><p class="section-intro">Dùng TW làm mốc. Một đề xuất có thể từ từ chối thành chấp nhận, hoặc theo chiều ngược lại.</p><div class="changes">__CHANGES__</div>
<p class="reading-tip"><b>Cách đọc:</b> Tổng số đổi kết quả là <b>cộng hai chiều</b>. Số chấp nhận tăng ròng là <b>lấy hai chiều trừ nhau</b>. Vì vậy hai con số này khác nhau.</p>
<div class="assumptions"><p><b>Quy tắc chung của thí nghiệm:</b> __ASSUMPTIONS__</p><p>Đây là so sánh cơ học trên phiếu thực. Số đề xuất được chấp nhận nhiều hơn chưa đủ để kết luận cơ chế tốt hơn.</p></div></section>
<section aria-label="Ví dụ và thông tin nguồn"><details><summary>Ví dụ dễ hiểu: tại sao một đề xuất đổi kết quả?</summary><div><p><b>Ví dụ giả định, không phải số liệu của tập dữ liệu:</b> 10 ví đồng ý, mỗi ví có 20.000 VP; 1 ví phản đối có 1.000.000 VP. Giữ nguyên lựa chọn, tính lại theo ba cách. Ví dụ Capping dùng trần cố định 100.000 VP.</p><div class="table-wrap"><table><thead><tr><th>Cơ chế</th><th>Điểm đồng ý</th><th>Điểm phản đối</th><th>Kết quả</th></tr></thead><tbody><tr><td>TW</td><td>200.000 VP</td><td>1.000.000 VP</td><td>Từ chối</td></tr><tr><td>QV</td><td>≈ 1.414 điểm</td><td>1.000 điểm</td><td>Chấp nhận</td></tr><tr><td>Capping 100.000 VP</td><td>200.000 VP</td><td>100.000 VP</td><td>Chấp nhận</td></tr></tbody></table></div><p>Kết quả đổi vì cách tính sức nặng của ví lớn thay đổi; không có ví nào đổi lựa chọn.</p></div></details>
<details><summary>Dữ liệu, điều kiện chọn và giới hạn diễn giải</summary><div><p>__PROVENANCE__ __SCOPE__</p><p>So sánh dùng cùng quy tắc giả định để tách ảnh hưởng của trọng số. Kết quả không chứng minh DAO từng áp dụng QV/Capping, không đo xác suất tấn công và không tái lập đầy đủ trạng thái quản trị thực tế.</p><p>Phạm vi và điều kiện chọn của bộ dữ liệu cũ khác bộ từ 2023. Không diễn giải chênh lệch giữa hai bộ thành tác động của thời gian. Một ví không nhất thiết là một người.</p></div></details></section>
<footer><span>DAO / LAB · Báo cáo đọc được offline</span><div class="links"><a href="summary.csv" download>Tải bảng tổng hợp CSV</a><a href="__SOURCE__">Xem kết quả từng đề xuất</a><a href="__MANIFEST__">Thông số & nguồn</a></div></footer></main>
<script>const insights=__JSON__;const original=document.getElementById('insight').textContent;document.querySelectorAll('[data-focus]').forEach(button=>button.addEventListener('click',()=>{const selected=button.dataset.focus;document.querySelectorAll('[data-focus]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));document.querySelectorAll('[data-mechanism]').forEach(row=>row.classList.toggle('highlight',row.dataset.mechanism===selected));document.getElementById('insight').textContent=insights[selected]||original;}));</script></body></html>'''
