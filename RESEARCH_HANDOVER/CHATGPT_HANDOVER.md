# CHATGPT HANDOVER

Tài liệu này bàn giao bằng chứng để viết báo cáo, không phải giấy chứng nhận mọi tiêu chuẩn đã hoàn thành. Không chuyển số mô phỏng thành sự kiện thao túng thực tế.

## 1. Tên và mục tiêu

Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử (ABM)

Kiểm định có mức α đồng thời giảm quyền lực whale, giữ khả năng vận hành và giữ hiệu quả trước chia ví.

## 2. Thay đổi so với nghiên cứu cũ


Phạm vi kiểm tra trực tiếp: baseline/engine.py và catalog, hồ sơ BASELINE_SUMMARY; CappingWeightPolicy và các giao diện TW/QV; bộ sinh MAIN, chỉ tiêu attack/MAIN, thông tin sensitivity audit v2; utility/budget Chương 3; service/UI và công cụ vận hành; mạng và sổ VP QC2. `tables/Repository_Inventory.csv` kiểm kê checksum toàn cây nghiên cứu và AST mã Python; kiểm kê không đồng nghĩa đọc thủ công từng dòng của mọi ZIP.

Kế thừa: công thức utility kỳ vọng và so sánh hành động khả thi; phân biệt chủ nguồn/ví; kiểm VP bằng cộng tổng phiếu cuối rồi đối chiếu điểm; khóa thời điểm snapshot; tách thông tin bộ đánh giá; bộ kiểm thử độc lập; số hữu tỷ; seed stream và cluster pairing. Mô hình QC1 mới là mô hình rút gọn tách biệt, không tuyên bố là chạy lại nguyên trạng MAIN cũ.

Phát hiện: (1) CAP cũ cắt trọng số toàn bộ phiếu, không thực thi QC1; bổ sung hàm thuần riêng. (2) So sánh TW/QV/CAP cũ không có ngưỡng không đáp ứng bài toán QC1; giữ nguyên và ghi khác estimand. (3) 1.006 mẫu khớp trong level C không được dùng thay tập trước-kết-quả để chứng minh accuracy; nghiên cứu mới không lọc theo kết quả khớp. (4) Catalog cũ dừng 04/2023; bổ sung lịch sử mã mới nhưng không coi ngày commit là ngày triển khai. (5) Lịch sử ngân sách grant, manual override, helper/default choices và triển khai thiếu nên formal E1 bằng 0. (6) Dữ liệu retained không phục hồi tất cả lần thay phiếu; không cộng chồng bộ cũ/mới.

Lỗi phát triển mới đã tìm và sửa trước MAIN: ngân sách nguyên gây lỗi numpy khi trừ phí thập phân; nay ép float và kiểm thử ngân sách 0. Bổ sung null cho p-value khi baseline dominance bằng 0, checkpoint gắn hash core, và kiểm tra phiên bản cấu hình. Lần kiểm thử phát triển đầu có 1 lỗi/20; đây không phải lượt mô phỏng MAIN thất bại. Log kiểm thử cuối trong tests/.

Không thấy BTL Blockchain(1).docx. Bản đã đọc là artifacts/submission/Bao_cao_BTL_Decentraland_DAO.docx, bản rút gọn về TW/QV/CAP, không có chương QC1 đầy đủ để xác nhận câu chữ cũ. Bản trích text được lưu. Không sửa báo cáo cũ.


## 3–5. Nguồn, phạm vi và tiền xử lý


Thu được **2,856 đề xuất, 177,802 phiếu còn lưu và 8,695 địa chỉ ví**. Có 2,852 tally cuối đầy đủ, 1,782 đề xuất nhị phân có ngưỡng để đối chứng khám phá, **0 đề xuất đủ bằng chứng triển khai quy tắc lịch sử cho E1 chính thức**. Nguồn: `data/collection_manifest.json`, `tables/Data_Funnel.csv`.

Khoảng yêu cầu bắt đầu 2020-01-01 UTC; cutoff cố định **2026-12-01T03:11:01.068105+00:00**, trước lúc hoàn tất thu thập. Nguồn POST https://hub.snapshot.org/graphql, space snapshot.dcl.eth; GET https://governance.decentraland.org/api/proposals. Bộ sưu tập là một lần chụp API sống, không phải ảnh nguyên tử của toàn DAO. Chỉ có phiếu còn được API lưu khi truy xuất và created không vượt cutoff.

Đề xuất phân trang 1.000; phiếu 1.000/trang, nhóm 32 proposal, alias 5 truy vấn/request; Governance 100/trang đến trang cuối ngắn. 5 lần thử/request, timeout 60s, backoff, cache theo URL/payload; raw được lưu trước xử lý, source_log chứa HTTP status, thời gian, query và SHA-256. `vote_pagination.csv` kiểm tra từng trang; tổng source vote count đều khớp khi thu thập. Chuẩn hóa địa chỉ lowercase; latest theo (created,id), một phiếu/proposal/ví; giữ nguyên raw. Không giả lập lịch sử bị thiếu.

2020 không có bản ghi trong space này; báo cáo chính thức ngày 16/06/2021 nói về ba tuần sau khi tích hợp Snapshot. Điều này hỗ trợ phân biệt hệ thống trước đó, không chứng minh năm 2020 không có quản trị. Chưa phục hồi dữ liệu Aragon 2020. Các năm 2024–2026 được lấy thật và không bị áp nhãn xác minh bằng catalog 2023.

Phễu và thống kê năm: `tables/Data_Funnel.csv`, `tables/Annual_Statistics.csv`. Snapshot block là số block nguồn, không tự đổi thành thời gian khi chưa có block header. VP strategy có trong raw; delegated_share chỉ dùng strategy delegation tường minh. Không suy diễn mạng chủ sở hữu, lịch tái ủy quyền hoặc thực thi từ một nhãn passed. Nguồn hiện tại có trạng thái enacted/enacting_tx trong governance raw; chưa chứng nhận receipt blockchain.

Mọi bản ghi bị loại formal vẫn giữ trong raw và bảng Concentration_Metrics cùng exclusion_reason. `data/checksums_collected.json` đối chiếu toàn bộ bộ mới; không nối cộng phiếu với data_enrichment cũ.


## 6. Công thức và bất biến


Gọi Y=ΣYes VP_i, N=ΣNo VP_i, T≥0. M0 chấp nhận khi Y>N và Y≥T. QC1(α) chấp nhận khi Y>N và Eα=ΣYes min(VP_i,αT)≥T, với 0<α≤1. Abstain không cộng vào Y,N hoặc Eα. Đa số dùng VP nguyên gốc. Hàm exact dùng Fraction từ chuỗi thập phân; α=1/3 là phân số, không phải 0.33. Khi T=0 điều kiện ngưỡng luôn đúng, đa số vẫn nghiêm ngặt. Khi T>0 số ví Yes tối thiểu ceil(1/α), chỉ là điều kiện cần.

Chứng minh α=1: nếu Y≥T thì hoặc một VP_i≥T, hoặc mọi VP_i<T và tổng min=Y≥T; chiều ngược do min≤VP_i. Vì vậy QC1(1)=M0. Với α giảm, từng min không tăng, nên đề xuất thất bại không thể trở thành qua khi giữ phiếu. Kết quả này không tự mở rộng sang hành vi thích nghi làm thay phiếu.

Chủ có W VP chia đều k ví đóng góp min(W,kαT), thay vì min(W,αT). Khi k≥ceil(W/(αT)), trần ví không còn cắt tổng nguồn của chủ. Tổng VP và quyền đa số vẫn W. HHI ví giảm từ (W/S)^2 thành (W/S)^2/k dù HHI chủ không đổi khi các phiếu giữ nguyên. Nakamoto ví cũng có thể tăng cơ học. Đây là lỗ hổng cấu trúc của giới hạn theo ví khi không có liên kết chủ đáng tin.

H3 cấu trúc: trên cùng phiếu, cùng cơ hội thêm Yes và counterfactual bỏ attacker thất bại ở cả hai cơ chế, QC1 qua kéo theo M0 qua. Vì vậy chênh lệch thành công không vượt M0 có thể đúng do tập thông qua co lại, kể cả đình trệ. Nếu counterfactual QC1 bị chặn còn M0 tự thông qua, hoặc hành vi đổi giữa cơ chế, không được suy ra định lý này cho chỉ tiêu causal success một cách vô điều kiện. Structural stress báo riêng, ABM thích nghi kiểm thật.

Chỉ tiêu phân bố: HHI=Σs_i²; Gini=2Σi x_(i)/(nΣx)−(n+1)/n; Nakamoto=min{k:Σ_topk VP>0.5ΣVP}; TopK=Σ_topK VP/ΣVP. Không đồng nhất phân bố tập trung với thao túng quan sát. Quyền lực theo chủ chỉ được tính trong thế giới tổng hợp có nhãn chủ khai báo.

Utility kế thừa dạng U=E[v(z)]−C−E[D]; ở mô hình rút gọn, B_i∈[.3,1.3], U_i=B_i×q−.05 cho normal, B_i×(1−q)−.05 cho harmful. Chi phí và ngân sách cùng đơn vị utility giả định. Không dùng số tiền grant làm lợi ích riêng hoặc VP làm USD. Quyết định chỉ dựa q, VP và ngân sách tại t, α công khai và outcome trước t; không đọc tally kỳ hiện tại.


## 7. Giả định và tham số ABM


## Overview

Mục đích: kiểm tra lợi ích/đình trệ/chia ví của QC1 trong mô hình giả định sau khi M0 chưa đạt kiểm định. Thực thể là 86 chủ, mỗi chủ có nguồn VP cố định và ngân sách; chủ lớn nhất có 1/2/4/8/16 ví, các chủ còn lại một ví. Đề xuất có ngưỡng chuẩn hóa 0.39594279 trên tổng nguồn bằng 1, snapshot trước lúc bỏ phiếu. MAIN có 24 kỳ; trạng thái ngân sách và outcome kỳ trước truyền sang kỳ sau, không gọi các seed độc lập là tương tác nhiều vòng.

Lịch: thiết lập nguồn/chủ và aliases trước snapshot đầu; trả phí alias một lần; sinh quality normal=.8 hoặc harmful=.2 luân phiên; chủ quan sát quality/cơ chế/nguồn/budget/outcome kỳ trước; quyết định utility và xác suất tham gia; chốt phiếu đồng thời; bộ đánh giá tính outcome/counterfactual; trừ phí từ owner budget; công bố outcome cho kỳ sau. Không di chuyển VP sau snapshot. Không tái phân bổ VP ủy quyền lịch sử; nguồn synthetic này chỉ là VP có thể phân bổ trước snapshot theo giả định.

## Design Concepts

Tập trung VP là can thiệp: whale nắm .15/.4/.7, phần còn lại Dirichlet(2). Đây không phải phân bố chủ sở hữu đã hiệu chỉnh. Whale chỉ có động cơ thông qua harmful; normal không gán mọi whale là attacker. Tương tác gián tiếp qua kiểm phiếu và phản hồi outcome; không có mạng xã hội, thương lượng, hối lộ, mua token hay giao dịch blockchain.

Thích nghi xác suất p_i=clip(.7 + reaction×(1−effective_fraction_i)+learning×(.5−previous_pass),.01,.99); reaction=.15, learning=.1. effective_fraction_i=min(VP_i,αT)/VP_i; whale dùng min(W,kαT)/W. Xác suất tăng khi đóng góp bị cắt là giả định huy động; biến reaction=0/.3 khảo sát độ nhạy. learning chỉ dùng kết quả đã công bố, không dùng tương lai.

Ngẫu nhiên dùng các stream hash độc lập resources, preferences, participation, utility; stream không chứa α hoặc k nên ghép cặp cùng seed. Khi hành vi thay đổi, path có thể tách sau outcome khác; đây là phản hồi mô hình, không mất ghép cặp nguồn ngẫu nhiên. Phân tích dùng seed làm đơn vị độc lập; 24 kỳ trong seed không là 24 seed.

## Details

Ngân sách 100 utility/chủ; phí tham gia .05/kỳ; phí alias .1 mỗi ví thêm; alias chia cùng nguồn/utility/chọn phiếu, không có draw tham gia độc lập, không tạo ngân sách mới. Các khoản phí không hoàn lại; k=16 mất 1.5 utility trước kỳ đầu. Ngân sách hiện khá rộng, chưa làm ràng buộc binding trong MAIN; không được diễn giải chi phí Sybil thực tế. Chính sách chất lượng và chi phí là giả định công bố, không ước lượng từ nhãn lịch sử.

Đầu vào hiệu chỉnh chỉ là hai thước đo quy mô từ tập trước 2024, không đủ nhận diện hàm hành vi hay tổng eligible population. Mẫu holdout được giữ nguyên sau khi kiểm định thất bại. Cấu hình đầy đủ trong configs/FITTED_PARAMETERS.json; mã core.py và test chỉ ra các bất biến. Mô hình rút gọn chưa mô phỏng tách biệt LAND/MANA/NAME và điều kiện chuyển từng tài sản; đây là giới hạn ngoại suy Sybil.


## 8. Hiệu chỉnh và kiểm định M0


Tách theo thời điểm tạo 2024-01-01 UTC: train 1428 proposal, holdout 354 proposal thuộc tập nhị phân khám phá; chưa phải mẫu quy tắc production đã xác minh. Không điều chỉnh tham số sau khi thấy holdout. Fit số chủ = median số ví train/.7 với .7 là giả định turnout; fit ngưỡng = .7×median(T/VP tham gia), clip [.02,.8]. Nhận diện tổng chủ không thể suy duy nhất từ ví tham gia.

MH1/MH2/MH4 yêu cầu KS≤.2; MH3/MH5/MH6 sai khác tỷ lệ≤.05; MH7 cần đủ nhóm loại/giai đoạn và quy tắc xác minh. Chạy 50 seed kiểm định riêng (800000–800049) ×24 kỳ, không tính vào MAIN. MH1 dùng tổng VP chuẩn hóa bởi median train vì mô hình dùng tổng nguồn=1; không giả vờ dự báo giá trị tuyệt đối VP chain. MH6 dùng pivotal owner so proxy wallet lịch sử và ghi khác đơn vị.

| pattern   |   statistic | criterion                                               | passed   | note                                                                                 |   observed |   simulated |
|:----------|------------:|:--------------------------------------------------------|:---------|:-------------------------------------------------------------------------------------|-----------:|------------:|
| MH1       |   0.622952  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH2       |   0.314167  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH4       |   0.562302  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH3       |   0.0592514 | 0.05                                                    | False    | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.194915 |    0.254167 |
| MH5       |   0.0269633 | 0.05                                                    | True     | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.59887  |    0.625833 |
| MH6       |   0.516553  | 0.05                                                    | False    | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.167614 |    0.684167 |
| MH7       | nan         | type and governance period support >=30, verified rules | False    | No type-specific behavioral fit; historical deployment unverified                    | nan        |  nan        |
| Overall   | nan         | nan                                                     | False    | M0 not empirically validated; all ABM inference conditional on assumptions           | nan        |  nan        |

M0 không đạt kiểm định ngoài mẫu; kết luận mô phỏng chỉ có điều kiện trong mô hình giả định. MH7 chưa triển khai hiệu chỉnh hành vi riêng từng loại/giai đoạn; formal rule evidence chưa đủ. Pass-rate đơn lẻ gần dữ liệu không cứu mô hình khi các mẫu hình khác thất bại. Hình 05 minh họa chẩn đoán, không gộp các thước đo khác đơn vị thành điểm tổng.


## 9. Thiết kế thí nghiệm


H1/H2/H3 và practical margins trong configs/PREREGISTRATION.json, ghi timestamp nội bộ trước pilot/MAIN, không phải đăng ký công khai chống sửa đổi. H1 null reduction≤.20, alternative>.20; H2 null Δpass≤−.05, alternative>−.05; H3 null Δsuccess≥.05, alternative<.05. Các biên do yêu cầu nghiên cứu đề xuất, chưa có hàm phúc lợi hoặc tiêu chuẩn DAO để chứng minh tối ưu kinh tế.

E1 formal yêu cầu tally final, rule và threshold historical verified, triển khai đúng thời kỳ. Không đủ bằng chứng nên formal sample bằng 0. E1 khám phá giữ phiếu và VP trên 1782 proposal nhị phân có threshold quan sát; α chạy sáu mức. Không dùng kết quả này để kết luận H1/H2 thực chứng; không biết proposal bình thường/manipulative lịch sử.

E2 chính: 6 α ×3 mức tập trung ×5 số ví ×50 seed = 4,500 lượt. Một lượt có 24 kỳ, normal/harmful luân phiên. So M0 α=1 trong cùng concentration/k/seed; không ghép k khác khi kiểm định α. Pilot 20 seed khác MAIN, 1,800 lượt, dự báo halfwidth ở 50 seed=0.043301≤.05 nên không tăng seed. Pilot chỉ đánh giá precision thường, CI family có thể rộng; không suy precision family cũng đã đạt .05.

E3 dùng cả adaptive MAIN theo k và structural stress phiếu cố định. Đo cả HHI/Nakamoto ví và chủ, defense loss tuyệt đối và tỷ lệ khi mẫu số defense>0. α=1/3 khác .33. Tăng seed không do thấy p-value; mọi thay đổi protocol phải thành nghiên cứu xác nhận riêng. Tám nhánh độ nhạy giữ đủ 90 ô và 50 seed; seed sensitivity prefix chỉ mô tả, không kiểm định độc lập mới.


## 10. Kiểm thử

611 test đạt, 0 test thất bại trong lần chạy cuối; xem tests/RESULTS.json và từng log. Một test freeze UI lịch sử được deselect theo hợp đồng đợt bảo trì trước; không gọi đây là kiểm toàn bộ test không ngoại lệ. Kiểm bảo toàn/chia ví/α=1/3/zero/tie/latest/no-future/reproducibility có trong code/tests/test_qc1_research.py.

## 11. Kết quả chính


Pilot 1,800 lượt; MAIN 4,500 lượt (50 seed × 90 ô), 24 kỳ/lượt; tám nhánh độ nhạy 36,000 lượt. Tổng 42,300 lượt thành công, 0 lượt lỗi mô phỏng; không tính phát lại lịch sử, 1.200 kỳ kiểm định M0, hay structural stress vào số này. Log: `logs/*_execution.json`.

Historical exploratory có 10,692 dòng proposal×α. Số thay đổi so M0 theo α: 

| alpha   |   proposals |   changed |   pass_rate |
|:--------|------------:|----------:|------------:|
| 1       |        1782 |         0 |    0.479237 |
| 1/10    |        1782 |       556 |    0.167228 |
| 1/2     |        1782 |        95 |    0.425926 |
| 1/3     |        1782 |       161 |    0.388889 |
| 1/4     |        1782 |       226 |    0.352413 |
| 1/5     |        1782 |       282 |    0.320988 |

Các giá trị trên chỉ là phản thực giữ nguyên phiếu theo công thức M0/QC1, không phải xác nhận quy tắc triển khai. Kết quả tái dựng mã ứng viên so Governance: 2051/2695 nhãn khớp (76.10% nếu có mẫu); dùng tập trước-kết-quả, không loại các mismatch khỏi mẫu để tăng accuracy. Các nguyên nhân manual override/budget/deployment chưa phân giải hoàn toàn; không gán tất cả mismatch là lỗi tally.

Mọi tỷ lệ MAIN và khoảng tin cậy trong `tables/ABM_Results.csv`; kết quả từng seed ở `data/main_runs.csv`; từng kỳ trong data/main/*.csv.gz. Tập dữ liệu year/type/concentration có bảng riêng. Không có nhãn lịch sử “normal” để tính H2 thực chứng; normal/harmful chỉ là nhãn exogenous synthetic.


## 12. H1 H2 H3


Trong 90 ô α × tập trung × số ví, **12 ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **0 cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.

| hypothesis   |   fails |   inconclusive |   meets |
|:-------------|--------:|---------------:|--------:|
| H1           |      59 |              9 |      22 |
| H2           |      10 |              0 |      80 |
| H3           |       0 |              3 |      87 |

Mỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`.

Bootstrap ghép cặp 20.000 lần trên seed; mỗi lần lấy toàn bộ trung bình lượt, giữ phụ thuộc 24 kỳ và cùng seed giữa cơ chế. H1 dùng 1−mean(rateQC1)/mean(rateM0), không lấy trung bình tỷ số seed; nếu baseline bằng 0 hoặc bootstrap denominator không đủ thì null/inconclusive. H2/H3 dùng mean chênh lệch seed. CI 95% thường để mô tả; kết luận dùng đuôi .05/(2×270) bảo thủ cho 6 α×15 tầng×3 giả thuyết. Percentile bootstrap ở đuôi xa với 50 seed có độ chính xác hữu hạn; p_bootstrap là bổ trợ, không là bằng chứng duy nhất.

Meets nếu toàn CI ở phía đáp ứng biên; fails nếu toàn CI ở phía không đáp ứng; còn lại inconclusive. Chưa đủ bằng chứng không phải bác bỏ cơ chế. Cỡ hiệu ứng dz dùng SD chênh lệch seed; SD=0 ghi null. Không coi mỗi kỳ trong seed là mẫu độc lập. Mỗi kết quả có n, estimate, margins, CI, p điều chỉnh và evidence_scope. Độ nhạy margins và phân nhóm là khám phá, không đổi H1–H3 chính.

H3 có ràng buộc cấu trúc khi giữ nguyên phiếu và cùng baseline counterfactual; mô hình thích nghi có thể phá thứ tự này. Vì vậy cần đọc defense loss, normal_pass, paralysis và owner concentration cùng H3. Không gọi trần theo ví là chống Sybil chỉ vì H3 meets.


## 13. Miền α


Trong 90 ô α × tập trung × số ví, **12 ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **0 cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.

| hypothesis   |   fails |   inconclusive |   meets |
|:-------------|--------:|---------------:|--------:|
| H1           |      59 |              9 |      22 |
| H2           |      10 |              0 |      80 |
| H3           |       0 |              3 |      87 |

Mỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`.

Miền khả thi được định nghĩa bằng giao trạng thái meets của H1,H2,H3 trong từng concentration/k, không dùng p-value nhỏ nhất hoặc weighted score để lựa chọn. Nếu một ô fails thì không đáp ứng bằng chứng trong mô hình; nếu inconclusive thì chưa xác định. Không có hàm phúc lợi nhận diện duy nhất “tối ưu”.

Pareto_Frontier đánh dấu α không bị α khác vượt trội ở cả dominance thấp hơn, normal pass cao hơn, manipulation thấp hơn trong cùng tầng. Pareto không tương đương đáp ứng practical margins và không phải chống Sybil. Hình 13 và 14 hỗ trợ đọc trade-off; phải đọc đủ 15 tầng trong bảng. Chưa chạy lưới dày/xác nhận độc lập quanh vùng hẹp nên không công bố khoảng α liên tục hoặc ngưỡng tối ưu toàn cục.

Do M0 chưa xác thực và quy tắc lịch sử chưa đủ, kết luận cho Decentraland thực tế thuộc **trường hợp 6: chưa đủ bằng chứng**. Kết luận riêng trong mô hình giả định đọc từ bảng theo từng tầng; không thay câu kết luận thực chứng bằng số ô synthetic meets.


## 14. Sai lệch cấu trúc


Nghiên cứu cho thấy cần phân biệt ba điều: kiểm đúng tổng VP, phát lại một phiên bản mã, và xác minh quy tắc đã được triển khai tại thời điểm bỏ phiếu. API sống có thể phản ánh sửa trạng thái sau bỏ phiếu, grant budget và manual intervention; commit lịch sử không đủ chứng minh production deployment. Formal E1 được để trống thay vì lấy mẫu khớp kết quả làm chuẩn.

M0 không đạt kiểm định ngoài mẫu. Các số về 20%/5 điểm phần trăm chỉ kiểm trong thế giới giả định, không ước lượng thực chứng động cơ hay chi phí tấn công. Chủ sở hữu thật không quan sát được, nguồn VP không chỉ có token chuyển tự do, budget và utility chưa hiệu chỉnh; chia ví giả định trước snapshot không chứng minh mọi tài sản/ủy quyền thật đều chia được. Tập năm 2020 và hệ thống Aragon cũ chưa thu hồi. Lịch sử toàn bộ lần thay phiếu chưa có.

Sai lệch cấu trúc: chặn hầu hết proposal làm dominance giảm giả tạo; cutoff whale làm mẫu số 0; không có feasible opportunity làm success thấp vô nghĩa; wallet HHI/Nakamoto đẹp hơn do aliases; raw majority vẫn có thể do whale quyết định; paired path thích nghi có thể khác fixed-ballot theorem. Bảng normal_pass/paralysis/attempts/opportunities và owner metrics giữ lại các hiện tượng này. Không loại lượt bất lợi.

Bootstrap percentile và Bonferroni ở nhiều tầng bảo thủ, 50 seed không bảo đảm quyết định ở mọi ô; pilot precision chỉ dự báo CI thường. Không gán inconclusive thành meets. Chưa có xác nhận độc lập trên lưới α dày, chưa dự báo theo từng type/regime, chưa so welfare/chi phí thật. Các thất bại kiểm định và hạng mục chưa hoàn tất được công khai trong completion status.

Hướng tiếp: lấy lịch sử deployment/config/budget và bằng chứng overrides; phục hồi Aragon 2020; xây dữ liệu quyền không tham gia ở snapshot; hiệu chỉnh hành vi trên train mới và kiểm định holdout độc lập; thực nghiệm cơ chế cấp chủ hoặc chứng nhận Sybil với giả định nhận diện rõ ràng. Không khuyến nghị áp dụng trần ví vào DAO thật chỉ từ mô phỏng này.


## 15. Độ nhạy


Tám nhánh mỗi nhánh đầy đủ ma trận: participation .4/.9; reaction 0/.3; whale cutoff .2/.5; rounds 12/48. Các thông số khác giữ nguyên, cùng seed để so sánh. Bảng Sensitivity_Analysis ghi dominance, normal_pass, manipulation và chênh lệch so M0 trong chính nhánh đó. Không dùng baseline MAIN khi thay hành vi nhánh sensitivity.

Whale cutoff cao hơn thị phần chủ lớn nhất làm tỷ lệ whale bằng 0 theo định nghĩa, không phải đã bảo vệ thành công; relative reduction null nếu M0=0. reaction=0 vẫn còn phản hồi learning theo outcome kỳ trước; không gọi là toàn bộ hành vi cố định. Với fixed ballots structural stress mới có điều kiện thích hợp để áp định lý subset.

Margin_Sensitivity khảo sát H1=.1/.2/.3; H2/H3=.025/.05/.1 bằng CI đã có, là quyết định khám phá. Seed_Sensitivity so prefix 25 với toàn bộ 50, không phải replicate độc lập. Hình 15 cho nhánh medium/k1; full CSV mới là kết quả đầy đủ. Phân tích theo proposal type/giai đoạn lịch sử chỉ có ở dữ liệu quan sát và replay; mô hình chưa nhận diện hành vi theo từng regime nên chưa thể kết luận tính bền xuyên giai đoạn. Tăng số vòng không đồng nghĩa tăng số seed độc lập.

Kết luận cấu trúc bền: QC1 không cắt quyền đa số; trần ví có thể bị pha loãng bằng aliases; HHI ví khác HHI chủ. Miền α đáp ứng phụ thuộc tập trung, turnout, phản ứng và giới hạn hoạt động; không ngoại suy các ô meets sang toàn DAO.


## 16–18. Đóng góp, thực tiễn và nghiên cứu tiếp theo

Đóng góp là đặc tả QC1 đúng threshold-only, kiểm bất biến bằng số hữu tỷ, phân biệt owner/wallet và định lý chia ví, công khai failure M0 và bằng chứng historical còn thiếu, cùng pipeline có thể kiểm tra số liệu. Ý nghĩa thực tiễn: yêu cầu xác minh lịch sử và mục tiêu vận hành trước khi khuyến nghị áp dụng; không đề nghị triển khai QC1 từ mô hình chưa xác thực. Hướng tiếp nằm trong 13_DISCUSSION_AND_LIMITATIONS.md.

## 19. Vị trí bằng chứng

research_results.xlsx có đủ 15 sheet yêu cầu, mỗi sheet chỉ đường đến tables CSV. figures/01–16 kèm dữ liệu vẽ lại; data/main_runs.csv và tám sensitivity_runs.csv là cấp lượt; data/<experiment>/rounds_<seed>.csv.gz là cấp kỳ. configs có protocol, seed, tham số và quyết định pilot. logs có thực thi, môi trường, kiểm tái lập và trạng thái hoàn thành. RESEARCH_RAW_DATA.zip có raw HTTP, normalized proposals/votes/governance và nguồn provenance. MANIFEST.json chứa hash từng tệp bàn giao.

## 20. Kết luận được phép và chưa được phép

Được nói: số liệu quan sát, kết quả replay khám phá dưới công thức đã nêu, các ô synthetic meets/fails/inconclusive, thất bại M0 validation, định lý QC1 và chia ví dưới giả định rõ ràng. Chưa được nói: QC1 đã làm giảm thao túng thực tế, mô hình đã xác thực Decentraland, năm 2020 không có DAO, một ví là một người, HHI ví giảm nghĩa owner power giảm, hoặc tìm tối ưu toàn cục. Formal E1 hiện chưa chạy trên mẫu đủ rule evidence (n=0); không gọi CSV exploratory là E1 formal hoàn tất.

## 21. Đề xuất sửa từng chương


Tên mới dùng đúng mục tiêu kiểm định tồn tại ngưỡng phù hợp, không viết như kết quả tối ưu đã biết. Không cần chạy lại mọi thí nghiệm để trích số; mỗi con số ghi CSV, cột, tập lọc hoặc sheet tương ứng.

Chương 1: nêu H1–H3 và practical margins là đề xuất nghiên cứu, kết luận thực chứng hiện chưa đủ bằng chứng. Chương 2: thay phạm vi cũ bằng Annual_Statistics và Data_Funnel; phân biệt 2020 thiếu dữ liệu với không có DAO; trình bày HHI/Gini/Nakamoto/TopK/delegation, thiếu ownership và dữ liệu retained. Chương 3: giữ utility kỳ vọng và ràng buộc owner resource, bổ sung QC1 threshold-only và chứng minh subset/splitting, không dùng CAP thay QC1.

Chương 4: dùng ODD, preregistration, pilot và ma trận đủ 4.500 lượt; báo train/holdout, thất bại M0, bootstrap seed cluster, CI family, toàn bộ ba trạng thái. Tách E1 formal chưa đủ dữ liệu, E1 exploratory và E2/E3 synthetic. Chương 5: phân tích Pareto, miền α theo tầng, đình trệ và defense loss; kết luận chưa đủ bằng chứng cho Decentraland thật, không công bố tối ưu toàn cục.

Phụ lục: nguồn, schema, audit, test logs, hashes, seed và commands. Bản Word hiện có chỉ là báo cáo rút gọn; chưa có BTL Blockchain(1).docx để redline chính xác từng đoạn. Không đổi số 2852 cũ thành 2856 ở các thí nghiệm cũ chưa chạy lại; dùng bảng đối chiếu phạm vi và thời điểm.
