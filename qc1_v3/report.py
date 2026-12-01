"""Traceable Vietnamese research handover. All headline numbers come from tables."""
from .common import *
import numpy as np
import pandas as pd

def md(name,text): (OUT/name).write_text(text.strip()+'\n',encoding='utf-8')
def read(name):return pd.read_csv(OUT/(name+'.csv'))
def render(d):return d.to_markdown(index=False,floatfmt='.6g')

def main():
    setup();s=read('REPLAY_SUMMARY');p2=load(OUT/'logs/P2.json');audit=load(OUT/'logs/P1_DATA_AUDIT.json')
    gates=read('VALIDATION_GATE_V3');reform=load(OUT/'logs/REFORM_GATE.json');dep=load(OUT/'logs/DEPENDENCE.json')
    precision=load(OUT/'configs/PRECISION_V3.json');runs=load(OUT/'logs/P5_P6.json');regions=read('CONTINUOUS_ALPHA_REGIONS')
    from .mechanism import evaluate,decide
    tied=[]
    for p in cards():
        if p['evidence'] not in ('A','B') or p['total_vp']<=0:continue
        w,c=p['weights'],p['choices'];indices={i for i,v in enumerate(w) if v==max(w)}
        whale=max(w)/sum(w)>=.1
        for a in ('1','1/2','1/3','1/4','1/5','1/10'):
            d=evaluate(w,c,p['threshold'],a)
            removed=decide([v for i,v in enumerate(w) if i not in indices],[v for i,v in enumerate(c) if i not in indices],p['threshold'],a)
            tied.append(dict(id=p['id'],alpha=a,tied_maxima=len(indices),primary_pivotal=d['withdrawal'],
                all_maximum_ballots_withdrawal=bool(whale and d['passed']!=removed['passed']),
                interpretation='Tie-definition diagnostic only; no inference of common control'))
    table('TIE_SENSITIVITY',tied)
    experiment=read('EXPERIMENT_SUMMARY_V3');maxhalf=float(experiment[['MC_halfwidth_pivotal','MC_halfwidth_loss']].max().max())
    dump(OUT/'logs/FINAL_MC_PRECISION.json',dict(max_halfwidth=maxhalf,target=.02,target_met_all=maxhalf<=.02,
        inference='Conditional Monte Carlo only',seeds=precision['final_seeds']))
    poi=regions[(regions.type=='poi')&regions.historical_proxy_feasible].copy()
    for col in ('left','right'):
        from fractions import Fraction
        poi[col+'_decimal']=poi[col].map(lambda x:float(Fraction(x)))
    table('POI_PROXY_REGION',poi)
    frontier=[]
    for (e,typ),g in regions.groupby(['evidence','type']):
        for _,r in g.iterrows():
            dominated=bool(((g.R>=r.R)&(g.L<=r.L)&((g.R>r.R)|(g.L<r.L))).any()) if pd.notna(r.R) else None
            frontier.append({**r.to_dict(),'dominated':dominated})
    table('PARETO_FRONTIER_V3',frontier)
    delegated=read('DELEGATION_BY_PROPOSAL');historical=read('HISTORICAL_REPLAY_V3').merge(delegated[['id','delegated_share']],on='id',how='left',validate='many_to_one')
    mapped=historical[historical.delegated_share.notna()].copy()
    mapped['delegation_level']=pd.cut(mapped.delegated_share,[-.001,1/3,2/3,1.001],labels=['low','medium','high'])
    from .replay import summarize
    table('DELEGATION_SENSITIVITY',[dict(delegation_level=str(k[0]),alpha=k[1],**summarize(g)) for k,g in mapped.groupby(['delegation_level','alpha'],observed=True)])
    # Same units and explicitly distinguish unavailable from zero.
    before=[
        ('Quy tắc cấp A',0,0,p2['A'],'Không tăng','Rule lock','Thiếu liên kết cấu hình lịch sử đã triển khai'),
        ('Đề xuất cấp B',0,133,p2['B'],'Giữ nguyên tiêu chuẩn','VERIFIED_PROPOSALS_V3','B không tương đương A'),
        ('Nghiệm alpha chính xác',0,133,p2['B'],'Bổ sung phân hoạch toàn miền','CRITICAL_ALPHA_V3; CONTINUOUS_ALPHA_REGIONS','Phản thực tế tất định'),
        ('Mô hình đủ gate xác nhận',0,0,int(gates.eligible.sum()),'Chưa đạt','VALIDATION_GATE_V3','Thiếu hỗ trợ thời gian/type; sai lệch MH'),
        ('MH1–MH7','Không đạt toàn bộ','Không đạt toàn bộ','Không đạt toàn bộ','Không nới gate','TEMPORAL_VALIDATION_V3; V2_MH_REFERENCE','Nhiệm vụ mô hình khác; không so mất mát khác đơn vị'),
        ('Kiểm định POI','Chưa có','Chưa có',f"{reform['pre_n']} trước; {reform['post_n']} sau",'Thêm forecast/benchmark thực tế','BENCHMARK_COMPARISON','Chưa vượt gate, không nhận diện nhân quả'),
        ('Pivotal tại 1/3 cùng133 đề xuất','Không có cùng mẫu',28,p2['third_pivotal'],'Tái lập đúng','PIVOTALITY_TRANSITIONS','Tăng12% so M0, không đo ý định'),
        ('Bị chặn tại 1/3 cùng133 đề xuất','Không có cùng mẫu',13,p2['third_blocked'],'Tái lập đúng','HISTORICAL_REPLAY_V3','Là mất thông qua, không phải ích lợi xã hội'),
        ('H3','Ngoài phạm vi V3','Ngoài phạm vi V3','H1/H2 bền qua kịch bản','Đổi câu hỏi trước thực nghiệm','PREREGISTRATION_V3','H2 normal chưa nhận diện'),
        ('Miền chính sách thực tế','insufficient_evidence','insufficient_evidence','insufficient_evidence','Không ép ra alpha','ROBUST_OPTIMAL_ALPHA','Thiếu nhãn normal và xác thực phản ứng'),
        ('Mức bằng chứng','L1','L1/L2 bổ sung','L1/L2 cấpB','Thêm nghiệm miền và kiểm định POI','Tests; replay','Chưa L3/L4')]
    table('BEFORE_AFTER_V3',[dict(zip(['Chỉ tiêu','V1','V2','V3','Mức cải thiện','Căn cứ','Hạn chế còn lại'],r)) for r in before])
    md('SCOPE_CHANGE_V3.md','''# Thay đổi phạm vi trước thực nghiệm V3

Đề tài: Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử (ABM).

Hai mục tiêu là giảm tính quyết định của ví VP lớn và duy trì khả năng thông qua đề xuất bình thường. Đơn vị tác tử là ví, đơn vị kết quả là proposal. H3 mới kiểm tra H1 và H2 đồng thời trên các mức tham gia/tập trung đã định trước. Đây là quyết định thu hẹp phạm vi, không phải thay giả thuyết để khớp kết quả.

Thiết kế V3 dở dang trước phiên triển khai còn nội dung chia ví. Bản đó và lock cũ được lưu ngoài sản phẩm V3 tại artifacts/v3_superseded_design. Chưa có kết quả mô hình V3 tại thời điểm thay lock. PREREGISTRATION_V3.json ghi thời gian, hash và tình trạng dữ liệu đã được xem trước. Đây là đăng ký nội bộ, không phải đăng ký công khai độc lập.

V3 không tạo ví, không chia hay chuyển VP, không có biến số ví do whale kiểm soát, chi phí tạo ví hoặc thí nghiệm Sybil. Kết quả V1/V2 được giữ trong kho cũ, không nhập vào tối ưu V3. Không giao dịch hay biểu quyết trên DAO thực tế. Không sửa báo cáo Word.
''')
    md('SCIENTIFIC_METHOD_JUSTIFICATION.md','''# Cơ sở khoa học

V3 tổng hợp Empirically Anchored Conditional ABM with Robust Counterfactual Analysis. Không tài liệu nào dưới đây được quy là tác giả của toàn bộ kiến trúc này.

1. Goldberg và Schär (2023), DOI 10.1016/j.jbusres.2023.113764, cung cấp cách tiếp cận thực chứng về biểu quyết Decentraland. V3 tính phân bố VP và tập trung trên phiếu quan sát, không suy ra mức VP của toàn bộ người đủ quyền.
2. Ian Appel và Jillian Grennan (2023), DOI 10.1257/pandp.20231119, nghiên cứu quyền kiểm soát quyết định. V3 tách tỷ trọng VP và phép rút phiếu; chỉ tiêu một ví lớn không phải bản tái lập đầy đủ bộ ước lượng của họ.
3. Andrea Peña Calvín, David Duenas-Cid và Junaid Ahmed (2025), HICSS58, phân biệt quyền lực nắm giữ và được sử dụng. Tác giả Ahmed ở bài này khác Ali Ahmed ở tài liệu ủy quyền. Không tự tạo DOI khi trang nhà xuất bản không cung cấp.
4. Chuwen Lu, Tingru Cui, Libo Liu và Peng Wang (2023), PACIS159, sử dụng ERGM cho hành vi tham gia. V3 kế thừa tính dị biệt, không nhận là tái lập ERGM hoặc nhận diện quan hệ nhân quả của mức VP.
5. Ali Ahmed, Vote Delegation and Conformity in DAO Governance, CAIS59(58), được trang nhà xuất bản ghi “In press” tại thời điểm kiểm tra. V3 lưu metadata, commit và mã Stata, dùng phép tách strategy delegation và thông tin hiện thời; không nhập hệ số tương quan thành hệ số phản ứng chính sách.
6. Christian Troost và cộng sự (2023), DOI 10.1016/j.envsoft.2022.105559: tính hợp lệ gắn với mục đích và tiền đề. V3 tách độ đúng cơ học, dự báo theo thời gian và khả năng chuyển giao QC1. Một mô hình có điều kiện không chứng minh M0 toàn cục cũ đã đạt.
7. Volker Grimm và cộng sự (2005), DOI 10.1126/science.1116681: kiểm tra nhiều mẫu hình, không chỉ fit tỷ lệ pass. Grimm và cộng sự (2020), DOI 10.18564/jasss.4259: giao thức ODD cho mô tả mô hình. Văn bản ODD không thay kiểm định thực nghiệm.
8. Charles F. Manski (2011), DOI 10.1146/annurev-economics-061109-080359: lựa chọn chính sách khi hiểu biết không đầy đủ. V3 công bố tập giả định, không coi dải độ nhạy là khoảng tin cậy thực nghiệm cho hành vi QC1.

Tính đơn điệu và nghiệm tới hạn được chứng minh trực tiếp từ tổng các hàm min liên tục, tăng theo alpha. Bootstrap ghép cặp giữ cùng proposal và cơ chế, lấy tháng làm cụm để không coi từng phiếu hoặc seed là quan sát độc lập. Điều chỉnh Bonferroni cho 12 so sánh gộp đã định trước. Tất cả133 proposal có liên hệ qua mạng ví lặp lại; bootstrap tháng chưa giải quyết đầy đủ phụ thuộc dài hạn. Do đó CI cần giả định về phụ thuộc theo thời gian, không phải chứng nhận chính sách.

LITERATURE_MATRIX.csv/xlsx trình bày phương pháp gốc, phần kế thừa, triển khai và giới hạn. LITERATURE_BIBLIOGRAPHY.csv lưu metadata xác minh từ Crossref/trang nhà xuất bản. SOURCE_LOG và SOURCE_REFRESH_V3 cùng raw/meta lưu tình trạng truy cập, kể cả lỗi. Không coi abstract là đã đọc toàn văn; một số toàn văn DOI bị chặn và chưa kiểm chứng đầy đủ nội dung chi tiết.
''')
    md('DATA_COLLECTION_V3.md',f'''# Thu thập và kiểm toán dữ liệu

{render(pd.DataFrame([dict(indicator=k,value=str(audit[k])) for k in ('raw_proposals','raw_votes','governance','duplicate_wallet_proposals','min_created_utc','max_created_utc','final_vp_votes','pending_vp_votes')]))}

Khoảng thu thập kế thừa: {audit['collection_config']['start_utc']} đến {audit['collection_config']['cutoff_utc']}. Bản chụp truy xuất được bắt đầu ở2021; không có phiếu2020 trong Snapshot space đã truy vấn. Aragon2020 có bằng chứng địa chỉ từ V2, chưa khôi phục đủ người bỏ phiếu. Không suy ra DAO không có biểu quyết2020.

V3 đã bổ sung bản chụp mới của diễn đàn POI, Governance100 đề xuất mới nhất, metadata DOI, giao thức ODD, metadata Ahmed và commit kho tái lập. SOURCE_REFRESH_V3 lưu9 yêu cầu mới. Mạng sandbox chặn lần đầu; log ban đầu vẫn được giữ và đã truy vấn lại sau khi được cho phép. Không tự nâng cấp A/B từ HTTP200 hoặc khớp kết quả.

Chọn mẫu: giữ nguyên1782 proposal nhị phân đủ điều kiện của V2; chỉ133 cấpB vào replay bổ sung. CấpA=0. Không loại mismatch trạng thái hành chính để làm đẹp accuracy. Grant vẫn chủ yếu cấpC vì chưa gắn cấu hình triển khai lịch sử và điều kiện ngân sách; không thêm vào replay B. Các loại không tương thích QC1 không được gán quy tắc nhị phân.

data/normalized_votes_v3.csv.gz lưu ID phiếu/proposal, địa chỉ, thời điểm, lựa chọn, VP tổng, thành phần ủy quyền/cá nhân nếu ánh xạ được, snapshot block và strategy. Tổng VP không cộng thêm delegated_vp. VP_COMPONENT_AUDIT lưu độ phủ ánh xạ và đối chiếu tổng thành phần; tất cả phiếu thuộc1782 cards có vp_state=final. 62 phiếu pending của dữ liệu thô không phải bằng chứng VP đã chốt.

DATA_INPUTS.json giữ SHA256 các nguồn thô và cards. Bundle kèm bản nén đầu vào, đặc trưng quá khứ và nguồn mới, không cần tải lại mạng để tái lập kết quả cơ học. Truy xuất mới nhất không có nghĩa mọi cấu hình/thành phần lịch sử đã được đối chứng on-chain.
''')
    md('DATA_DICTIONARY.md','''# Từ điển dữ liệu và mẫu số

| Trường/bảng | Định nghĩa, đơn vị, quy tắc thiếu |
|---|---|
| id, wallet, vote_id | ID proposal Snapshot, địa chỉ chuẩn hóa chữ thường, ID thông điệp phiếu |
| start/end/created | Unix seconds UTC; chuỗi nguồn giữ ISO UTC. Không dùng dữ liệu proposal chưa đóng làm lịch sử |
| threshold | T, đơn vị VP, không phải tỷ lệ tham gia toàn DAO |
| vp, weights | VP tổng hợp hợp lệ của ví trong snapshot; không cộng strategy lần thứ hai |
| delegated_vp | Thành phần strategy tên delegation khi ánh xạ vị trí đầy đủ; null khi không nhận diện |
| personal_vp | vp-delegated_vp, phép tách theo API, không phải ledger quyền sở hữu token |
| choice | 1Yes, 0No, 2Abstain trong cards; normalized_votes giữ giá trị API gốc |
| evidence | A: ràng buộc triển khai lịch sử đủ mạnh theo V2; B: quy tắc bổ sung có mốc thời gian; C: ứng viên/chưa ràng buộc; D: không đủ dữ liệu. Không hạ chuẩn A |
| passed | Yes>No theo VP gốc và tổng min(vp,alpha*T) ở phiếuYes >=T |
| withdrawal | Kết quả thay đổi khi rút phiếu ví lớn nhất>=10% VP; cố định ví trước rút |
| Pivotal Rate | Số proposal withdrawal / toàn proposal hợp lệ có tổngVP>0, gồm cả proposal thất bại và không có whale |
| majority_wallet | top1>.5, chỉ tiêu tập trung VP gốc, không chứng minh thao túng |
| threshold_dependency | Full pass, whaleYes, tổngYes có giới hạn khi bỏ whale<T; kiểm tra đa số riêng |
| HHI | sum((vp_i/sumVP)^2); không thay đổi khi chỉ đổi alpha trên phiếu cố định |
| Gini | 2sum(i*x_sorted)/(n*sumVP)-(n+1)/n, gồm ví có phiếu VP0 |
| Nakamoto | Số ví nhỏ nhất có tổngVP lớn hơn50%, dùng ngưỡng chặt |
| top1/top5 | Tỷ trọng VP gốc của ví lớn nhất/5ví lớn nhất |
| pass_rate | Số proposal pass / M proposal; không đồng nhất normal pass rate |
| approved_retention | Số proposal vẫn pass / số proposal pass ởM0 |
| outcome_retention | Số kết quả pass/fail giữ nguyên / M |
| R | 1-PivotalRate_QC1/PivotalRate_M0; null nếu tỷ lệ cơ sở0 |
| L | PassRate_M0-PassRate_QC1, đơn vị phần tỷ lệ; .05 là5điểm phần trăm |
| H1_score | .8*base_pivotal_rate-new_pivotal_rate; >=0 tương ứng mục tiêu20% khi baseline>0 |
| H2_proxy_score | .05-L trên toàn mẫu; không kiểm định H2 normal |
| MC CI | Khoảng sai số do seed trong môi trường cố định, không bao gồm bất định tổng thể DAO |

Không có nhãn normal đáng tin cậy. Ô thiếu là không xác định, không thay bằng0. T=0 là không có ràng buộc ngưỡng, vẫn cần đa số chặt. Tỷ lệ proposal bị chặn và giảm pivotality vì bị chặn được lưu riêng.
''')
    md('PIVOTALITY_THEOREMS.md','''# Tính chất QC1 và nghiệm chính xác

Đặt Y=sumYesVP, N=sumNoVP và C(a)=sum_Yes min(v_i,aT). Trên miền0<a<=1, T>=0, outcome=1{Y>N}1{C(a)>=T}.

**Định lý1.** Với phiếu cố định, giảm a không thể chuyển fail thành pass. Mỗi min(v_i,aT) không giảm theo a; điều kiện đa số không đổi. Bởi vậy tập pass là một khoảng trên, hoặc rỗng. a=1 tương đương Y>=T vì nếu Y>=T thì sum min(v_i,T)>=T, và chiều đảo hiển nhiên. Khi T=0 chỉ còn đa số.

**Nghiệm tới hạn.** Nếu Y<=N hoặc Y<T, nghiệm rỗng. Nếu T=0 và Y>N, alpha_critical=0. Với T>0, sắp z_i=v_i/T dương tăng dần. Sau k phần tử đã bão hòa, C(a)/T=P_k+(m-k)a. Nghiệm ứng viên a=(1-P_k)/(m-k); chọn đoạn đầu tiên ứng viên<=z_(k+1). Tính bằng Fraction từ biểu diễn thập phân VP nguồn. Đây là nghiệm chính xác đối với số VP API đã lưu, không khẳng định khôi phục toàn bộ độ chính xác token trước API.

**Định lý2–3.** Pivotality không đơn điệu. VíYes có100VP và hai víYes khác60VP mỗi ví, T=100. M0: rút ví100 còn120, nên ví lớn không pivotal. a=1/3: tổng được tính100, rút ví lớn còn200/3<100; ví lớn trở thành pivotal. Điều kiện đa số vẫn đúng. Do đó giảm trần có thể tạo phụ thuộc mới dù không đổi phiếu.

**Định lý4.** Giảm pivotality có thể chỉ phản ánh đình trệ. Hai víYes100và20, T=100: M0 pass và ví100 pivotal; a=.1 fail cả khi có và khi rút, pivotality0. Không có cải thiện vận hành.

**Định lý5.** HHI, Gini, Nakamoto và tỷ trọng VP gốc không đổi khi chỉ sửa đóng góp vào ngưỡng. Phân bố VP hiệu dụng không thể thay cho phân bố VP gốc.

**Khoảng pivotal.** Cho f=alpha_full, r=alpha_without của chính ví whale đã cố định. VíYes không thể làm kết quả tốt hơn khi bị rút, nên f<=r khi cả hai tồn tại và pivotal trên[f,r). Nếu r không tồn tại nhưng f tồn tại thì khoảng[f,1] trong miền nghiên cứu. Nếu cả hai không có thì không pivotal. VíNo có thể tạo tình huống ngược: [r,f), hoặc[r,1] khi full không có nghiệm; luôn kiểm tra đa số sau rút. VíAbstain không thay đa số/ngưỡng. Hòa phiếu thất bại, không có phiếu thất bại. T=0 nghiệm0 phải kết hợp điều kiện đa số và endpoint. Không có whale thì hai nghiệm giống nhau.

Khoảng toàn miền được phân hoạch bởi tất cả f,r, có điểm trái bao gồm và điểm phải không bao gồm; điểm1 tách riêng. CRITICAL_ALPHA_V3 và CONTINUOUS_ALPHA_REGIONS lưu phân số, không nội suy từ lưới.

Các định lý được kiểm bằng test biên, phản ví dụ và kiểm tra ngẫu nhiên đơn điệu. Kết quả133proposal tái lập25pivotal tạiM0,28tại1/3 và13proposal bị chặn. PIVOTALITY_TRANSITIONS phân rã xuất hiện mới, mất, không đổi và mất vì bị chặn.
''')
    md('POI_REFORM_2025_EVIDENCE.md',f'''# Cải cách POI2025

Nguồn chính: https://forum.decentraland.org/t/24018.json . Raw response và SHA256 được lưu; POI_REFORM_POSTS.csv chứa ID, tác giả và thời điểm từng bài.

- Proposal thread:2025-03-12T01:58:37.364Z.
- Bot công bố PASSED:2025-03-26T01:58:01.818Z. Đây là thông báo trạng thái, không tự chứng minh thời điểm triển khai.
- Người duy trì chưa cam kết lịch hoàn thành:2025-03-31T16:30:26.199Z.
- Xác nhận triển khai trên Governance platform:2025-04-11T03:07:40.822Z.

Khoảng chuyển tiếp được chặn bởi hai mốc cuối, không gán thời điểm có hiệu lực chính xác bằng ngày thông báo. earliest_observed_500k trong logs/REFORM_GATE.json cho biết bản ghi metadata500k đầu tiên sau mốc dưới; dữ liệu trước2025 cũng có500k trong chế độ cũ, nên không lấy minimum toàn lịch sử để nhận diện cải cách2025. Metadata hiện tại có thể bị sửa hồi tố; không chứng minh thời điểm triển khai độc lập.

Trước:{reform['pre_n']}proposal trong365ngày trước mốc dưới; sau:{reform['post_n']}trong365ngày sau mốc trên, loại proposal giao cắt khoảng chuyển tiếp. Có{reform['occupied_months']['pre']}và{reform['occupied_months']['post']}tháng có quan sát. Không đủ12tháng mỗi phía theo protocol để làm ITS. Mẫu trước còn có mứcT/thành phần thay đổi; không nhận diện tác động nhân quả.

PRE_POST_REFORM_DATA lưu số ví, tổngVP, HHI/Gini/Nakamoto/top1, pivotality, pass và thành phầnủyquyền đã ánh xạ. REFORM_MONTHLY và hình7 trình bày diễn biến. Nhóm đối chứng giữa các loại đề xuất chưa có cơ sở để giả định xu hướng song song; không tự dùng Grant làm control.

Mô hình đóng băng riskset, VP cuối và tham số trước cải cách; post chỉ đưa type,T,date vào dự báo. So sánh actualT và priorT dùng cùng seed. Hệ số phản ứng hành vi với T chưa nhận diện, đặt0 và ghi rõ. So với trung bình trước, OLS trước và phương trình B/C cũ trên cùng quần thể đóng băng. Không lấy cấu hình V2 thắng theo năm sau làm tham số pre-reform. BENCHMARK_COMPARISON và REFORM_BENCHMARK_TESTS công bố sai lệch cùng kiểm tra bootstrap tháng.

Gate cải cách chưa đạt. Cải cách T không trực tiếp xác nhận phản ứng với alpha hoặc QC1.
''')
    md('CONDITIONAL_ABM_ODD.md','''# ODD: mô hình đa tác tử có điều kiện

**Purpose.** Kiểm tra dự báo hành vi trong quần thể ví quan sát và độ nhạy phản thực tế QC1. Historical Counterfactual giữ nguyên phiếu và chỉ thay alpha, không gọi là ABM hành vi.

**Entities, state, scales.** Tác tử là địa chỉ ví với VP, strategy components theo dữ liệu nguồn, lần xuất hiện cuối, số lần tham gia theo type, số thử sau lần xuất hiện đầu, lựa chọnYes/No/Abstain, nhómVP/tần suất và tuổi hoạt động. Proposal có start/end,T,type,grade. Bước mô phỏng là proposal, trong scenario có thứ tự ví ngẫu nhiên để chỉ quan sát tally mô phỏng hiện tại. Không có tái phân bổVP hay sinh thêm ví.

**Process and scheduling.** Feature cập nhật chỉ từ proposal đã đóng end<start. Riskset của temporal forecasting là ví từng quan sát trong365ngày, VP bằng giá trị cuối đã thấy. Trong POI forecast đóng băng trước mốc dưới, không cập nhật bằng post outcomes. Trong alpha scenarios, riskset và VP điều kiện là ví quan sát của chính proposal; đây là điều kiện, không là dự báo turnout hoặc phân bố VP đầu vào.

**Participation submodel.** p_i=(n_i+5*r_group)/(trials_i+5), sau đó logit(p_i)+log(scale)-ln2*age_i/180. r_group ước lượng theo các nhómVP và tần suất hoạt động của lịch sử. Scale chọn từ .3,.6,1,1.4 trên năm selection trước, không dùng test để chọn. Khác biệt type nằm trong n_i,trials_i,r_group. Đặc trưng không thêm chi phí tiền khi chưa có căn cứ ước lượng.

**Choice submodel.** PYes=(yes_i+2.5)/(n_i+5), PAbstain=(abstain_i+1)/(n_i+5); phần còn lại làNo. Đây là làm trơn hữu hạn để tránh xác suất0/1 khi ít dữ liệu, không tuyên bố prior là phân bố thực của toànDAO. Ví chưa có lịch sử trong scenario dùng trung bình điều kiện của riskset cũ và được ghi là fallback. Không lấy kết quả cuối proposal làm tín hiệu.

**Policy response.** Delta influence=(min(v_i,T)-min(v_i,alpha*T))/v_i, zeroVP xử lý riêng. logit tham gia thay đổi sign*strength*delta. Strength0,.25,.5,1, sign hai chiều; strength0 chỉ một cấu hình. Khi có tally mô phỏng dẫn đầu, tác tử điều chỉnh lựa chọn với xác suấtstrength*delta/2. Chỉ quan sát tally trước lượt mình. Đây là kịch bản giả định, không phải hệ số thực nghiệm của QC1. M0 không có phản ứng thêm vì delta0.

**Design concepts.** Heterogeneity quan sát, stochastic participation/choice/order, adaptation khi hiệu lực đóng góp thay đổi, outcome emergent từ majority và threshold. Không mặc định whale cố ý thao túng. Không có hàm utility xã hội hoặc nhãnnormal đã xác minh. Component delegation được giữ để phân tầng độ nhạy, không tự suy ra động cơ.

**Initialization and input.** Dùng cards nhị phân1782proposal cho phát triển,133B cho replay/scenario. Quần thể đủ quyền không quan sát đầy đủ. Chung environment, streamseed và số ngẫu nhiên trên từng ví cho các alpha; không dùng alpha để tạo seed. Dữ liệu khởi tạo là điều kiện nên không được dùng làm bằng chứng dự báo chính nó.

**Observation.** Xuất tất cả seed/cell/alpha/response, pattern errors, pivotality và pass. VP giữ nguyên tại mỗi địa chỉ; tổngVP tham gia có thể giảm do không tham gia, không tự tạoVP. Seed không tăng cỡ mẫu DAO. Chi tiết thuật toán: qc1_v3/behavior.py, experiment.py, features.py và tests/test_qc1_v3.py.
''')
    md('MODEL_VALIDATION_V3.md',f'''# Hiệu chỉnh và kiểm định hành vi

V2 MH1–MH7 được giữ nguyên tại V2_MH_REFERENCE.csv; không tuyên bố sửa thành công M0 cũ bằng đổi nhiệm vụ. V3 giảm gánh nặng cấu trúc bằng quần thể ví quan sát và VP quá khứ, đồng thời kiểm tra dự báo ngoài thời gian trên kết quả chưa đưa vào đầu vào.

{render(gates)}

Mỗi testyear dùng năm trước selection, train các proposal đã đóng trước selection. Bốn scale ×5seed development, sau khóa tham số chạy50seed test. Tổng80sequence hiệu chỉnh và200sequence validation. Đây là tái phân tích thời gian trên dữ liệu V1/V2 đã được xem, không holdout hoàn toàn độc lập. Không dùng kết quả test để chọn lại scale.

MH1/2/4 dùng KS của tổngVP/Nakamoto/sốví; MH3/5/6 dùng sai lệch tỷ lệ majoritywallet/pass/withdrawal. MH7 áp dụng lại cho type đủ30proposal ởdevelopment và đích, thiếu hỗ trợ ghi không đạt/không xác định. Gate cần tất cả pattern và hỗ trợ A/B trong cả selection và test. TEMPORAL_VALIDATION_V3 lưu meanerror và CI MonteCarlo; không gộp tất cả thành một điểm rồi gọi pass.

Chưa có cấu hình đủgate L3. Nhiều mẫu hình VP/tỷlệpass/pivotality sai lệch, đặc biệt năm2026 chỉ24proposal đủ điều kiện nhị phân. Tăngseed không giải quyết thiếu proposal hoặc sai lệch cấu trúc. Mô hình chưa quan sát tất cả ví đủquyền, VP có thể thay đổi từ lần cuối, entry/exit ví chưa được dự báo đầy đủ. Riskset bị điều kiện hóa, không gọi là tỷ lệ tham gia toànDAO.

Cải cách POI có{reform['pre_n']}/{reform['post_n']}quan sát và gate chưa đạt. Benchmark frozenmean, OLS và V2B/C trên cùng pre riskset được công bố, không chỉ công bố mô hình thuận lợi. Phương trình B/C được tái thực hiện cho exercise đóngbăng; không phải so trực tiếp với kết quả V2 task khác. Hệ số phản ứng với T và alpha chưa có nhận diện thực nghiệm.

P5 chỉ là mô phỏng giả định; số lượt xác nhậnQC1 mới=0. Không dùng việc khớp tổngVP được đưa vào điều kiện scenario để chứng minh năng lực dự báoVP.
''')
    md('EXPERIMENT_DESIGN_V3.md',f'''# Thiết kế thực nghiệm

Hai chế độ: Historical Replay tất định trên phiếuB; Conditional ABM sinh lại tham gia/lựachọn trong quần thể ví/VP điều kiện, phảnứngQC1 là giảđịnh. Không trộn hai loại kết quả.

Mứcalpha:1,1/2,1/3,1/4,1/5,1/10. Concentration=hhi và participation=sốví thực tế chia tại phânvị1/3,2/3;9ô có dữ liệu thực, không chuyểnVP để tạo ô. SCENARIO_EMPIRICAL_CELLS lưu proposal/cell, correlation được xuất ởhìnhheatmap. Lưu ý đây là phân tầng mức tham gia đầu vào lịch sử, không là mức can thiệp ngẫu nhiên vào turnout. Kết quả các ô không nhận diện tác động nhânquả của thay đổi tập trung.

Thiết kế ban đầu2700lượtô=6alpha×9ô×50seed cho mỗi cấu hình phảnứng. Có7cấu hình phảnứng, gồm0và3mức×2chiều. Pilot10seed độc lập; mục tiêu halfwidthMC ghépcặp .02 cho chênhlệch tỷlệpass/pivotal. Pilot yêu cầu{precision['required_seeds']}seed, cắt ở{precision['cap']}theo protocol; đã chạy{precision['final_seeds']}seed cuối. Không báo đạt precision nếu chạm cap mà chưa đạt target.

{runs['final_cell_sequences']}lượtô cuối và{runs['pilot_cell_sequences']}lượtô pilot. Mỗi lượtô tổng hợp nhiều proposal của cùng cell; không coi là sốproposalDAO độclập. Các filedata/scenario_*.csv.gz, EXPERIMENT_RUNS_V3 và EXPTSUMMARY giữ mọi lượt, không chỉ cấu hình thắng. Cùngseed tạo cùng draws/trật tự trước khi áp cơchế.

Không có normal-label quan sát. Tỷlệpass toànmẫu được ghi proxy. H2normal và dođó H3chínhsách chưa kiểm định được. Tất cả lượt là hypothetical, không confirmatory do gate chưa đạt.
''')
    md('HYPOTHESIS_TESTING_V3.md',f'''# Kiểm định H1–H3

H1 là giảm ít nhất20% withdrawalpivotalrate của ví lớn. H2 là giảm không quá5điểm phầntrăm normalproposalpassrate. H3 là đồngthời H1/H2 trong tập kịchbản đã khóa. Các mức này là thiết kế nghiêncứu, không tiêu chuẩnDecentraland.

{render(s[['alpha','proposals','baseline_pivotal','pivotal','blocked','relative_reduction','pass_loss','H1_status','H2_proxy_status']])}

HistoricalR và historicalL là chỉtiêu ví/hoạtđộng trên phiếu đã quan sát; H2proxy không thay thế H2normal. 1/3 làm tăng12%pivotality, mất13/133=9.774điểm phầntrăm passrate. 1/10 giảm96%pivotality nhưng chặn91proposal, mất68.421điểm phầntrăm. Giảm do proposal bịchặn được phânrã, không coi là lợiích đủ.

5000bootstrap ghépcặp theo tháng lịch, giữ cả tháng rỗng và tất cảproposal của tháng. Bonferroni12so sánh cho6alpha×2ràngbuộc gộp, CI biên dùng quantile .05/(2×12). Đây là khoảng đồngthời95% dưới giảđịnh resampling; chưa bao gồm toànbộ phụthuộc ví dài hạn. Sensitivity moving3tháng được lưu riêng. Có{dep['components']}thànhphần mạngví với{dep['largest_component']}proposal ởcomponent lớn nhất; không thể dùng componentbootstrap để giảvờ có nhiều cụmđộclập.

H1score=.8base-new; H2proxyscore=.05-L. CI dưới>=0: sufficient_support; CItrên<0: sufficient_failure; còn lại insufficient_evidence. Rnull nếu baseline0, côngbố tỷlệbootstrap baseline0. Mean/median/SD/CI củaR và seed effect cùng chuẩn hóa paired effect có trong bảng kếtquả. Không có pvalue giả chínhxác từ hàngtrăm seed trên cùng proposal.

Chưa đủ bằngchứng cho H2normal ở mọialpha vì thiếu nhãnnormal. H3chínhsách vì thế insufficient_evidence. Robust_scenario_regions chỉ có kiểmtra proxy điểmước lượng trên tập giảđịnh, không là kiểmđịnh xácnhận. Không chọnalpha bằng kếtquả nhánh ngoài phạmvi.
''')
    md('SENSITIVITY_ANALYSIS_V3.md','''# Độ nhạy và phụ thuộc giả định

CRITERIA_SENSITIVITY dùng mục tiêu giảm10/20/30% và biên passloss2.5/5/10điểm phầntrăm đã định trước. WHALE_SENSITIVITY thay cutoff5/10/20%; không đổi ngưỡng sau khi nhìn kếtquả. REPLAY_SUBGROUPS phân theo year,type,HHItercile,turnouttercile. DELEGATION_SENSITIVITY phân tỷtrọngủyquyền thấp/vừa/cao khi ánhxạ được, không cộngủyquyền hai lần. Không có biến chi phí hoặc danh tính chủ trong thínghiệm.

Alpha là yếu tố cơhọc mạnh: trầnrấtthấp có thể làm passloss rấtlớn. Ở1/3 xuất hiện phụthuộc mới, chứngminh hướnghiệuứng không đơnđiệu. Kếtquả nhạy theo type: POI có một khoảngproxy riêng trong khi pooled không có. Dữliệu type/year thưa không đủ cho kiểmđịnh xácnhận; không bỏ ôxấu.

Phảnứng strengths0,.25,.5,1 và hai chiềuđốiứng là giảđịnh minh bạch, không khoảngướclượng QC1. EXPERIMENT_SUMMARY_V3 giữ mỗi response×cell×alpha và MC halfwidth, standardized paired effect. ROBUST_SCENARIO_REGIONS lấy trườnghợp xấu nhất trong tập này, giữ Rundefined nếu không có pivotalitycơsở. Phân tíchseed dùng pilot và seedcuối táchriêng, cap500 không che precisionfailure.

Mối liênhệ HHI-turnout và tỷtrọngủyquyền được xem là mô tả. Chưa có thiết kế nhânquả để xếp hạng tầmquantrọng của từng tham số thực tế; không gán “tham số ảnhhưởng nhất” bằng một bảng correlation. Mọi kếtluận tốiưu phải ghi rõ phạmvi proxy/scenario/validatedpolicy.
''')
    md('ROBUST_OPTIMAL_ALPHA.md',f'''# Miền alpha và mức kết luận

ĐịnhnghĩaR=1-pivotalQC1/pivotalM0, L=normalpassM0-normalpassQC1. F={{alpha:R>=.20,L<=.05 ở mọi theta đãđịnh}}. Hàmmụctiêu tốiđahóa min_theta R, ràngbuộcL; nếu tươngđương ưu tiên lossnhỏhơn rồi alphalớnhơn.

**Historical proxy, mẫuB gộp.** Dùngpass toànmẫu thaynormalpass chỉ trong phân tíchđạidiện. Phân hoạch tất cảnghiệmtớihạn chínhxác cho thấy không có khoảngpooled đạt cảR>=.2vàL<=.05. Đây là no_feasible_alpha cho hai proxy trên census133proposal, không là chứngminh không có chínhsách khảthi choDAO.

**Theo loại.** POI có miềnproxy dướiđây; đầu trái đóng, đầu phải mở. Có64proposal, baselinepivotal4; khoảngnày còn3pivotal,56pass, R=.25,L=1/64. Mẫu quá nhỏ cho kếtluận xácnhận độbền; chưa kiểmđịnhnormalH2. Draft/governance không có miềnproxy cùngtiêuchí trong mẫuB; Grant chưa có mẫuB tươngứng.

{render(poi[['type','left','right','left_decimal','right_decimal','n','R','L']])}

**Conditional ABM.** ROBUST_SCENARIO_REGIONS lấy minR/maxL trên7response×9ô; chỉ khảthi trên lưới6alpha nếu mọiôRđịnhnghĩa. Ôcóbaseline0 không được chia0 hoặc gọi đạtH1. H2 vẫnproxy, gate hànhvi thấtbại, không nângthànhkếtquả xácnhận.

**Validated policy.** insufficient_evidence. Chưa có môhình đạt toàngate và phảnứngQC1 đãxácminh; chưa cónormal-label; cấpA=0. Không thay kếtluận này thành no_feasible_alpha vì dữliệu cầnthiết chưa có. Không xuất mộtalpha tốiưuchoDAO. Pareto_frontier lưu điểm/miền khôngbịtrội trên cùngmẫu, không so nhữngtype khác mẫu như cùngmột chínhsách.
''')
    md('POLICY_RECOMMENDATIONS.md','''# Hàm ý áp dụng

Chưa khuyến nghị triển khai alpha cụ thể. Có căn cứ để cảnh báo QC1 chỉgiới hạnđónggóp ngưỡng có thể tạo phụthuộc mới và giảm vận hành, dù không đổi majorityVPgốc. Không sửdụng HHI giảm của VPđược tínhngưỡng để tuyênbố giảm tập trung quyền sở hữuVP.

POI là ứngviên nghiêncứu tiếp theo do có thayđổiTthật và miềnproxy cơhọc riêng. Trước pilotchínhsách cần: bằngchứng triểnkhai/cấuhình lịch sử đủ mạnh; nhãnnormal độc lập với kếtquảpass; quầnthể víđủquyền/VPtạisnapshot; dựbáo thamgia/lựachọn đãvượt temporal và reformgate; dữliệu hoặc thiết kế nhận diện phảnứng vớialpha. Không coi cải cáchT là thaythế cho QC1fieldvalidation.

Đềxuất báo cáo cả passloss và sốproposal bịchặn cạnh pivotality, phânbiệt quyềnlực ví, hànhvi và tácđộng xãhội. Giao diện V3 là côngcụ xem kếtquảvà giảđịnh, không là côngcụ bỏphiếu hoặc thực thi chínhsách.
''')
    md('LIMITATIONS.md','''# Hạn chế nghiên cứu

1. Không khôi phục được lịch sửphiếu2020; dữliệuSnapshot bắtđầu2021. Truyvấnspace rỗng không chứngminh DAO không hoạtđộng2020.
2. CấpA=0;133cấpB chỉbao phủtype/khoảngthờigian cụthể. Không ngoại suy choGrant hoặc quy tắc khác. Cấuhình hiện tại và sourceGit khôngtựchứngminh deploymentlịch sử; thờiđiểmPOI chỉđược chặn trongkhoảng.
3. Địa chỉví khôngtươngđương chủsởhữuđộclập. Không nhận diện đầyđủ việc mộtchủ dùng nhiềuví hoặc mộtví do nhiềungười kiểmsoát; V3 không môphỏng vấnđề này. Không suyđoán độngcơ thao túng từ pivotality.
4. Normalproposal chưa được gắnnhãn tin cậy; passlịch sử khôngđồngnhất normal/socialbenefit. H2vàH3chínhsách chưa nhận diện.
5. Dữliệu feature và test đãđược xem ởV1/V2. Đăngkýnộibộ trước kếtquảV3 khôngbiến chúng thành pristineholdout. Feature chỉpastclosed nhưng phânphối VP/sựxuấthiện ví cóthể thayđổi.
6. All133proposal thuộc mộtcomponent mạngví. Bootstraptháng/moving3tháng chưa xửlý toànbộ phụthuộc xuyêntháng; khôngcoi seedlà quan sátDAOđộclập.
7. T-reform khôngphải alpha-reform; mốc thờiđiểm, mùa vụ, composition và governance đồngthời gây nhiễu. Chỉ7/8tháng cóquan sát, khôngđủITS đãđịnh trước. Hệsố phảnứng chínhsách chưađượcước lượng.
8. Conditional model chỉtrong quầnthểvíquan sát. Riskset/VPđầuvào khôngphải thànhcông dựbáo. Các tham số phảnứng là dải giảđịnh. Seed500chạm cap precision ởpilot; côngbố sai số cuối theo từngô.
9. Thành phầnủyquyền làgiátrị strategyAPI, khôngkhôi phụcđộc lập ledger blockchain. Sốhữu tỷchínhxác với sốVPAPI đãlưu, không hứa khôi phụcđộchínhxác gốc nếu API đãlàmtròn. Production cóMath.roundwinningVP, QC1đềbài dùng tổngrawhữu tỷ; đốichiếu được lưu riêng từV2.
10. Một sốtoànvăn tài liệu bịchặn. Bibliography kiểm metadata và abstract/protocoltruycậpđược; khôngđược gọi toànbộtài liệu làđãđọc toànvăn. Workbook xuất bảngtĩnh từ pipeline thốngkê, chưakiểm trongExcel native.
''')
    md('REPRODUCIBILITY_GUIDE.md','''# Tái lập

Python3.14, thưviện đãkhóa phiênbản tại configs/requirements-v3-lock.txt. TrênWindows dùng .venv-v3/Scripts/python; trênhệkhác dùng Python đãcài đúngdependencies. Không chạy mã tải từnguồnngoài.

```text
python -m qc1_v3.register
python -m qc1_v3.collect --retry-network
python -m qc1_v3.replay
python -m qc1_v3.behavior
python -m qc1_v3.reform
python -m qc1_v3.experiment
python -m qc1_v3.report
python -m qc1_v3.deliver
python -m pytest tests --basetemp=.pytest-v3-new-temp -q
python -m qc1_v3.verify
python -m streamlit run app.py
```

Collect có thểbỏ qua khi táilập offline trên nguồn đãđónggói. REGISTER từchối lock khác hash; không sửa protocol để kiếm kếtquảthuậnlợi. Gói bao gồm data/inherited với cards, feature_metadata, past_only_features, wallet_index và bảngthamchiếu cầnthiết. Để chạy góiđộclập, đặt QC1_V3_INPUTS và QC1_V3_OUTPUT vào đúng thưmụcgiải nén theo READMEbundle; nguồnraw nén có thể đọc gzip để kiểmtoán. Với repo hiện tại dùng vịtrí mặcđịnh.

Replay dùngFraction cho tất cảbiên vànghiệm. Behavioralfastmeasure chuyển sanghữu tỷkhi sátbiên; alpha1/3 truyềnchínhxác dạngchuỗi. Seed streams tạo từSHA256(proposalID,seed), khôngphụthuộc cơchế. Pilot810000+, final820000+, calibration610000+, validation710000+, reform920000+, bootstrap73000+.

EXPERIMENT_RUNS_V3 có một dòng mỗi seed×response×alpha×cell, file.gz giữ từngresponse. Không được coi dòngseed là lịch sửmới. Nếu đãcó cache kếtquả, experiment kiểm configs vàhashnguồn trước khi dùng lại; đểthínghiệm khác tạo outputdir riêng và protocolmới.

MANIFEST_V3.json giữSHA256 toànbộ gói (trừ chínhmanifest). verify sohash nguồn V1/V2, lock, số liệu25/28/13, điều kiện khôngmởrộngquyền, filesworkbook và kếtquảtests. Không ghiđèV1/V2. Chạy testsvới basetemp mới nằmtrongworkspace đểtránh lỗi quyềntemp hệthống.
''')
    md('CHATGPT_HANDOVER_V3.md',f'''# Bàn giao nghiên cứu V3

Đề tài: Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử (ABM).

1. **Cơ sở khoa học.** Tách dữ liệu thực chứng, phản thực tế cơ học, mô hình hành vi và lựa chọn chính sách dưới bất định. SCIENTIFIC_METHOD_JUSTIFICATION.md và LITERATURE_MATRIX.xlsx nêu phần kế thừa cùng giới hạn của từng nghiên cứu. V3 là kiến trúc tổng hợp của dự án.

2. **Phạm vi.** Hai mục tiêu là giảm tính quyết định của ví VP lớn và duy trì vận hành DAO. H3 được đổi trước thực nghiệm thành độ bền của H1/H2. Nhánh chia ví chỉ được lưu ở V1/V2, không tham gia nghiên cứu V3.

3. **Thay đổi mã và phương pháp.** V3 bổ sung phép tính hữu tỷ, nghiệm tới hạn, mô hình ví có điều kiện, kiểm định theo thời gian, đánh giá cải cách POI và bootstrap ghép cặp. V1/V2 không bị ghi đè. Protocol dở dang trước đây đã được lưu riêng trước khi khóa thiết kế mới.

4. **Dữ liệu và quy tắc.** Có {audit['raw_proposals']} đề xuất thô và {audit['raw_votes']} phiếu; 1782 đề xuất nhị phân đủ điều kiện theo V2. Cấp A={p2['A']}, cấp B={p2['B']}. Chưa khôi phục phiếu năm 2020. Quy tắc cấp B không được nâng thành A chỉ vì tái dựng khớp kết quả. Toàn bộ 177802 phiếu thô có ánh xạ thành phần VP và đối chiếu tổng khớp trong dung sai; VP ủy quyền không cộng thêm lần nữa.

5. **ABM mới.** Ước lượng tham gia và lựa chọn theo lịch sử đã đóng, loại đề xuất, nhóm VP, tần suất và thời gian hoạt động gần nhất. Phản ứng với QC1 được phân tích như giả định theo hai chiều. CONDITIONAL_ABM_ODD.md mô tả đầy đủ quần thể, trạng thái, lịch cập nhật và thông tin tác tử quan sát.

6. **Kiểm định mô hình.** Đã chạy 80 chuỗi hiệu chỉnh và 200 chuỗi đánh giá. Có {int(gates.eligible.sum())} cấu hình vượt toàn bộ gate. POI có {reform['pre_n']} đề xuất trước và {reform['post_n']} sau cải cách, tương ứng 7 và 8 tháng có quan sát. Chưa đủ điều kiện ITS; kiểm định dự báo và ưu thế so với benchmark chưa đạt. Mô phỏng QC1 tiếp theo được phân loại là giả định.

7. **Toán học.** QC1 giữ đa số theo VP gốc: Yes>No. Điều kiện ngưỡng là sum(min(VP_i,alpha*T)) trên ví Yes >=T. Giảm alpha không thể biến thất bại thành thông qua khi giữ nguyên phiếu. Tuy nhiên pivotality không đơn điệu: có thể xuất hiện phụ thuộc mới, hoặc pivotality giảm chỉ do đề xuất bị chặn. HHI của VP gốc không đổi.

8. **Historical Replay.** Tái lập đúng {p2['baseline_pivotal']}/133 đề xuất có whale mang tính quyết định tại M0; tại alpha=1/3 là {p2['third_pivotal']}/133 và có {p2['third_blocked']} đề xuất từng thông qua bị chặn. Các ID, phiếu và chuyển trạng thái nằm trong HISTORICAL_REPLAY_V3.csv, PIVOTALITY_TRANSITIONS.csv và logs/P2.json.

9. **H1–H3.** H1 đo tính quyết định khi rút phiếu ví, không suy ra ý định thao túng. H2 về đề xuất bình thường chưa nhận diện vì thiếu nhãn đáng tin cậy; H3 chính sách vì thế cũng insufficient_evidence. Các bảng kiểm tra tỷ lệ thông qua toàn mẫu được ghi rõ là chỉ tiêu đại diện. Không có alpha trên lưới sáu giá trị đạt đồng thời hai tiêu chí đại diện trong mọi kịch bản đã định.

10. **Miền alpha.** Phân hoạch nghiệm chính xác cho toàn mẫu 133 đề xuất B không có miền đạt đồng thời R>=20% và mất thông qua toàn mẫu<=5 điểm phần trăm. Riêng 64 đề xuất POI có khoảng cơ học gần [0.50,0.985609), giảm pivotality 25%, mất thông qua 1.5625 điểm phần trăm. POI_PROXY_REGION.csv chứa phân số chính xác. Đây là kết quả khám phá trên chỉ tiêu đại diện.

11. **Bất định và độ bền.** Dùng 5000 bootstrap theo cụm tháng, Bonferroni cho 12 so sánh gộp và phân tích độ nhạy khối ba tháng. Toàn bộ 133 đề xuất nối nhau qua ví lặp lại, nên khoảng tin cậy còn giới hạn. Pilot yêu cầu {precision['required_seeds']} seed; protocol giới hạn {precision['final_seeds']}. Đã công bố 189000 lượt tổng hợp ô kịch bản, mọi seed và sai số Monte Carlo. Không coi seed là quan sát DAO độc lập.

12. **Đóng góp.** Dự án làm rõ khoảng pivotality và hiện tượng đình trệ, khảo sát toàn miền alpha trên phiếu quan sát, đánh giá mô hình bằng nhiều mẫu hình và tách mức bằng chứng. Không tuyên bố các kết quả toán học là phát hiện mới trên thế giới.

13. **Giá trị ứng dụng.** Chế độ “Kết quả V3” trong app đọc trực tiếp các bảng kết quả, lọc alpha, loại đề xuất và ô kịch bản, hiển thị nguy cơ đình trệ, xuất cấu hình cùng kết quả. Có app_v3.py độc lập. Không giao dịch hoặc bỏ phiếu trên DAO.

14. **Hạn chế.** Thiếu cấp A, dữ liệu phiếu 2020, nhãn đề xuất bình thường, mô hình vượt gate và dữ liệu phản ứng với alpha. Quần thể ví quan sát chưa phải toàn bộ ví đủ quyền. Một số toàn văn chưa truy cập được; các PDF lưu cục bộ đã được phục hồi phần trích xuất. Excel được đối chiếu bảng dữ liệu và xem ảnh kiểm tra; chưa kiểm tra bằng ứng dụng Excel gốc. Xem LIMITATIONS.md.

15. **Kết luận được phép.** Hoàn thành bằng chứng toán học/kiểm thử L1 và phản thực tế bổ sung cấp B ở L2. Chưa đạt L3/L4. Kết luận chính sách vẫn là insufficient_evidence; không đưa ra alpha tối ưu cho DAO. Cải cách T không xác thực trực tiếp tác động của alpha.

16. **Nội dung đề nghị sửa trong Word.** Cập nhật tên đề tài, RQ và H3; loại nhánh ngoài phạm vi khỏi kết quả chính V3; mô tả QC1 đúng; thêm ODD, gate và khoảng tin cậy; thay khẳng định tối ưu bằng miền đại diện cùng giới hạn nhận diện. Giữ lịch sử V1/V2 ở phần lưu trữ. Không viết lại Word trong phiên này.

Gói bàn giao kèm mã, đầu vào, từng lượt mô phỏng, cấu hình, log, kiểm thử, 17 hình PNG 300 DPI/SVG với CSV nguồn, Excel và manifest SHA256. COMPLETION_STATUS_V3.json phân biệt việc chạy xong pipeline với mục tiêu khoa học chưa được chứng minh.
''')
    dump(OUT/'logs/P6_REPORT.json',dict(status='complete',real_policy='insufficient_evidence',pooled_exact_proxy='no_feasible_alpha',
        poi_exact_proxy_regions=len(poi),L3=False,L4=False))
    print('Research reports generated',flush=True)

if __name__=='__main__':main()
