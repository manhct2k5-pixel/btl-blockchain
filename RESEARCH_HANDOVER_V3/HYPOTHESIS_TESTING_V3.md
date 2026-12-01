# Kiểm định H1–H3

H1 là giảm ít nhất 20% withdrawal pivotal rate của ví lớn. H2 là giảm không quá5 điểm phần trăm normal proposal pass rate. H3 là đồng thời H1/H2 trong tập kịch bản đã khóa. Các mức này là thiết kế nghiên cứu, không tiêu chuẩnDecentraland.

| alpha   |   proposals |   baseline_pivotal |   pivotal |   blocked |   relative_reduction |   pass_loss | H1_status             | H2_proxy_status       |
|:--------|------------:|-------------------:|----------:|----------:|---------------------:|------------:|:----------------------|:----------------------|
| 1       |         133 |                 25 |        25 |         0 |                 0    |   0         | sufficient_failure    | sufficient_support    |
| 1/2     |         133 |                 25 |        25 |         4 |                 0    |   0.0300752 | insufficient_evidence | insufficient_evidence |
| 1/3     |         133 |                 25 |        28 |        13 |                -0.12 |   0.0977444 | insufficient_evidence | insufficient_evidence |
| 1/4     |         133 |                 25 |        20 |        26 |                 0.2  |   0.195489  | insufficient_evidence | sufficient_failure    |
| 1/5     |         133 |                 25 |        21 |        37 |                 0.16 |   0.278195  | insufficient_evidence | sufficient_failure    |
| 1/10    |         133 |                 25 |         1 |        91 |                 0.96 |   0.684211  | sufficient_support    | sufficient_failure    |

HistoricalR và historicalL là chỉtiêu ví/hoạtđộng trên phiếu đã quan sát; H2proxy không thay thế H2 normal. 1/3 làm tăng12%pivotality, mất13/133=9.774 điểm phần trăm pass rate. 1/10 giảm96%pivotality nhưng chặn91 proposal, mất68.421 điểm phần trăm. Giảm do proposal bịchặn được phân rã, không coi là lợi ích đủ.

5000bootstrap ghép cặp theo tháng lịch, giữ cả tháng rỗng và tất cảproposal của tháng. Bonferroni12 so sánh cho6 alpha×2 ràng buộc gộp, CI biên dùng quantile .05/(2×12). Đây là khoảng đồng thời 95% dưới giả định resampling; chưa bao gồm toàn bộ phụ thuộc ví dài hạn. Sensitivity moving3 tháng được lưu riêng. Có1 thành phần Mạng ví với133 proposal ởcomponent lớn nhất; không thể dùng componentbootstrap để giả vờ có nhiều cụm độc lập.

H1score=.8base-new; H2proxyscore=.05-L. CI dưới>=0: sufficient_support; CItrên<0: sufficient_failure; còn lại insufficient_evidence. Rnull nếu baseline0, công bố tỷ lệ bootstrap baseline0. Mean/median/SD/CI củaR và seed effect cùng chuẩn hóa paired effect có trong bảng kết quả. Không có pvalue giả chính xác từ hàngtrăm seed trên cùng proposal.

Chưa đủ bằng chứng cho H2 normal ở mọialpha vì thiếu nhãn normal. H3 chính sách vì thế insufficient_evidence. Robust_scenario_regions chỉ có kiểm tra proxy điểm ước lượng trên tập giả định, không là kiểm định xác nhận. Không chọnalpha bằng kết quả nhánh ngoài phạm vi.
