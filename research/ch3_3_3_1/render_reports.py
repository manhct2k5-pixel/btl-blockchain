"""Render Vietnamese research documents directly from verified result files."""
import csv
import json
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def write(name, text):
    (ROOT / name).write_text(text.strip() + '\n', encoding='utf-8')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---'] * len(headers)) + ' |'] +
                     ['| ' + ' | '.join(map(str, row)) + ' |' for row in rows])


def main():
    s = json.loads((ROOT / 'SUMMARY.json').read_text(encoding='utf-8'))
    v = json.loads((ROOT / 'VERIFICATION.json').read_text(encoding='utf-8'))
    with (ROOT / 'CH3_3_3_1_VP_MARGIN_RESULTS.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    primary = [r for r in rows if r['primary_binding_B'] == 'True']
    names = {'TRANSFER_CONTINUOUS': 'S1: chuyển VP liên tục', 'ADD_ELIGIBLE_UNUSED': 'S2: thêm VP đủ điều kiện',
             'WHOLE_WALLETS_ONE_SOURCE': 'S3: chuyển ví nguyên vẹn'}
    by = defaultdict(dict)
    for r in primary:
        by[r['snapshot_id']][r['scenario']] = r
    numeric = sum(any(r['vp_margin'] for r in scenarios.values()) for scenarios in by.values())
    status_table = table(['Kịch bản', 'Tối thiểu đạt được, đã chứng minh', 'Infimum không đạt', 'Cận trên khả thi', 'Không khả thi trong mô hình'],
        [[names[k], z['status'].get('EXACT_MINIMUM', 0), z['status'].get('INFIMUM_ONLY', 0),
          z['status'].get('FEASIBLE_UPPER_BOUND', 0), sum(n for status,n in z['status'].items() if status.startswith('INFEASIBLE'))]
         for k,z in s['scenario_results'].items()])
    quantiles = table(['Kịch bản', 'Trạng thái', 'n', 'Q25 VP', 'Trung vị VP', 'Q75 VP'],
        [[names[k], status, q['n'], q['q25'], q['median'], q['q75']]
         for k,z in s['scenario_results'].items() for status,q in z['quantiles_by_status'].items()])
    group_rows = []
    for group in ('proposal_type', 'phase'):
        for value in sorted({r[group] for r in primary}):
            for scenario in names:
                subset = [r for r in primary if r[group] == value and r['scenario'] == scenario]
                counts = Counter(r['status'] for r in subset)
                vals = sorted(Decimal(r['vp_margin']) for r in subset if r['vp_margin'])
                # Exact quantiles by status are available in GROUP_METRICS; do not mix bounds here.
                group_rows.append([group, value, names[scenario], len(subset), counts['EXACT_MINIMUM'],
                                   counts['INFIMUM_ONLY'], counts['FEASIBLE_UPPER_BOUND'],
                                   sum(n for status,n in counts.items() if status.startswith('INFEASIBLE'))])
    groups = table(['Nhóm', 'Giá trị', 'Kịch bản', 'n', 'Tối thiểu', 'Infimum', 'Cận trên', 'Không khả thi'], group_rows)
    ratios = []
    for scenarios in by.values():
        a,b = scenarios['TRANSFER_CONTINUOUS'],scenarios['ADD_ELIGIBLE_UNUSED']
        if a['vp_margin'] and b['vp_margin'] and Decimal(a['vp_margin']) > 0:
            ratios.append(Decimal(b['vp_margin']) / Decimal(a['vp_margin']))
    ratios.sort()
    ratio_median = (ratios[(len(ratios)-1)//2] + ratios[len(ratios)//2])/2
    comparison = f'Trên {len(ratios)} đề xuất có ngưỡng hữu hạn ở cả S1 và S2, trung vị tỷ số ngưỡng S2/S1 là {ratio_median:.6f}; {sum(x > 2 for x in ratios)} trường hợp lớn hơn 2. Đây là tỷ số các tối thiểu hoặc infimum, không phải tỷ số chi phí tiền tệ.'
    mismatch = [scenarios['TRANSFER_CONTINUOUS'] for scenarios in by.values()
                if scenarios['TRANSFER_CONTINUOUS']['original_governance_match'] == 'False']
    mismatch_table = table(['Snapshot ID', 'Loại', 'Outcome tính lại', 'Trạng thái chính thức'],
                           [[r['snapshot_id'], r['proposal_type'], r['original_outcome'],r['official_status_observed']] for r in mismatch])
    write('CH3_3_3_1_VP_MARGIN_MODEL.md', r'''
# Mô hình VP cận biên cho mục 3.3.1

## Đối tượng và đại lượng

Đơn vị nghiên cứu là đề xuất trong mức B thuộc sáu loại binding do Baseline định nghĩa. Tập này được chọn trước khi đối chiếu outcome. Hàm Governance ứng viên được chọn theo mốc thời gian của từng đề xuất và nguồn mã lịch sử. Mức C chỉ là cờ đối chiếu, không phải điều kiện chọn mẫu.

Với đề xuất j, ký hiệu c là toàn bộ nhãn lựa chọn gốc, S là vector VP, N là số phiếu hợp lệ, T là ngưỡng và r là phiên bản ứng viên. Đặt G_r(c,S,N,T) là outcome do `baseline/engine.py::govern` trả về. Không thay nhãn lựa chọn hoặc tự loại abstain và invalid. Tổng VP từng phiếu đã bao gồm thành phần được scoring ghi nhận; không cộng ủy quyền thêm lần nữa. Ví không đồng nghĩa với một cá nhân độc lập.

Ba biến được giữ riêng: tập chỉ số có tổng VP lớn nhất trong lựa chọn gốc, outcome tính bởi Governance và trạng thái quản trị chính thức. Đổi tập dẫn đầu không đủ để kết luận đổi outcome. Đổi outcome cũng không chứng minh thay đổi quyết định thủ công, phân bổ ngân sách hoặc thực thi.

Chính sách mục tiêu cố định là ACCEPTED sang REJECTED, REJECTED sang ACCEPTED và FINISHED sang REJECTED. Năm trường hợp FINISHED được giữ nguyên đầu vào, không đổi thành bài toán Yes/No. FINISHED sang ACCEPTED là một câu hỏi khác, chưa được tối ưu trong bộ kết quả này. Không định nghĩa mục tiêu chung cho poll không binding nên loại khỏi mẫu chính, có ghi lý do.

## S1: chuyển VP liên tục giữa một cặp lựa chọn

Với mỗi s khác d, xét S'(x)=S-x e_s+x e_d và 0≤x≤S_s. Giữ nguyên N và tổng VP. Đặt F_sd={x:G_r(c,S'(x),N,T)=y*}. Ngưỡng báo cáo là m= min_(s≠d) inf F_sd trên các tập không rỗng. Nếu có một hướng đạt đúng m thì báo tối thiểu đạt được; nếu mọi hướng tốt nhất đều mở tại m thì chỉ báo infimum. Chứng nhân x>m được lưu riêng, không gọi là lượng nhỏ nhất.

S1 cho phép chia tùy ý VP trong một lựa chọn và không giả định người sở hữu thực tế đồng ý chuyển phiếu. Phạm vi tối ưu là một nguồn và một đích. Không tối ưu các dòng chuyển phối hợp từ nhiều nguồn, hoặc chia sang nhiều đích. Vì vậy nhãn không khả thi chỉ có hiệu lực trong miền đã định nghĩa.

## S2: bổ sung VP đã đủ điều kiện tại snapshot

Với mỗi đích d, xét S'(x)=S+x e_d, x≥0. Tại x=0 giữ N; tại x>0 dùng N+1 làm đại diện một phiếu bổ sung. Không suy ra đây là số người chưa bỏ phiếu. Các quy tắc ứng viên trong phạm vi chỉ sử dụng số phiếu theo các nhánh đã kiểm thử. Tối ưu inf{x:G_r(c,S'(x),N+1,T)=y*} khi x>0, xét riêng điểm x=0.

Miền toán học không áp trần nguồn cung vì chưa quan sát đầy đủ VP hợp lệ chưa sử dụng. Điều này là phép nới lỏng. Nếu nguồn cung khả dụng U_d được xác minh thì cần giao miền khả thi với [0,U_d] và giải lại. Không dùng tài sản được mua hoặc vay sau snapshot để tự sinh thêm VP. Ngưỡng hữu hạn không xác nhận có đủ nguồn lực để huy động.

## S3: chuyển nguyên vẹn các ví từ một lựa chọn

Với mỗi cặp s,d, lấy các phiếu hợp lệ có lựa chọn gốc s, trọng số w_i≥0. Chọn z_i∈{0,1}, x=Σw_i z_i, tối thiểu hóa x với x∈F_sd. Giữ N, chuyển toàn bộ VP của từng phiếu được chọn. Tối ưu toàn cục là nhỏ nhất trên mọi cặp trong mô hình một nguồn, một đích. Không tối ưu số ví, không chứng minh có thể mua chuộc hoặc kiểm soát các ví.

Infimum liên tục là cận dưới cho nghiệm ví trong cùng miền. Các trọng số hữu tỷ tạo một lưới số học chính xác: lấy bội chung mẫu số rồi ước chung tử số. Việc dịch một bước lưới tại đầu mút mở được suy từ chính dữ liệu, không mặc định cộng 1 VP. Các ví VP bằng 0 không cải thiện mục tiêu và được bỏ khỏi tìm kiếm tập con, nhưng vẫn thuộc N gốc.

Với tối đa 28 trọng số dương trong một nguồn, chia đôi và liệt kê tập con chính xác. Nguồn lớn hơn dùng tìm kiếm nhánh có cận, tối đa 10.000 nút mỗi hướng; nghiệm tham lam chỉ tạo chứng nhân và cận trên. Chỉ công nhận tối ưu khi duyệt đủ, đạt cận dưới lưới hoặc mọi hướng chưa hoàn tất đều có cận dưới không nhỏ hơn chứng nhân tốt nhất. Hết ngân sách tìm kiếm không đồng nghĩa bất khả thi. Tệp chứng nhận lưu phương pháp, số nút, cận dưới và trạng thái chứng minh của từng hướng.

## Điểm biên, số học và chứng minh thuật toán

Giữ nguyên cách chuẩn hóa nhãn và lỗi chỉ số của từng phiên bản lịch sử. Với một hướng, tổng chiếu cho từng nhãn là hàm affine theo x. Chia miền tại mọi nghiệm của so sánh hai tổng, tổng bằng 0, tổng bằng T và các đầu mút miền. Trên mỗi khoảng mở, dấu của mọi so sánh liên quan cố định, nên outcome của hàm Governance cố định. Đánh giá riêng tất cả điểm biên và một đại diện mỗi khoảng mở để thu đúng hợp các khoảng đích. Chọn đầu mút nhỏ nhất trên mọi hướng cho infimum toàn miền đã định nghĩa.

Điểm biên được tính bằng Fraction; chuyển sang Decimal với độ chính xác mở rộng trước khi gọi lõi Governance không chỉnh sửa. Các đầu mút thực tế có biểu diễn thập phân hữu hạn. Mã từ chối biểu diễn thập phân vô hạn thay vì làm tròn ngầm. Không dùng epsilon hoặc cộng 1 VP để tạo nghiệm tối thiểu. Giá trị đại diện khoảng mở chỉ để kiểm tra outcome và tạo chứng nhân, không phải phép xấp xỉ tối ưu.

Tên gọi chi phí cận biên trong mục này chỉ lượng VP thay đổi ít nhất hoặc infimum. Nó không phải đạo hàm và không mang đơn vị USD. Kết quả là phản thực tế trên tally, không chứng minh từng xảy ra thao túng.
''')
    write('CH3_3_3_1_COST_ASSESSMENT.md', r'''
# Đánh giá chi phí kinh tế

Không có trường hợp nào đủ chứng cứ để báo chi phí USD. Cột `money_cost_usd` để trống và cột trạng thái ghi `INSUFFICIENT_ECONOMIC_DATA`; giá trị thiếu không được thay bằng 0.

| Điều kiện bắt buộc | Kết luận trong hồ sơ |
| --- | --- |
| Đúng tài sản hoặc quyền tạo VP của từng đề xuất | Có tổng scoring từng phiếu, chưa có ánh xạ đầy đủ quyền có thể huy động sang VP phản thực tế |
| Kênh huy động khả thi đúng thời điểm | Chưa quan sát hợp đồng mua quyền, vay xuyên snapshot hoặc thỏa thuận chuyển phiếu đủ chứng cứ |
| Giá và đơn vị phù hợp | Giá MANA nếu có không đại diện giá một đơn vị VP hỗn hợp hoặc giá quyền biểu quyết |
| Thanh khoản | Thiếu độ sâu thị trường lịch sử cho từng tài sản và lượng cần huy động |
| Chi phí và giá trị thu hồi | Thiếu giá thoát vị thế, tổn thất, phí vay, thời hạn giữ, chi phí cơ hội và khoản hối lộ |
| Snapshot và scoring | Chỉ chuyển phiếu hợp lệ hoặc đưa VP đã có quyền tại snapshot vào mới phù hợp giả định; chưa đủ chứng cứ cho mọi kênh thực tế |

Với phương thức huy động k và cấu hình a, đặt V_jk(a) là VP hợp lệ có thể tạo ra tại đúng snapshot. Một bài toán chi phí có thể viết C*_jk=inf_a C_jk(a), với điều kiện phản thực tế đạt outcome mục tiêu và dòng tiền nằm trong ngân sách. Nếu tập phương án rỗng thì k không khả thi; nếu chưa biết tập phương án thì chi phí chưa xác định.

Kế thừa phân biệt ở 3.1.2, chi phí ròng có thể gồm khoản thanh toán tài sản, chuyển giao cho người bỏ phiếu, phí giao dịch, phí sử dụng vốn và chi phí cơ hội, trừ giá trị thu hồi phù hợp. Phải loại phần chồng lặp giữa các khoản. Vốn phải ứng trước là một ràng buộc dòng tiền riêng: tài sản có thể thu hồi sau này vẫn có thể đòi hỏi ngân sách ban đầu lớn. Không trừ thu hồi dự kiến khỏi yêu cầu tiền mặt tại mọi thời điểm.

Đối với chuyển ví, hàm tổng khoản chuyển giao phụ thuộc việc chấp nhận và cam kết của từng ví, chưa thể suy từ w_i. Đối với bổ sung phiếu, cần xác minh tập ví chưa tham gia và quyền VP tại snapshot trước khi định giá huy động. Đối với mua tài sản, phải xác minh thời điểm sở hữu tạo điểm, ảnh hưởng giá theo khối lượng và khả năng thu hồi.

Không nhân toàn bộ VP với giá MANA. Không dùng sổ lệnh năm 2026 để ước lượng thanh khoản năm 2021–2023. Theo giới hạn đã thiết lập ở 3.2.2, khoản vay chỉ tạo số dư tạm thời sau snapshot không tự làm tăng điểm tại snapshot cố định. Không coi flash loan là nguồn VP miễn phí; kênh vay xuyên snapshot nếu có cần chứng minh riêng.

Vì thiếu các đầu vào trên, nghiên cứu giữ hàm chi phí ký hiệu và kết quả VP. Không tạo giá tiền giả định, khoảng tiền thiếu căn cứ hoặc kết luận rằng ngưỡng VP nhỏ đồng nghĩa tấn công rẻ.
''')
    scope = f'''Đọc lại {s['source_proposals']:,} đề xuất và {s['source_votes']:,} phiếu; tái dựng mức B gồm {s['B']:,} đề xuất. Mẫu chính có {s['binding_B']:,} đề xuất binding, {s['binding_B_matching_official']:,} khớp và {s['binding_B_mismatching_official']} không khớp trạng thái chính thức. Giữ cả bảy sai khác. Mức C có {s['binding_B_in_C']:,} trường hợp trong mẫu này và không được dùng để chọn mẫu chính. Có {numeric:,} đề xuất có giá trị VP hữu hạn ở ít nhất một kịch bản; năm đề xuất không có phương án đạt mục tiêu trong cả ba miền đã định nghĩa.'''
    limits = '''Mọi kết quả phụ thuộc phiên bản Governance ứng viên. Deployment production chưa được xác minh cho toàn bộ mẫu; 49 đề xuất có khoảng trống chứng cứ DEFAULT và 10 có cờ lớp ngân sách chưa xác minh. DEFAULT được giữ như giả định ứng viên có gắn cờ, không được nâng thành sự thật triển khai. Không áp dụng các quy tắc này cho 1.011 đề xuất gần đây chưa có phiên bản lịch sử phù hợp. Không suy ra khả năng thay đổi quyết định quản trị thủ công hoặc thực thi từ tally phản thực tế.'''
    exclusion = table(['Lý do chưa tính', 'Số đề xuất'], list(s['exclusion_reasons'].items()))
    transfer_rows = [r for r in primary if r['scenario'] == 'TRANSFER_CONTINUOUS']
    insufficient_total = sum(r['proven_infeasible'] == 'True' and r['threshold_vp'] and
                             Decimal(r['original_total_vp']) < Decimal(r['threshold_vp']) for r in transfer_rows)
    threshold_text = f'Trong 415 trường hợp không khả thi ở S1, {insufficient_total} có tổng VP tham gia nhỏ hơn ngưỡng. Khi giữ tổng, không lựa chọn nào có thể đạt ngưỡng đó. Đây là một chứng nhận giới hạn theo tổng trong các quy tắc tương ứng, không khái quát cho mọi họ Governance. Năm trường hợp còn lại cần xét đúng miền lựa chọn và phiên bản, không quy toàn bộ bất khả thi cho thiếu tổng VP. Không có đề xuất mẫu chính có VP của winner ban đầu bằng đúng ngưỡng; hành vi tại dấu bằng được kiểm chứng bằng fixture thay vì suy từ mẫu thực nghiệm.'
    gap_rows = []
    for flag in ('False', 'True'):
        for scenario in names:
            subset = [r for r in primary if r['default_definition_gap'] == flag and r['scenario'] == scenario]
            counts = Counter(r['status'] for r in subset)
            gap_rows.append([flag, names[scenario], len(subset), counts['EXACT_MINIMUM'], counts['INFIMUM_ONLY'],
                             counts['FEASIBLE_UPPER_BOUND'], sum(n for status,n in counts.items() if status.startswith('INFEASIBLE'))])
    gap_table = table(['DEFAULT thiếu chứng cứ', 'Kịch bản', 'n', 'Tối thiểu', 'Infimum', 'Cận trên', 'Không khả thi'], gap_rows)
    write('CH3_3_3_1_SUMMARY.md', f'''
# Tổng hợp thực nghiệm mục 3.3.1

{scope}

## Trạng thái nghiệm

{status_table}

S1 có 608 chứng nhân, S2 có 1.017 ngưỡng toán học kèm chứng nhân và S3 có 608 phương án ví đạt outcome. S3 gồm 335 tối ưu đã chứng minh và 273 phương án chỉ cho cận trên. Số lượng trong bảng là theo từng kịch bản, không cộng thành số đề xuất độc lập. Không khả thi luôn có nghĩa trong miền một nguồn, một đích hoặc một đích bổ sung đã định nghĩa.

## Phân bố VP

{quantiles}

Các phân vị lấy nội suy tuyến tính trên thứ tự mẫu. Tệp CSV giữ số thập phân đầy đủ. Không trộn cận trên của tìm kiếm ví với phân bố nghiệm tối ưu. Các dòng INFIMUM_ONLY mô tả phân bố đầu mút không đạt, không phải lượng VP nhỏ nhất có thể thực hiện.

{comparison}

## Khác biệt theo loại và thời kỳ

{groups}

`GROUP_METRICS.csv` cung cấp thêm phân vị tách theo trạng thái và họ quy tắc. So sánh giữa loại và thời kỳ chỉ có tính mô tả: thành phần mẫu, ngưỡng và phiên bản khác nhau, chưa nhận diện tác động nhân quả của loại đề xuất.

Chuyển VP giữ tổng và chỉ thay đổi phân bố, còn bổ sung VP tăng tổng. Vì Governance còn kiểm tra ngưỡng và quy tắc hòa, không thể dùng duy nhất một nửa chênh lệch hai lựa chọn cho mọi đề xuất. Các nhánh có điều kiện nghiêm ngặt tạo 301 infimum ở S1 và 167 ở S2. Việc có nhiều đề xuất khả thi hơn ở S2 phản ánh miền nới lỏng nguồn cung chưa quan sát, không xác nhận khả năng huy động thực tế.

{threshold_text}

## Phạm vi loại trừ và sai khác

{exclusion}

Tổng loại khỏi mẫu chính là {s['excluded_proposals']:,}; vẫn có ba dòng NOT_EVALUATED cho mỗi đề xuất để bảo toàn dấu vết lựa chọn mẫu.

{mismatch_table}

Hai trường hợp tính ACCEPTED nhưng chính thức rejected vẫn được tối ưu tới REJECTED theo chính sách đã định nghĩa. Việc mục tiêu trùng trạng thái đã ghi nhận không được coi là đã thực hiện đảo trạng thái chính thức. Năm trường hợp FINISHED được giữ riêng.

{limits}

{gap_table}

Nhóm không có cờ thiếu DEFAULT vẫn chưa được chứng minh deployment production. Phân tách này chỉ thể hiện một chiều bất định nguồn.

Không có chi phí tiền tệ được xác định. Chưa có chứng cứ kết quả VP nhỏ là dấu hiệu đã xảy ra thao túng.
''')
    write('CH3_3_3_1_REVIEW.md', f'''
# Rà soát khoa học và tái lập

## Kiểm tra đã hoàn tất

{v['tests']} kiểm thử đạt, không lỗi và không thất bại. Xem `TEST_LOG.txt`. Các fixture kiểm tra trực tiếp điểm bằng ngưỡng, hòa, đầu mút mở, số thập phân, chênh lệch lớn, abstain, invalid, nhãn lặp và phiên bản thiếu. Bộ liệt kê lưới nhỏ so sánh miền nghiệm với gọi Governance trực tiếp; bộ liệt kê toàn bộ tập con đối chiếu cả thuật toán chia đôi và nhánh có cận. Giới hạn nút bằng 0 kiểm tra thuật toán không nhận cận trên thành tối ưu.

Kiểm tra chứng nhân riêng đọc lại CSV và đánh giá {v['independently_rechecked_witness_rows']:,} dòng bằng Governance, đối chiếu tổng phản thực tế, tổng trọng số ví, số ví và điều kiện đầu mút. Đây là kiểm tra chứng nhân độc lập với phép tìm điểm tối ưu, dùng chung lõi Governance đã kiểm chứng; không phải một implementation Governance độc lập hoàn toàn.

Chạy lại toàn bộ bằng mạng bị vô hiệu hóa cho {v['replay_csv_files_identical']} CSV giống từng byte. {v['source_files_unchanged']:,} tệp có trước nhiệm vụ giữ nguyên SHA256. Kiểm tra provenance xác minh raw và normalized theo hồ sơ nguồn. `VERIFICATION.json`, `PROTECTED_INPUTS.json`, `OUTPUT_MANIFEST.json` và `REPLAY_LOG.txt` ghi bằng chứng. Hàm runner cũng kiểm tra khóa duy nhất, liên kết metadata, phiếu, validation và catalog; tái dựng cả A/B và outcome gốc trước khi tối ưu.

## Đánh giá chứng minh

Tính đầy đủ của S1/S2 đến từ phân hoạch tại tất cả điểm đổi dấu của các so sánh affine trong họ Governance được hỗ trợ, không đến từ việc chương trình chạy thành công. Các khoảng mở và điểm biên được xét riêng. S3 chỉ báo tối ưu khi có chứng minh trong miền một nguồn, một đích. Cận trên hữu hạn không có tỷ lệ xấp xỉ được chứng minh; không gọi 273 trường hợp đó là nghiệm tối ưu hoặc gán độ chính xác phần trăm.

## Giới hạn còn lại

{limits}

Chưa tối ưu phối hợp nhiều nguồn hoặc nhiều đích; nhãn bất khả thi không áp dụng cho mọi hình thức thao túng. S2 chưa biết nguồn cung và tính không chia được của VP ngoài mẫu tham gia. S1 là phép nới lỏng quyền kiểm soát phiếu. S3 chứng minh tổ hợp trọng số có thể đảo tally, không chứng minh sự đồng ý, nhân thân hay khả năng mua chuộc của chủ ví. Chứng nhận không công bố danh sách địa chỉ mục tiêu.

Việc tái lập byte không tự chứng minh đúng quy tắc triển khai. Bảy sai khác, 49 DEFAULT và cờ ngân sách phải được giữ khi diễn giải. Giá trị tối thiểu hoặc infimum chỉ có hiệu lực đối với mục tiêu cụ thể đã chọn. Không dùng FINISHED như đồng nghĩa REJECTED.

## Mức sẵn sàng

Mục 3.3.1 đủ để báo cáo phân tích phản thực tế có điều kiện trên dữ liệu lịch sử. Có thể dùng các kết quả làm đầu vào xây dựng câu hỏi cho 3.3.2, nhưng chưa đủ căn cứ khẳng định điểm tới hạn của hệ thống hiện tại. Cần xác minh phiên bản triển khai hiện tại, scoring, tập ví đủ điều kiện, quyền huy động và dữ liệu kinh tế đúng thời điểm. Nhiệm vụ này không thực hiện 3.3.2, ABM hoặc Monte Carlo.
''')
    write('CH3_3_3_1_REPORT_DRAFT.md', f'''
# 3.3.1. Tính toán chi phí cận biên để lật ngược kết quả biểu quyết thực tế

Trong mục này, chi phí cận biên trước hết được đo bằng lượng quyền biểu quyết cần thay đổi, ký hiệu VP. Đại lượng này mô tả độ nhạy của kết quả kiểm phiếu trước một thay đổi giả định. Việc chuyển sang chi phí tiền tệ cần thêm bằng chứng về phương thức huy động quyền biểu quyết. Vì vậy, nghiên cứu tiến hành tính ngưỡng VP trước, sau đó đánh giá riêng khả năng định giá kinh tế.

{scope}

Đối với mỗi đề xuất, nghiên cứu giữ nguyên lựa chọn gốc, ngưỡng và phiên bản Governance ứng viên. Mục tiêu là chuyển ACCEPTED thành REJECTED hoặc ngược lại. Với năm trường hợp FINISHED, mục tiêu được quy định riêng là REJECTED. Trạng thái chính thức được giữ để đối chiếu, không dùng để điều chỉnh lượng VP tìm được. Sự thay đổi lựa chọn dẫn đầu, outcome tính từ phiếu và quyết định quản trị cuối cùng là ba kết quả khác nhau.

Ba kịch bản được xét. Kịch bản thứ nhất chuyển một lượng VP có thể chia từ một lựa chọn sang một lựa chọn khác và giữ tổng VP. Kịch bản thứ hai đưa thêm VP đã đủ điều kiện tại snapshot nhưng chưa bỏ phiếu vào một lựa chọn. Kịch bản thứ ba chuyển toàn bộ VP của từng ví đã tham gia, với các ví được chọn cùng xuất phát từ một lựa chọn và chuyển đến một đích. Nghiên cứu chưa tối ưu các dòng chuyển phối hợp từ nhiều lựa chọn.

Với tập phương án F đạt outcome mục tiêu, ngưỡng được định nghĩa là m=inf{{x:x∈F}}. Nếu m thuộc F, đó là lượng nhỏ nhất đạt được. Nếu m không thuộc F, nghiên cứu chỉ báo cận dưới và ghi riêng một phương án đạt mục tiêu. Cách phân biệt này cần thiết khi quy tắc yêu cầu bất đẳng thức nghiêm ngặt; cộng một VP hoặc một số rất nhỏ tùy ý sẽ tạo độ chính xác giả.

{status_table}

Kịch bản chuyển VP liên tục cho phép xác định đầy đủ miền nghiệm trong phạm vi giả định, với 307 mức tối thiểu đạt được và 301 cận dưới không đạt. Có 415 đề xuất không thể đạt mục tiêu bằng một lần chuyển giữa một cặp lựa chọn trong miền này. Kết quả không xác nhận người sở hữu sẵn sàng chuyển phiếu.

Kịch bản bổ sung VP cho 850 mức tối thiểu và 167 cận dưới không đạt; sáu trường hợp không có nghiệm. Các mức này là nhu cầu VP toán học. Do chưa quan sát đầy đủ những người đủ điều kiện nhưng chưa tham gia, nghiên cứu chưa xác nhận nguồn cung có thể đáp ứng. Đây cũng không phải VP mới sinh ra từ việc mua hoặc vay tài sản sau snapshot.

{comparison}

Chuyển theo ví nguyên vẹn cho 335 nghiệm tối ưu đã chứng minh và 273 phương án đạt mục tiêu nhưng mới xác định được cận trên. Có 415 trường hợp không khả thi trong miền này. Tính không chia được làm kết quả khác phép chuyển VP liên tục. Trung vị của nhóm nghiệm ví đã chứng minh là {s['scenario_results']['WHOLE_WALLETS_ONE_SOURCE']['quantiles_by_status']['EXACT_MINIMUM']['median']} VP; trung vị của nhóm chỉ có cận trên không được dùng như trung vị chi phí tối ưu. Các bảng theo loại và thời kỳ được trình bày trong tài liệu tổng hợp, với phân vị tách riêng theo trạng thái nghiệm.

Ngưỡng thông qua và cách xử lý hòa là thành phần thiết yếu của kết quả. Chuyển phiếu không tăng tổng VP trong khi bổ sung phiếu có thể tăng lượng VP đáp ứng điều kiện. Vì thế, một công thức chỉ dựa trên chênh lệch giữa hai lựa chọn không mô tả đầy đủ các phiên bản Governance. Phân tích giữa loại đề xuất và thời kỳ là mô tả, chưa chứng minh tác động nhân quả của ngưỡng hoặc loại đề xuất.

Không có đề xuất nào đủ căn cứ quy đổi thành chi phí USD. Tổng VP không ánh xạ thống nhất sang một tài sản có thể mua, còn dữ liệu về kênh huy động, thanh khoản lịch sử, chi phí vốn và giá trị thu hồi chưa đầy đủ. Theo mô hình chi phí đã xây dựng, cần tối ưu chi phí của phương thức huy động cụ thể dưới ràng buộc snapshot và ngân sách. Nghiên cứu giữ biểu thức chi phí ký hiệu, không nhân VP với giá MANA hoặc dùng thanh khoản năm 2026 để định giá giao dịch lịch sử.

{limits}

Các phép tính kiểm tra độ nhạy của outcome trong dữ liệu lịch sử. Ngưỡng VP thấp không phải bằng chứng thao túng đã xảy ra, và phương án đảo tally không chứng minh có thể đảo quyết định thực thi. Những giới hạn này xác định phạm vi sử dụng của kết quả khi nghiên cứu cơ chế phòng thủ ở các phần tiếp theo.
''')
    write('README.md', '''
# Tái lập mục 3.3.1

Chạy từ `D:\\BTL_Blockchain` với Python 3.10 trở lên. Chỉ dùng thư viện chuẩn và các module Baseline có sẵn. Không cài gói, truy cập mạng hoặc gửi giao dịch.

```powershell
python ch3_3_3_1/run_analysis.py
python ch3_3_3_1/verify.py
python ch3_3_3_1/render_reports.py
```

Lệnh đầu xác minh dữ liệu và tính lại toàn bộ. Lệnh thứ hai chạy kiểm thử, kiểm tra chứng nhân và tái lập vào `replay/` với socket mạng bị chặn, đối chiếu SHA256 của bốn CSV. Lệnh cuối sinh lại sáu tài liệu Markdown từ kết quả và bản xác minh. Không sửa `PROTECTED_INPUTS.json` để bỏ qua lỗi nguồn thay đổi.

Có thể chạy riêng kiểm thử:

```powershell
python -m unittest discover -s ch3_3_3_1/tests -v
```

Tham số mặc định: `--exact-wallet-limit 28`, `--wallet-node-limit 10000`. Đây là giới hạn tìm kiếm xác định cho mỗi hướng. Thay tham số có thể cải thiện chứng minh S3 nhưng làm thay đổi CSV. `--output` chỉ chấp nhận thư mục bên trong thư mục nhiệm vụ.

## Đọc kết quả

`CH3_3_3_1_VP_MARGIN_RESULTS.csv` có 8.556 dòng, khóa ghép `snapshot_id,scenario`. Mỗi đề xuất có ba dòng; 3.069 dòng thuộc mẫu chính B binding. Các dòng còn lại giữ lý do NOT_EVALUATED. Trường `vp_margin` là tối thiểu, infimum hoặc cận trên theo `bound_kind` và `status`; không đọc riêng cột này. Đơn vị là VP. `witness_vp` và outcome phản thực tế là chứng nhân, không nhất thiết tối ưu. Giá trị rỗng không phải 0.

`lower_bound_vp`, `upper_bound_vp`, `is_proven_optimum`, `is_exact_infimum` phân biệt chứng minh. Các chỉ số lựa chọn trong CSV bắt đầu từ 1. `original_raw_leaders_json` và `witness_raw_leaders_json` ghi tập chỉ số dẫn đầu, tách khỏi winner Governance và trạng thái chính thức. `selected_vp_values_json` chứa trọng số đã chọn; digest của vote ID giúp kiểm toán nhưng không công bố danh sách địa chỉ.

`DIRECTION_INTERVALS.csv` lưu mọi hướng liên tục và miền đích. `WALLET_DIRECTION_CERTIFICATES.csv` lưu cận và chứng nhận từng hướng ví. `GROUP_METRICS.csv` tổng hợp theo loại, thời kỳ và họ quy tắc, tách phân vị theo trạng thái. `SUMMARY.json` là số liệu máy đọc. Phân vị dùng nội suy tuyến tính theo chỉ số (n−1)p.

Mô hình, giới hạn và bằng chứng thuật toán ở `CH3_3_3_1_VP_MARGIN_MODEL.md` và `CH3_3_3_1_REVIEW.md`. Kết quả chỉ tối ưu một nguồn và một đích; S2 là miền nguồn cung nới lỏng. Tất cả kết quả phụ thuộc quy tắc ứng viên, chưa chứng minh deployment production.
''')
    print(f'Rendered six Markdown documents; numeric proposal union={numeric}, paired={len(ratios)}')


if __name__ == '__main__':
    main()
