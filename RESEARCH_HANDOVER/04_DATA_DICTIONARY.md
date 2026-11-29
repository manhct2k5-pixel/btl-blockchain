# Từ điển dữ liệu

`tables/Concentration_Metrics.csv`: snapshot_id khóa đề xuất; created/start/end Unix UTC giây; snapshot_block số block, không phải Unix time; year theo created UTC; type từ Governance; snapshot_type từ Snapshot; wallets số phiếu cuối/ví đã chuẩn hóa; total_vp tổng VP của phiếu cuối, đã bao gồm thành phần được ủy quyền; threshold là required_to_pass quan sát, không xác nhận thời điểm triển khai. official_status là trạng thái khi truy xuất, official_pass chỉ passed/enacted/rejected; các trạng thái khác null.

gini, hhi, top1/5/10 theo VP ví đang xuất hiện trong phiếu cuối. nakamoto là số ví nhỏ nhất giữ **hơn** 50%; bằng đúng 50% chưa đủ. Gini tính cả phiếu VP=0 trong danh sách; tổng bằng 0 thì các chỉ tiêu phân bố null. delegated_share là tổng component delegation/tổng VP cho đề xuất có strategy đó; thiếu strategy được ghi unknown_not_zero. Tỷ lệ năm là trung bình không trọng số các tỷ lệ đề xuất có quan sát, không phải tỷ trọng delegation trên toàn nguồn tài sản.

candidate_eligible: tally final, số phiếu/điểm/components khớp, choices nhị phân Yes/No hoặc Yes/No/Abstain, threshold có quan sát, basic/single-choice. formal_eligible còn yêu cầu triển khai quy tắc lịch sử có bằng chứng; hiện toàn bộ false. M0/QC1 replay thuộc scope khám phá; candidate_rule_result thuộc mô phỏng mã lịch sử ứng viên, không coi là chứng nhận production.

`data/main_runs.csv` và các nhánh sensitivity: mỗi dòng là alpha/concentration/wallets/seed và trung bình trong một lượt. `data/<experiment>/rounds_<seed>.csv.gz`: từng kỳ, gắn nhãn synthetic, có phiếu tổng, đóng góp ngưỡng, nguồn VP, ngân sách, cờ cơ hội/thử/thành công, chỉ tiêu cấp ví/chủ. `seed_<seed>.json`: checkpoint cấu hình và 90 ô của seed, không có thông tin xác thực.

dominance/pivotal: kết quả thay đổi khi rút hoặc đổi toàn bộ phiếu của whale tham gia, chia toàn bộ kỳ. whale_majority: whale đang tham gia nắm >50% VP tham gia. threshold_dependency: đề xuất được thông qua nhưng bỏ VP Yes whale thì Yes<T. normal_pass và paralysis dùng toàn bộ kỳ normal; threshold_failure dùng toàn bộ kỳ, cần Yes>No nhưng không đạt ngưỡng; majority_failure dùng toàn bộ kỳ khi Yes≤No; participation = số chủ tham gia/tổng chủ, không đếm aliases là người mới.

manipulation: số kỳ harmful mà có attacker thì qua, bỏ attacker thì không qua / toàn bộ harmful. success_per_opportunity dùng cùng tử số chỉ trong feasible và mẫu số feasible; success_per_attempt dùng số attempt. feasible là harmful có whale tham gia, có thể chuyển outcome theo M0 tuyến tính; không phải lời tiên tri được cung cấp cho tác tử. final_budget là tổng đơn vị utility chưa chi, không phải USD.

Hypothesis_Testing chứa estimate, practical margin, CI95 thường, simultaneous CI cho family 270, p_bootstrap/p_bonferroni bổ trợ, status meets/fails/inconclusive. Null không tự chuyển 0. `Pareto_Frontier` chỉ so các α trong cùng concentration/wallet count. `Parameters` tách calibrated và assumed; `Data_Sources` ghi nguồn và vai trò.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
