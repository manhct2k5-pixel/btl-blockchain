# 4.2.1 Token-Weighted Voting

Python 3.10 trở lên, thư viện chuẩn và các module workspace. Chạy từ D:\BTL_Blockchain:

~~~powershell
python chapter4/mechanisms/token_weighted/run_token_weighted.py
python chapter4/mechanisms/token_weighted/verify.py
python chapter4/mechanisms/token_weighted/render_reports.py
~~~

Runner tên riêng để không trùng baseline/run_baseline.py. Không chạy collector hoặc ghi đè dữ liệu/kết quả cũ. Engine phải có thật trong baseline/engine.py; đường dẫn và SHA được kiểm, không có fallback Governance tự tạo.

Lệnh đầu chạy A lịch sử và B fixture nhỏ đã có, xuất root module. verify chạy các suite, đối chiếu trace đã khóa của 4.1.2 và chạy lại offline vào replay/. render_reports sinh lại bảy Markdown từ dữ liệu đã xác minh.

## Tệp chính

- BASELINE_METRICS.csv: 1.025 dòng, khóa mode,scenario_id,snapshot_id; 1.023 lịch sử và hai tổng hợp.
- HISTORICAL_MISMATCHES.csv: bảy trường hợp vẫn giữ trong mẫu.
- DEFAULT_DEPENDENCY.csv: 49 trường hợp phụ thuộc hằng thiếu chứng cứ.
- MODE_B_DECISIONS/VIEWS/FINAL_BALLOTS/MECHANISM_AUDIT: trace, view được cấp, phiếu cuối và lô cơ chế; không là dữ liệu lịch sử thật.
- BEHAVIOR_BASELINE_CONFIG và COMPARISON_CONTRACT: cấu hình/hash đối chứng, chưa thực hiện so sánh.
- SUMMARY, VERIFICATION, RESULT_MANIFEST và INPUT_AUDIT: kiểm chứng và nguồn.

## Cách đọc CSV

option_vp_json giữ vector đúng choice index. total_vp là tổng nguồn VP; total_effective_weight trùng tổng đó dưới Token identity. voters gồm cả phiếu VP=0 hợp lệ lịch sử, positive_vp_voters tách riêng.

Gini/HHI/top-k và phân vị chỉ trên người đã tham gia từng proposal. concentration_status báo thiếu do V=0; ô trống không là số 0. raw_leader_tie có thể đúng khi mọi lựa chọn đều 0, nên đọc cùng tie_has_positive_vp. signed_gap_over_threshold không phải xác suất; không có cutoff rủi ro tùy ý.

replacement_count và replacement_outcome_change_batches lịch sử để trống vì chưa đủ lịch. Ở B, change_batches là trước/sau cả lô, không quy nguyên nhân riêng một ví khi có nhiều hành động. S1/S2/S3 được chép có kiểm tra từ 3.3.1, giữ status và bound_kind.

baseline_tally_outcome_match khác original_governance_match. official status chỉ đối chiếu; execution_status vẫn UNKNOWN. physical_rights_verified=false cả hai chế độ. eligible_turnout, attack_success_rate và money_attack_cost_usd không được tính, để trống.

## Giới hạn và mở rộng

TokenWeighted là chính sách trọng số duy nhất được triển khai. HistoricalGovernance từ chối policy/đơn vị khác nếu cố dùng trực tiếp threshold cũ. WeightPolicy/OutcomePolicy là điểm mở, không phải một triển khai QV hoặc capping đã thử.

Bridge hành vi hiện chuyên Token identity, có kiểm nguồn và effective weights ở biên lô. Thay cơ chế cần điều chỉnh điểm nối và xác định outcome/thông tin/niềm tin phù hợp, không sửa tùy tiện luật hành vi để tạo kết quả mong muốn.

1391 tệp trước nhiệm vụ được giữ hash. Không Monte Carlo, không phân tích độ nhạy, không mô phỏng tấn công hoặc phòng thủ.
