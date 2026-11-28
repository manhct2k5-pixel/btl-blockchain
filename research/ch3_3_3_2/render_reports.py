"""Generate research narrative from the deterministic analysis, without altering inputs."""
import csv
import json
from collections import Counter
from fractions import Fraction as F
from analysis import ROOT, PREV, rows, quantile, frac, show


def write(name,text):
    (ROOT/name).write_text(text.strip()+'\n',encoding='utf-8')


def table(headers,records):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(map(str,r))+' |' for r in records])


def number(x,digits=4):
    return 'không xác định' if x in (None,'') else f'{float(x):.{digits}f}'


def main():
    s=json.loads((ROOT/'SUMMARY.json').read_text(encoding='utf-8'))
    v=json.loads((ROOT/'VERIFICATION.json').read_text(encoding='utf-8'))
    a=[r for r in rows(ROOT/'CH3_3_3_2_RESULTS.csv') if r['analysis_status']=='ANALYZED']
    groups=rows(ROOT/'GROUP_METRICS.csv')
    associations=rows(ROOT/'CONCENTRATION_ASSOCIATIONS.csv')
    names=['Chuyển VP liên tục','Thêm VP đủ điều kiện','Chuyển ví nguyên vẹn']
    scenarios=['TRANSFER_CONTINUOUS','ADD_ELIGIBLE_UNUSED','WHOLE_WALLETS_ONE_SOURCE']
    def dist(metric,subset=a):
        vals=[frac(r[metric]) for r in subset if r.get(metric,'')!='']
        return [len(vals)]+[number(show(quantile(vals,p))) for p in (F(1,4),F(1,2),F(3,4))]
    status_rows=[]
    for i,name in enumerate(names,1):
        c=Counter(r[f's{i}_status'] for r in a)
        status_rows.append([name,c['EXACT_MINIMUM'],c['INFIMUM_ONLY'],c['FEASIBLE_UPPER_BOUND'],
                            sum(n for k,n in c.items() if k.startswith('INFEASIBLE'))])
    status_table=table(['Kịch bản','Tối thiểu đạt được','Infimum không đạt','Cận trên khả thi','Không khả thi trong miền'],status_rows)
    normalized_table=table(['Kịch bản','Trạng thái','n chuẩn hóa được','Q25 m/V','Trung vị m/V','Q75 m/V'],
        [[names[scenarios.index(r['scenario'])],r['status'],r[f's{scenarios.index(r["scenario"])+1}_over_total_n'],
          number(r[f's{scenarios.index(r["scenario"])+1}_over_total_q25']),
          number(r[f's{scenarios.index(r["scenario"])+1}_over_total_median']),
          number(r[f's{scenarios.index(r["scenario"])+1}_over_total_q75'])]
         for r in groups if r['group']=='ALL' and not r['status'].startswith('INFEASIBLE')])
    concentration_table=table(['Chỉ tiêu sau đóng','n xác định','Q25','Trung vị','Q75'],
         [[metric]+dist(metric) for metric in ('participating_wallets','participating_vp','gini','hhi','top1_share','top5_share','top10_share')])
    grouped=[]
    for dimension in ('proposal_type','phase'):
        for value in sorted({r[dimension] for r in a}):
            subset=[r for r in a if r[dimension]==value]
            def median_status(i,status):
                vals=[frac(r[f's{i}_over_total']) for r in subset if r[f's{i}_status']==status and r[f's{i}_over_total']]
                return number(show(quantile(vals,F(1,2))))
            c=Counter(r['s1_status'] for r in subset)
            finite=c['EXACT_MINIMUM']+c['INFIMUM_ONLY']
            grouped.append([dimension,value,len(subset),finite,f'{100*finite/len(subset):.2f}%',
                            median_status(1,'EXACT_MINIMUM'),median_status(1,'INFIMUM_ONLY'),
                            sum(r['single_wallet_switch_exists']=='True' for r in subset)])
    grouped_table=table(['Nhóm','Giá trị','n','S1 hữu hạn','Tỷ phần S1 hữu hạn','Trung vị m/V tối thiểu','Trung vị m/V infimum','Có phiếu đơn đảo được'],grouped)
    allgroups_table=table(['Nhóm','Giá trị','Kịch bản','Trạng thái','n','Q25 VP','Trung vị VP','Q75 VP','Trung vị m/V'],
        [[r['group'],r['value'],names[scenarios.index(r['scenario'])],r['status'],r['n'],
          number(r[f's{scenarios.index(r["scenario"])+1}_vp_q25'],2),
          number(r[f's{scenarios.index(r["scenario"])+1}_vp_median'],2),
          number(r[f's{scenarios.index(r["scenario"])+1}_vp_q75'],2),
          number(r[f's{scenarios.index(r["scenario"])+1}_over_total_median'])]
         for r in groups if r['group'] in ('proposal_type','phase')])
    correlation_table=table(['Kịch bản','Trạng thái','Chỉ tiêu tập trung','n','Spearman mô tả'],
        [[names[scenarios.index(r['scenario'])],r['status'],r['feature'],r['n'],number(r['spearman_rho'])]
         for r in associations if r['group']=='ALL' and r['spearman_rho']!=''])
    closest=rows(ROOT/'THRESHOLD_PROXIMITY.csv')[:8]
    proximity_table=table(['Hạng theo |g|','Snapshot ID','Loại','Outcome','g=(T−W)/T'],
          [[r['rank_by_absolute_gap'],r['snapshot_id'],r['proposal_type'],r['original_outcome'],number(r['signed_gap_over_threshold'],8)] for r in closest])
    other=rows(ROOT/'S1_OTHER_OBSTRUCTIONS.csv')
    obstruction_table=table(['Snapshot ID','Outcome gốc','Tổng VP / T','Cờ DEFAULT'],
          [[r['snapshot_id'],r['original_outcome'],number(r['total_threshold_ratio']),r['default_definition_gap']] for r in other])
    gap_rows=[]
    for flag in ('False','True'):
        subset=[r for r in a if r['default_definition_gap']==flag]
        gap_rows.append([flag,len(subset),sum(r['s1_total_floor_obstruction']=='True' for r in subset),
                         sum(r['s1_other_obstruction']=='True' for r in subset),
                         sum(r['single_wallet_switch_exists']=='True' for r in subset)])
    evidence_table=table(['Thiếu chứng cứ DEFAULT','n','S1 thiếu tổng','S1 vướng khác','Phiếu đơn đảo được'],gap_rows)
    exact_gap=[frac(r['s3_minus_s1_vp']) for r in a if r.get('s3_minus_s1_interpretation')=='EXACT_DISCRETIZATION_GAP']
    gap_text=f'Trên {len(exact_gap)} nghiệm S3 đã chứng minh, trung vị chênh lệch giữa tối thiểu ví và ngưỡng S1 là {number(show(quantile(exact_gap,F(1,2))),6)} VP. Khi S1 chỉ có infimum, chênh lệch vẫn đo so với infimum, không giả định một nghiệm liên tục đạt được. Với 273 cận trên S3, chênh lệch chỉ là cận trên của khoảng cách tối ưu.'
    critical_table=table(['Điều kiện','Định nghĩa định lượng','Số đề xuất','Giới hạn'],[
         ['Ngưỡng phân bổ hữu hạn','S1 có tối thiểu hoặc infimum hữu hạn',608,'Một nguồn và một đích, VP chia được'],
         ['Thiếu tổng VP đạt ngưỡng','S1 không khả thi và V<T trong quy tắc áp ngưỡng',410,'Không loại S2 hoặc mọi chiến lược khác'],
         ['Vướng cấu trúc lựa chọn ứng viên','S1 không khả thi và không thuộc V<T',5,'Cả năm có khoảng trống DEFAULT'],
         ['Nhu cầu bổ sung hữu hạn','S2 có tối thiểu hoặc infimum hữu hạn',1017,'Chưa biết nguồn cung VP hợp lệ chưa dùng'],
         ['Một phiếu đủ sức chuyển outcome','Tồn tại ví và đích khác có G(S−w e_s+w e_d)=y*',s['single_wallet_switch_proposals'],'Không chứng minh động cơ hoặc quyền kiểm soát'],
         ['Biên nghiêm ngặt S1','m là infimum không thuộc miền đích',301,'Phải có x>m, không cộng epsilon tùy ý'],
         ['Biên nghiêm ngặt S2','m là infimum không thuộc miền đích',167,'Nguồn cung và điểm biên là hai điều kiện khác nhau']])
    scope=f'''Tập chính gồm {s['primary_B_binding']:,} đề xuất B binding lịch sử, với {s['primary_vote_rows']:,} phiếu và {s['unique_participating_wallets']:,} ví phân biệt xuất hiện trong mẫu. Mỗi chỉ tiêu tập trung được tính lại theo từng đề xuất từ đúng phiếu của B; không lấy đặc trưng mẫu C. Có một đề xuất tổng VP bằng 0 nên Gini, HHI, tỷ trọng và m/V không xác định. Bảy sai khác với trạng thái chính thức và 49 trường hợp thiếu chứng cứ DEFAULT được giữ nguyên.'''
    write('CH3_3_3_2_CRITICAL_THRESHOLD_MODEL.md', r'''
# Mô hình điều kiện tới hạn

## Phạm vi khái niệm

Điểm tới hạn là biên của miền hành động mà tại đó outcome Governance tính lại chuyển sang mục tiêu đã quy định, cùng những ràng buộc khiến biên đó đạt được hoặc không thể đạt. Hệ thống được mô tả bằng một họ điều kiện theo đề xuất, quy tắc và kịch bản, không có một con số VP chung cho toàn Decentraland. Đây là độ nhạy có điều kiện, không phải xác suất bị tấn công.

Kế thừa nguyên trạng S1, S2, S3 của 3.3.1, bao gồm chính sách ACCEPTED sang REJECTED, REJECTED sang ACCEPTED và FINISHED sang REJECTED. Mỗi hành động chuyển thuộc một nguồn và một đích. Kết quả không áp dụng cho chuyển phối hợp nhiều nguồn hoặc nhiều đích. S2 chỉ đưa vào quyền VP đã hợp lệ tại snapshot, không tạo quyền mới từ tài sản mua sau đó.

## Chỉ tiêu và đơn vị

Với đề xuất j, V_j=Σ_i w_ij là tổng VP đã bỏ phiếu; N_j là số ví đã tham gia, gồm cả phiếu VP bằng 0. T_j là ngưỡng được lưu, W_j là VP của winner theo đúng phép chiếu của Governance, không mặc định là max của vector raw nếu quy tắc có cách chiếu khác.

Ngưỡng m_js giữ nguyên trạng thái exact minimum, unattained infimum, feasible upper bound hoặc infeasible. Đặt q_js=m_js/V_j để so nhu cầu VP với quy mô đã tham gia. Với S3 chưa chứng minh, q cũng chỉ là cận trên. Không dùng q làm tỷ lệ tham gia toàn dân hoặc xác suất thành công. Mẫu số V_j bằng 0 làm q không xác định, kể cả khi S2 có nhu cầu hữu hạn.

Đặt h_js=m_js/T_j chỉ khi quy tắc thật sự có kiểm tra ngưỡng và T_j>0. Tỷ số này là quy mô thay đổi so với một chuẩn hành chính, không chứng minh x VP thực hiện được hoặc là chi phí tiền. Các họ early không kiểm tra ngưỡng bị đánh dấu không áp dụng. T_j=0 và giá trị thiếu được ghi trạng thái riêng, không tự thay mẫu số bằng 1.

Khoảng cách có dấu là d_j=T_j−W_j, đơn vị VP; chuẩn hóa g_j=d_j/T_j khi áp dụng và T_j>0. g>0 nghĩa winner thiếu ngưỡng, g=0 bằng ngưỡng, g<0 vượt ngưỡng. g nhỏ về trị tuyệt đối chỉ mô tả gần biên ngưỡng của winner; điều kiện lựa chọn hoặc hòa vẫn có thể ngăn outcome đổi. Không phân loại gần/xa bằng một phần trăm tự chọn. Tệp THRESHOLD_PROXIMITY xếp hạng toàn mẫu theo |g| và giữ dấu.

## Tập trung trong người đã tham gia

Với p_ij=w_ij/V_j, HHI_j=Σ_i p_ij², miền [1/N_j,1] khi V_j>0. Dùng thang 0–1. Gini_j=2Σ_i i w_(i)j/(N_j V_j)−(N_j+1)/N_j, với trọng số sắp tăng và giữ cả số 0. Đây là Gini mẫu chưa hiệu chỉnh về 1; tối đa với N hữu hạn là (N−1)/N. Tỷ trọng top-k là tổng k trọng số lớn nhất chia V_j, lấy toàn bộ nếu N_j<k. Báo k=1,5,10 như các kích thước nhóm mô tả, không phải chuẩn rủi ro.

V_j=0 hoặc không có phiếu làm toàn bộ chỉ tiêu tập trung không xác định. Chỉ số được tính riêng từng đề xuất. Không cộng VP của cùng một ví qua các snapshot rồi diễn giải là quyền tại một thời điểm. Không suy ví là người hoặc chủ sở hữu độc lập. Ủy quyền đã nằm trong trọng số ghi nhận, không được cộng thêm.

## Điều kiện ảnh hưởng của một phiếu và nhóm ví

Đặt A_j={i: tồn tại d≠s_i sao cho G_r(c,S−w_i e_si+w_i e_d,N,T)=y*}. A_j khác rỗng chứng minh một phiếu nguyên vẹn đủ đổi outcome trong kịch bản chuyển lựa chọn hợp lệ. Đếm mỗi ví một lần dù có nhiều đích. Thuật toán kiểm tra trọng số từng ví thuộc hợp khoảng đích S1, sau đó kiểm trực tiếp chứng nhân bằng Governance. Bộ xác minh độc lập gọi Governance cho toàn bộ ứng viên, không dựa vào khoảng.

Đối với nhóm ví, chứng nhân S3 từ 3.3.1 cho biết có một tập nguyên vẹn đạt mục tiêu. Số ví trong chứng nhân không phải số ví tối thiểu vì mục tiêu S3 tối ưu VP. Chỉ khi A_j khác rỗng mới chứng minh số ví tối thiểu để đổi outcome bằng 1. Không phát hành danh sách địa chỉ mục tiêu và không suy khả năng mua chuộc từ một tổ hợp trọng số.

## Đường bao năng lực có điều kiện

Cho b≥0 là ngân sách VP chia được tính theo V_j, không phải tiền. Khả năng đạt mục tiêu với x≤bV_j được xác định bởi b>q_js hoặc b=q_js và đầu mút được đạt. Với nghiệm không khả thi trả false; với V_j=0 trả không xác định cho chuẩn hóa.

CAPACITY_CURVES đánh giá tại mọi q quan sát của S1 và S2, lưu số đạt ngay dưới, đúng tại và ngay trên biên. Không chọn tùy ý các mức cao, trung bình, thấp. Mẫu số tổng và số có V>0 được ghi riêng; số không chuẩn hóa được không bị gán là an toàn. Những trường hợp không khả thi vẫn thuộc mẫu số có V>0. Đường S2 chưa ràng buộc nguồn cung nên là đường bao toán học. Tách ALL và hai nhóm DEFAULT để thấy phạm vi phụ thuộc chứng cứ, không dùng khớp outcome làm điều kiện chọn mẫu.

## Quan hệ mô tả

Spearman là tương quan giữa thứ hạng chỉ tiêu tập trung và thứ hạng q trong từng kịch bản, tách trạng thái nghiệm. Hạng hòa lấy trung bình; n<3 hoặc một biến hằng trả không xác định. Báo theo toàn mẫu, loại và thời kỳ. Không kiểm định giả thuyết, không có p-value hoặc khoảng tin cậy vì ví lặp qua đề xuất, thành phần loại và quy tắc không đồng nhất. Phân tách hiện có không phải mô hình nhân quả hay điều chỉnh đồng thời mọi yếu tố.

Tính toán phân loại dùng Fraction chính xác. Các tỷ số CSV hiển thị 40 chữ số có nghĩa; quyết định điểm biên không dựa vào chuỗi đã làm tròn. Phân vị nội suy tuyến tính tại (n−1)p và tách theo loại nghiệm. Đường năng lực lưu thêm phân số chính xác của b.
''')
    write('CH3_3_3_2_GROUP_ANALYSIS.md', f'''
# Phân tích điều kiện tới hạn theo loại và thời kỳ

{scope}

## Các điều kiện quan sát được

{critical_table}

{status_table}

Các nhóm điều kiện có thể giao nhau. Không cộng số nhóm thành số đề xuất độc lập. Bất khả thi chỉ có hiệu lực trong miền đã định nghĩa; không phải bất khả xâm phạm trước mọi chiến lược. Nhu cầu S2 hữu hạn không xác nhận nguồn cung.

## Ngưỡng tương đối

{normalized_table}

Tỷ số m/V bằng 0,5 nghĩa lượng thay đổi bằng một nửa tổng VP quan sát, không phải xác suất 50%. Giá trị S2 vượt 1 là có thể về toán học vì bổ sung không giữ tổng; điều đó không chứng minh lượng VP tương ứng tồn tại. Một trường hợp tổng bằng 0 làm S2 có 849/850 tối thiểu chuẩn hóa được.

{gap_text}

## Loại đề xuất và thời kỳ

{grouped_table}

development là đóng trước 01/01/2022 UTC; validation là năm 2022; final_historical là phần lịch sử từ 01/01/2023 theo phân chia Baseline. Đây là nhãn giai đoạn đã có, không được chọn lại theo độ nhạy. Catalyst chỉ có hai quan sát; không suy kết luận quần thể từ mẫu rất nhỏ.

Tỷ phần S1 hữu hạn khác nhau giữa nhóm nhưng không là tỷ lệ bị tấn công. Mẫu cuối lịch sử có thành phần quy tắc và loại đề xuất khác. Các trung vị exact và infimum tách riêng nên không được đọc như cùng một phép xếp hạng an toàn.

## Tổng VP và ngưỡng thông qua

410/415 trường hợp S1 không khả thi có V<T. Đối với các quy tắc áp ngưỡng tương ứng, mọi lựa chọn có VP không vượt V, nên giữ tổng không thể tạo một lựa chọn đạt T. Cả {s['total_floor_obstruction_with_finite_s2']} trường hợp này đều có ngưỡng S2 hữu hạn, cho thấy thay đổi miền hành động có thể tháo gỡ ràng buộc toán học của việc giữ tổng. Điều đó vẫn chưa xác minh nguồn cung VP chưa dùng. Năm trường hợp còn lại như sau:

{obstruction_table}

Cả năm đều dùng họ abstain_default ứng viên và lựa chọn gốc yes/no. Bốn grant có outcome FINISHED, mục tiêu REJECTED và V≥2T: dù phân bổ lại giữa hai lựa chọn, winner luôn có ít nhất V/2≥T. Trong nhánh ứng viên chưa nhận diện cặp hai lựa chọn này, outcome tiếp tục FINISHED. Một linked_wearables đang REJECTED có mục tiêu ACCEPTED; cặp yes/no không được nhánh ứng viên nhận diện nên không đạt ACCEPTED. Không coi đây là sự thật production, vì cả năm phụ thuộc khoảng trống DEFAULT.

{evidence_table}

## Khoảng cách tới ngưỡng

{proximity_table}

Đây là tám hạng đầu theo khoảng cách tuyệt đối chuẩn hóa, không phải tám trường hợp có rủi ro cao nhất. Toàn bộ thứ hạng có trong THRESHOLD_PROXIMITY.csv. Không có winner gốc bằng đúng ngưỡng trong mẫu chính; dấu bằng và hòa đã được kiểm tra bằng fixture ở 3.3.1. Khoảng cách gần không đủ nếu nhãn không được nhận diện hoặc điều kiện hòa chưa đổi.

## Tập trung và quan hệ mô tả

{concentration_table}

{correlation_table}

Trong S1, tương quan HHI với m/V của nghiệm tối thiểu là khoảng 0,254 và của nhóm infimum khoảng 0,118. Trong 335 nghiệm S3 đã chứng minh, tương quan khoảng 0,741. Các dấu dương không chứng minh tập trung làm hệ thống an toàn hơn: trọng số lớn vừa tăng ảnh hưởng của một phiếu, vừa có thể khiến mức VP phải chuyển nguyên vẹn lớn hơn. Nhóm S3 chỉ có cận trên có quan hệ khác và còn chịu giới hạn tìm kiếm. Không gộp thành hệ số tối ưu chung.

CONCENTRATION_ASSOCIATIONS.csv giữ thêm phân tách theo từng loại và thời kỳ. Không có kiểm định độc lập quan sát hoặc suy luận nhân quả. Quan hệ có thể chịu tác động của loại, quy tắc, outcome gốc, việc quan sát lặp ví và lựa chọn nhóm chứng minh được.

## Phụ lục phân vị theo trạng thái

{allgroups_table}

Các giá trị VP trong phụ lục làm tròn hai chữ số để đọc; tệp GROUP_METRICS.csv lưu độ chính xác cao hơn cùng cỡ mẫu và mẫu số. Nghiệm cận trên luôn được ghi FEASIBLE_UPPER_BOUND. Không xác định không được thay bằng 0.
''')
    write('CH3_3_3_2_CURRENT_SCOPE.md', '''
# Phạm vi kết luận về hệ thống hiện tại

## Kết luận

Đã xác định các điều kiện tới hạn có điều kiện trên 1.023 đề xuất B binding lịch sử 2021–2023. Chưa xác định điểm tới hạn của toàn bộ Decentraland năm 2026. Trong 1.011 đề xuất gần đây, hồ sơ Baseline chưa có ánh xạ phiên bản Governance lịch sử đủ điều kiện; không có đề xuất nào trong tập này được tính ngưỡng mới ở mục 3.3.2.

Ngày rà soát theo bối cảnh làm việc là 18/11/2026. Không đồng nhất ngày rà soát với ngày cập nhật hay hiệu lực của trang web. Các quan sát trực tuyến chỉ phục vụ đánh giá thiếu bằng chứng; chương trình tính toán không truy cập mạng, không chạy lại thu thập dữ liệu.

## Những gì nguồn công khai bổ sung được

README của [kho Governance chính thức](https://github.com/decentraland/governance) mô tả cấu hình ngưỡng qua biến môi trường. Nó không cung cấp lịch sử giá trị production tương ứng từng đề xuất. Vì vậy một giá trị ví dụ trong README không được dùng thay trường ngưỡng lịch sử.

Nguồn [outcome.ts trên nhánh master](https://raw.githubusercontent.com/decentraland/governance/master/src/entities/Proposal/outcome.ts) được đọc khi rà soát nhận diện cả DEFAULT_CHOICES và cặp yes/no. [utils.ts cùng nhánh](https://raw.githubusercontent.com/decentraland/governance/master/src/entities/Proposal/utils.ts) có khai báo DEFAULT_CHOICES. Đây là chứng cứ về nội dung nhánh được đọc, chưa phải deployment hoặc lịch sử dependency. Đặc biệt, nó không cho phép thay nhánh abstain_default ứng viên của năm trường hợp vướng khác trong 3.3.1 bằng mã nhánh hiện nay để tăng số nghiệm.

[Hướng dẫn điều kiện tham gia](https://docs.decentraland.org/dao/dao/what-do-you-need-to-participate) giải thích trọng số theo tài sản ở thời điểm tạo đề xuất. Nội dung khái quát này chưa cung cấp tập eligible nonvoters, toàn bộ tham số scoring hoặc phiên bản triển khai tại từng snapshot. [Hướng dẫn cơ chế DAO](https://docs.decentraland.org/dao/dao/how-does-the-dao-work) phân biệt bỏ phiếu và lớp thực thi. Không suy từ trang giới thiệu rằng toàn bộ lịch sử quyết định thủ công đã được xác minh.

URL và giới hạn từng quan sát được lưu trong CURRENT_EVIDENCE.json. Nhánh master là nguồn có thể thay đổi; chưa khóa được quan hệ deployment theo thời gian nên các file này không được dùng làm quy tắc số cho giai đoạn mới. Tài liệu trực tuyến hiện diện không tự chứng minh mọi giai đoạn đến năm 2026 dùng cùng mã.

## Điều kiện cần để tính riêng giai đoạn gần đây

| Bước cần xác minh | Chứng cứ cần có | Điều kiện cho phép tính |
| --- | --- | --- |
| Outcome và lựa chọn | Commit và dependency bất biến; lịch sử deployment theo khoảng thời gian | Ánh xạ được từng đề xuất, không chỉ chọn commit gần nhất |
| Ngưỡng | Cấu hình production hoặc ảnh đề xuất đúng thời điểm | T, labels và trạng thái không suy từ ví dụ hoặc API hiện tại thay lịch sử |
| Scoring và snapshot | Strategy version, params, network, block, state các nguồn và ủy quyền | Tái dựng VP hợp lệ và xử lý quyền ghi đè mà không đếm đôi |
| Phiếu cuối | Đủ dữ liệu, cập nhật hoặc thay phiếu, trạng thái final | Tái dựng tally và đối chiếu Snapshot trước khi dùng outcome chính thức |
| Lớp ngoài tally | Nhật ký điều chỉnh, ngân sách, quyết định và thực thi | Giữ outcome tính từ phiếu tách khỏi quyết định hành chính |
| Nguồn lực thực tế | Tập eligible không vote, quyền kiểm soát, kênh huy động và dữ liệu kinh tế | Chỉ khi đủ mới thu hẹp S2 hoặc định giá tiền |

Nếu có đủ năm lớp dữ liệu đầu cho một tập con, có thể lập cohort riêng, kiểm thử parity và điểm biên, sau đó lặp phép phân tích theo đúng quy tắc của tập con. Nguồn cung và chi phí tiền vẫn cần điều kiện riêng. Nhiệm vụ này chưa đạt điều kiện ánh xạ đó nên không tính mới cho 1.011 đề xuất.

## Cách diễn đạt trong báo cáo

Giữ nguyên tên mục theo đề cương của nhóm. Ngay dưới tên mục, nên ghi: “Phân tích các điều kiện tới hạn trên mẫu lịch sử 2021–2023 và đánh giá khả năng suy rộng tới hệ thống hiện tại.” Đây là đề xuất diễn đạt phạm vi bằng chứng, không tự thay đổi đề cương. Không công bố một ngưỡng VP hoặc ngân sách đại diện toàn Decentraland năm 2026.
''')
    write('CH3_3_3_2_ABM_IMPLICATIONS.md', f'''
# Đầu vào và yêu cầu kiểm chứng cho Chương 4

Mục này chỉ bàn giao đại lượng và yêu cầu thiết kế, không xây dựng hành vi ABM, chạy Monte Carlo hoặc thử cơ chế phòng thủ. Dữ liệu chính được mở rộng đúng về B binding: {s['primary_vote_rows']:,} phiếu, {s['unique_participating_wallets']:,} ví từng tham gia trong {s['primary_B_binding']:,} đề xuất. Đây không phải tổng thể đủ điều kiện hoặc danh tính tác tử độc lập.

## A. Đại lượng quan sát và tái dựng từ dữ liệu

| Đầu vào | Nguồn và đơn vị | Cách dùng hợp lệ | Giới hạn thông tin |
| --- | --- | --- | --- |
| Trọng số từng phiếu, lựa chọn, timestamp, snapshot | votes_recovered và metadata; VP, thời gian, chỉ số | Tái hiện mẫu tham gia có điều kiện; giữ cả số 0 và labels gốc | Không cho tác tử biết toàn bộ người sẽ vote trước khi họ xuất hiện |
| Loại và thời hạn đề xuất | metadata; phân loại và UTC | Phân tầng tình huống hoặc replay thời gian | Chỉ thuộc tính đã công bố ở thời điểm quyết định |
| Ngưỡng, phiên bản ứng viên | Baseline và kết quả 3.3.1; VP và commit | Mô phỏng có điều kiện trên quy tắc, giữ DEFAULT/deployment flag | Ứng viên không phải sự thật production đã xác minh |
| Phân bổ VP đã sử dụng, Gini, HHI, top-k | RESULTS; sau đóng, không đơn vị | Mục tiêu đối chiếu kết quả và kiểm cấu trúc mẫu | Không đưa thống kê sau đóng vào thông tin biết trước |
| Ngưỡng S1/S2 và trạng thái S3 | Kết quả 3.3.1; VP, loại cận | Mốc kiểm tính đúng thuật toán và miền khả thi | Không cho tác tử dùng đáp án hindsight như tín hiệu trước vote |
| Điều kiện tổng VP và phiếu đơn | RESULTS và bảng khoảng; boolean, số ví | Chọn tình huống kiểm tra ảnh hưởng cấu trúc | Quyền điều khiển ví, sự đồng ý và động cơ vẫn chưa biết |

Các ngưỡng tối ưu là đại lượng suy ra có điều kiện, không phải tham số sở thích quan sát. S3 có 273 cận trên chỉ dùng như chứng nhân hoặc khoảng, không làm nhãn nghiệm tối ưu huấn luyện. 410 trường hợp V<T là đối chứng cho tác động của việc giữ tổng, không đại diện toàn hệ thống an toàn.

## B. Đại lượng có thể ước lượng

Phân vị VP, phân bố số người tham gia và thời gian xuất hiện có thể ước lượng theo nhóm khi mô tả quần thể quan sát. Để hiệu chỉnh mô hình, giữ development đóng trước 01/01/2022, dùng validation năm 2022 và final_historical từ năm 2023 cho đối chiếu đã định trước. Tài liệu GROUP_ANALYSIS mô tả toàn bộ mẫu, nên phân vị toàn mẫu không phải bộ tham số fit không rò rỉ thông tin.

Ví lặp lại giữa đề xuất tạo phụ thuộc. Việc lấy mẫu phải giữ cấu trúc ví và đề xuất, hoặc nêu rõ đối chứng đã cố ý phá phụ thuộc. Không dùng kiểm định i.i.d. trên từng phiếu để tạo độ chắc chắn giả. Không suy eligible turnout từ tập ví đã tham gia.

## C. Đại lượng vẫn phải giả định hoặc bổ sung

Lợi ích riêng, sở thích, ngân sách và dòng tiền, chi phí cơ hội, mức chấp nhận hối lộ, cơ chế cam kết, khả năng phối hợp, cùng chủ giữa các ví, tập eligible nonvoters, quyền VP khả dụng, tín dụng, thanh khoản, giá trị thu hồi, niềm tin về phản ứng và xác suất thực thi đều chưa được nhận diện đầy đủ. Nếu đưa vào ABM, phải gắn nhãn giả định và công bố miền, đơn vị, nguồn cùng phân tích độ nhạy. Không chuyển m/V thành xác suất nhận hối lộ hoặc xác suất tấn công.

## Điều kiện phòng thủ cần được kiểm tra sau này

| Kết quả làm căn cứ | Yêu cầu thí nghiệm cần thiết ở Chương 4 |
| --- | --- |
| Đầu mút mở và quy tắc hòa | Đối chiếu đúng tại biên và hai phía, không cộng VP tùy ý |
| 410 trường hợp giữ tổng không đạt ngưỡng | Phân biệt tái phân bổ và bổ sung VP đã đủ điều kiện |
| S2 hữu hạn nhưng cung chưa rõ | Công bố hạn mức VP hợp lệ, không giả cung vô hạn như thực tế |
| 377 đề xuất có phiếu đơn đổi outcome | Kiểm ảnh hưởng tập trung dưới cùng nguồn lực và sở thích, không gán ví thật là kẻ tấn công |
| 335 tối ưu và 273 cận trên S3 | Đánh giá khoảng kết quả và sai số chứng minh riêng |
| Khác biệt loại, thời kỳ, DEFAULT | So sánh trong cùng cohort và quy tắc; tách bất định chứng cứ |

## Liên hệ câu hỏi nghiên cứu

RQ2: “Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?” Ngưỡng VP ràng buộc nhu cầu nguồn lực, nhưng utility và ngân sách vẫn cần đầu vào riêng. Lợi ích kỳ vọng dương không đảm bảo đủ vốn; đủ vốn không đảm bảo có quyền hợp lệ tại snapshot.

RQ3: “Hệ quả động lực học (dynamics) của các cuộc tấn công thao túng khi mô phỏng trên quy mô lớn là gì?” Các kết quả sau đóng chỉ cung cấp mốc đối chiếu tĩnh. Động lực cần lịch thông tin, quyết định và phản ứng theo thời gian; chưa được trả lời bằng thống kê hiện tại.

RQ4: “Hiệu năng của các cơ chế phòng thủ trong việc giảm thiểu rủi ro thao túng trên không gian ABM ra sao?” Các điều kiện tới hạn xác định tình huống cần kiểm tra. Khi so sánh cơ chế phải giữ cùng nguồn lực, mục tiêu, cohort và định nghĩa outcome. Chưa có kết quả hiệu năng phòng thủ trong mục này.
''')
    write('CH3_3_3_2_REVIEW.md', f'''
# Rà soát khoa học và kiểm chứng

## Kiểm tra đã thực hiện

Đã đọc và lập INPUT_AUDIT cho toàn bộ tệp ngoài cache của 3.3.1, bao gồm replay, mã, các CSV, SUMMARY và VERIFICATION; đọc lại các tài liệu Chương 3, Baseline và các bảng nguồn cần thiết. Audit ghi số byte, SHA256, cấu trúc và số dòng CSV. Bộ phân tích kiểm khóa metadata, ba scenario mỗi Snapshot ID, đơn vị VP, liên kết các hướng và chứng nhận ví, checksum CSV 3.3.1 và tổng phiếu B tái dựng.

{v['tests']} kiểm thử mới đạt, không lỗi hoặc thất bại. Các bài gồm chuẩn hóa và mẫu số 0, khoảng cách có dấu, phân loại V<T, điểm mở/đóng, khoảng đích có cận trên, nhiều khoảng, Gini qua công thức chênh lệch từng cặp được liệt kê đầy đủ trên các bộ nhỏ, HHI, bất biến theo hoán vị và đổi thang đo, phân vị, hạng hòa và tương quan không xác định. TEST_LOG.txt lưu chi tiết.

Xác minh độc lập đã kiểm số ví đơn đổi outcome của toàn bộ {v['proposal_singleton_counts_checked_by_direct_governance']:,} đề xuất bằng {v['direct_governance_calls']:,} lần gọi Governance trực tiếp. Kiểm này bỏ qua logic membership khoảng của chương trình chính, lưu cache theo lựa chọn và trọng số để không lặp phép tính giống nhau. Dùng lại cùng lõi Governance nên không phải xác minh production độc lập hoàn toàn. HHI được đối chiếu bằng phép tính float riêng với dung sai 1e−12; các phân loại vẫn dùng hữu tỷ chính xác.

Chạy lại chương trình với socket mạng bị chặn cho {v['identical_replay_csv_files']} CSV giống từng byte. {v['protected_files_unchanged']:,} tệp có trước nhiệm vụ giữ nguyên checksum. Không sửa 3.3.1, không tăng số nghiệm S3 tối ưu và không chạy lại thu thập dữ liệu. Xem VERIFICATION.json, OUTPUT_MANIFEST.json, PROTECTED_INPUTS.json và VERIFY_LOG.txt.

## Những diễn giải bị loại

Không dùng mẫu C đại diện B. Không gộp infimum thành tối thiểu, cận trên thành tối ưu hoặc dữ liệu thiếu thành 0. Không gọi chỉ số mô tả là xác suất tấn công. Không suy ví là người, nhóm cùng chủ hoặc chủ thể có động cơ thao túng. Một tổ hợp đạt outcome không chứng minh kênh hối lộ hoặc ngân sách thực tế.

Một đề xuất không có tổng VP dương làm tập trung và chuẩn hóa theo V không xác định. Đường năng lực lưu số quan sát không chuẩn hóa được riêng. Ngưỡng chuẩn hóa theo T chỉ dùng khi đúng quy tắc và T>0. Tỷ số CSV được làm tròn để hiển thị nhưng không dùng để quyết định biên.

## Bất định và tính khái quát

Giữ bảy sai khác trạng thái chính thức, 49 khoảng trống DEFAULT và cờ ngân sách. Mọi deployment vẫn chưa được chứng minh. Năm vướng S1 ngoài thiếu tổng đều ở nhóm DEFAULT nên kết luận đặc biệt có điều kiện. Nội dung nhánh mã hiện được xem không sửa được chứng cứ lịch sử đang thiếu.

Tương quan chỉ mô tả, không có p-value hoặc suy luận nhân quả. Mỗi đề xuất được tính như một quan sát trong thống kê, không gán trọng số theo số ví. Ví lặp qua đề xuất và sự khác nhau của loại, thời kỳ, quy tắc chưa được điều chỉnh bằng mô hình nhân quả. Tương quan trong S3 còn chịu chọn lọc bởi nhóm chứng minh được và tính không chia được của phiếu.

## Mức hoàn thiện Chương 3

Đủ cơ sở hoàn thiện bản thảo Chương 3 ở mức mô hình có điều kiện và phân tích phản thực tế lịch sử. Chưa đủ để khẳng định điểm tới hạn của toàn Decentraland năm 2026, xác suất bị tấn công hoặc chi phí tiền tệ thực tế. Phải giữ đoạn giới hạn này trong bản chính. Các đầu vào cho Chương 4 mới là đặc tả và yêu cầu kiểm chứng; không có chương trình ABM hoặc kết quả phòng thủ được tạo.
''')
    write('CH3_3_3_2_REPORT_DRAFT.md', f'''
# 3.3.2. Điểm tới hạn của hệ thống Decentraland hiện tại

Phạm vi bằng chứng của mục này là phân tích các điều kiện tới hạn trên mẫu lịch sử 2021–2023 và đánh giá khả năng suy rộng tới hệ thống hiện tại. Điểm tới hạn được hiểu là biên mà tại đó thay đổi quyền biểu quyết trong một kịch bản xác định làm outcome chuyển trạng thái. Mỗi đề xuất có quy tắc, ngưỡng và phân bổ phiếu khác nhau nên nghiên cứu không đặt một ngưỡng cố định cho toàn Decentraland.

{scope}

Để so sánh giữa đề xuất, nghiên cứu dùng tỷ số giữa ngưỡng VP và tổng VP đã tham gia, ký hiệu m/V. Chỉ tiêu phản ánh quy mô thay đổi so với số quyền đã được sử dụng. Nó không phải tỷ lệ tham gia của toàn bộ người đủ điều kiện và không phải xác suất tấn công thành công. Khoảng cách giữa VP của winner và ngưỡng thông qua được giữ có dấu; Gini, HHI và tỷ trọng các ví lớn mô tả tập trung trong người đã bỏ phiếu. Trường hợp tổng VP bằng 0 được để không xác định.

Điều kiện tới hạn thứ nhất là khả năng thay đổi phân bổ phiếu đang có. Có 608 đề xuất có ngưỡng S1 hữu hạn, trong đó 307 đạt được lượng nhỏ nhất và 301 chỉ có cận dưới không đạt. Trung vị m/V của hai nhóm lần lượt khoảng 0,4999 và 0,3028. Hai nhóm được giữ riêng vì quy tắc hòa hoặc bất đẳng thức nghiêm ngặt có thể khiến đúng điểm biên chưa đủ đổi outcome.

Điều kiện thứ hai là ràng buộc của tổng VP với ngưỡng. Trong 415 đề xuất không khả thi dưới S1, có 410 trường hợp tổng VP nhỏ hơn ngưỡng thông qua. Với tổng không đổi, chuyển lựa chọn không thể tạo đủ VP đạt ngưỡng. Cả 410 trường hợp đều có ngưỡng S2 hữu hạn, cho thấy giới hạn của phân bổ lại không phải bất khả xâm phạm trước miền hành động khác. Tuy vậy, nguồn cung VP hợp lệ chưa sử dụng vẫn chưa được xác minh. Năm trường hợp còn lại phụ thuộc nhánh lựa chọn yes/no của quy tắc DEFAULT ứng viên; do thiếu chứng cứ triển khai, kết luận cho nhóm này cần được giữ có điều kiện.

Điều kiện thứ ba liên quan tới việc đưa thêm quyền biểu quyết hợp lệ vào cuộc bỏ phiếu. Có 1.017 đề xuất có ngưỡng S2 hữu hạn. Tuy nhiên, dữ liệu chưa có đầy đủ những ví đủ điều kiện nhưng chưa tham gia. Các ngưỡng này xác định nhu cầu toán học, chưa xác nhận có đủ nguồn cung có thể huy động. Quyền có sau snapshot không tự trở thành VP hợp lệ cho cuộc bỏ phiếu đó.

Điều kiện thứ tư là tính không chia được và ảnh hưởng của từng phiếu. S3 giữ nguyên 335 nghiệm tối ưu đã chứng minh, 273 phương án mới cho cận trên và 415 trường hợp không khả thi trong miền một nguồn, một đích. Trong 377 đề xuất, tồn tại ít nhất một ví mà việc chuyển toàn bộ phiếu tới một lựa chọn khác làm outcome đạt mục tiêu. Kết quả chứng minh sức ảnh hưởng có điều kiện của phiếu, không chứng minh quyền điều khiển, thỏa thuận hối lộ hay động cơ của chủ ví. Số ví trong một chứng nhân S3 cũng không tự là số ví tối thiểu.

{grouped_table}

Độ nhạy khác nhau theo loại và thời kỳ. Trong giai đoạn development, 129/257 đề xuất có S1 hữu hạn; tỷ phần tương ứng ở validation là 386/652 và ở final_historical là 93/114. Thành phần đề xuất và phiên bản quy tắc thay đổi giữa các giai đoạn, nên khác biệt này chưa chứng minh hệ thống trở nên dễ bị tấn công hơn theo thời gian. Các phân vị riêng và cỡ mẫu theo loại nghiệm được lưu trong bảng phân tích nhóm.

Quan hệ giữa tập trung và ngưỡng cũng không đơn giản. Hệ số Spearman giữa HHI và m/V trong S1 khoảng 0,254 ở nhóm có tối thiểu và 0,118 ở nhóm infimum. Trong nhóm S3 đã chứng minh tối ưu, hệ số khoảng 0,741. Phiếu lớn vừa có thể quyết định outcome vừa làm lượng VP buộc phải chuyển nguyên vẹn lớn hơn. Những tương quan này chỉ mô tả mẫu quan sát, không có diễn giải nhân quả hoặc xác suất rủi ro; ví lặp lại và khác biệt về quy tắc vẫn là các giới hạn.

Nghiên cứu không ép các đề xuất thành ba mức rủi ro bằng các ngưỡng phần trăm tùy ý. Thay vào đó, đường bao năng lực biểu diễn số outcome có thể đổi theo lượng VP giả định, giữ riêng điểm biên đạt và không đạt. Mỗi điểm được lấy từ ngưỡng quan sát, không phải một chuẩn rủi ro chính thức. Với S2, đường bao vẫn phụ thuộc giả định chưa ràng buộc nguồn cung.

Các điều kiện trên nối với mô hình kinh tế của Chương 3 qua tính khả thi của hành động. Nhu cầu VP thấp có thể giảm lượng quyền cần huy động, nhưng không đảm bảo chi phí tiền thấp. Lợi ích kỳ vọng dương không đồng nghĩa có đủ ngân sách; đủ ngân sách cũng không đảm bảo tiếp cận được quyền hợp lệ tại snapshot. Outcome từ tally và quyết định thực thi phải tiếp tục tách biệt. Vì thiếu hàm huy động có chứng cứ, nghiên cứu không đặt một điểm tới hạn ngân sách bằng USD.

Đối với hệ thống năm 2026, tài liệu và mã công khai hỗ trợ nhận diện những lớp cần xác minh, nhưng chưa ánh xạ được phiên bản triển khai cho 1.011 đề xuất gần đây. Không dùng mã năm 2023 hoặc nội dung nhánh hiện nay thay cho toàn bộ lịch sử. Do đó, kết luận định lượng hiện chỉ áp dụng có điều kiện trên mẫu lịch sử, chưa xác định được điểm tới hạn của toàn bộ hệ thống hiện tại. Đánh giá nguồn và điều kiện mở rộng được trình bày trong tài liệu CURRENT_SCOPE.

Kết quả có thể chuyển sang Chương 4 dưới dạng phân bổ VP đã quan sát, nhóm đề xuất, ngưỡng ứng viên, miền hành động và các mốc kiểm tra outcome. Các tham số về lợi ích riêng, ngân sách, chấp nhận hối lộ, phối hợp và nguồn cung VP chưa tham gia vẫn cần dữ liệu hoặc giả định công khai. Các thống kê sau đóng chỉ dùng làm mục tiêu đối chiếu, không được coi là thông tin tác tử biết trước. Với các giới hạn được giữ rõ, Chương 3 đủ cơ sở hoàn thiện bản thảo phân tích lịch sử và đặc tả đầu vào cho thí nghiệm sau này.
''')
    write('README.md', f'''
# Tái lập mục 3.3.2

Chạy từ D:\\BTL_Blockchain với Python 3.10 trở lên, chỉ dùng thư viện chuẩn và module đọc/tally/Governance có sẵn. Không sửa các thư mục trước, không chạy collector, không có giao dịch blockchain, ABM hoặc Monte Carlo.

```powershell
python ch3_3_3_2/analysis.py
python ch3_3_3_2/verify.py
python ch3_3_3_2/render_reports.py
```

`analysis.py` kiểm tra checksum nguồn, cấu trúc và liên kết, tái dựng đúng phiếu B binding, tính chỉ tiêu mới và tổng hợp. `verify.py` chạy kiểm thử, đối chiếu số phiếu đơn bằng gọi Governance trực tiếp rồi replay với mạng bị chặn vào replay/. `render_reports.py` sinh các tài liệu Markdown từ kết quả và VERIFICATION. Xem RUN_LOG.txt, VERIFY_LOG.txt và TEST_LOG.txt cho lần bàn giao này. Có thể chạy riêng `python -m unittest discover -s ch3_3_3_2/tests -v`.

## Tệp dữ liệu

| Tệp | Khóa và ý nghĩa |
| --- | --- |
| CH3_3_3_2_RESULTS.csv | snapshot_id duy nhất; 2.852 đề xuất, 1.023 ANALYZED, 1.829 NOT_EVALUATED và lý do; một dòng/đề xuất |
| GROUP_METRICS.csv | group,value,scenario,status; cỡ mẫu, phân vị VP và tỷ số tách theo trạng thái, không gộp cận trên thành tối ưu |
| CONCENTRATION_ASSOCIATIONS.csv | group,value,scenario,status,feature; Spearman mô tả, không p-value |
| CAPACITY_CURVES.csv | scenario,default_gap_group,capacity_share_exact; số đạt bên dưới, tại và bên trên điểm biên |
| THRESHOLD_PROXIMITY.csv | snapshot_id; hạng theo trị tuyệt đối khoảng cách có dấu, không phân loại rủi ro |
| S1_OTHER_OBSTRUCTIONS.csv | snapshot_id; năm trường hợp S1 vướng ngoài thiếu tổng VP |

Các tiền tố s1/s2/s3 kế thừa đúng scenario và trạng thái 3.3.1. `vp_margin`, `lower_bound_vp`, `upper_bound_vp` có đơn vị VP; `over_total`, `over_threshold`, Gini/HHI/top-k và khoảng cách chuẩn hóa không có đơn vị. `signed_winner_threshold_gap_vp=T−W`. Tỷ số xuất 40 chữ số có nghĩa; phân loại và điểm biên dùng hữu tỷ chính xác. CSV không có công thức bảng tính động. Ô trống là thiếu, không áp dụng hoặc không xác định theo cột trạng thái, không phải 0.

`s3_witness_wallet_count` chỉ là số ví của chứng nhân đã có, không tối ưu số ví. `minimum_wallet_count_if_proven_one=1` chỉ khi kiểm tra độc lập có phiếu đơn đạt mục tiêu. Không có danh sách địa chỉ mới được xuất. Các trọng số nguồn được đọc trong bộ nhớ từ dữ liệu có sẵn.

Một đề xuất V=0 làm chuẩn hóa theo tổng và tập trung không xác định. Đường năng lực ghi `denominator_proposals`, `denominator_normalizable` và `normalization_undefined`; không dùng mẫu số tổng để ngầm coi trường hợp thiếu là không nhạy. Với S2 một ngưỡng hữu hạn trong trường hợp V=0 vẫn tồn tại ở đơn vị VP nhưng không có tỷ số m/V.

## Bằng chứng và giới hạn

PROTECTED_INPUTS khóa {s['protected_files_unchanged']:,} tệp có trước nhiệm vụ. INPUT_AUDIT lưu cấu trúc và hash tệp đã rà soát. OUTPUT_MANIFEST khóa các CSV; VERIFICATION ghi kiểm thử, đối chiếu trực tiếp và replay. CURRENT_EVIDENCE lưu URL và giới hạn của việc đọc nguồn công khai; chương trình phân tích/replay không truy cập web.

Tất cả kết quả về outcome phụ thuộc quy tắc ứng viên; giữ bảy mismatch, 49 DEFAULT và deployment chưa xác minh. Chưa đánh giá outcome cho cohort gần đây. Không coi tỷ số là xác suất, tổng ví đã vote là eligible universe hoặc VP là USD. Hướng dẫn diễn giải trong CRITICAL_THRESHOLD_MODEL, GROUP_ANALYSIS và CURRENT_SCOPE.
''')
    print('Rendered model, group analysis, current scope, ABM implications, review, report draft and README.')


if __name__=='__main__':
    main()
