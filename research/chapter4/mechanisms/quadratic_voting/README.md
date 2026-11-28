# Mục 4.2.2: Quadratic Voting giới hạn

Triển khai WALLET_SQRT_SINGLE_CHOICE_V1 trên dữ liệu quan sát cố định. Không là QV cổ điển đầy đủ hoặc bản sao Snapshot QV. Chỉ hoàn thành 4.2.2.

Đọc [bản thảo báo cáo](CH4_4_2_2_REPORT_DRAFT.md), [kết quả lịch sử](QV_HISTORICAL_COUNTERFACTUAL.md), [kiểm thử](QV_TEST_RESULTS.md) và [rà soát](QV_REVIEW.md). QV_RESULTS.csv chỉ gồm đủ 1.023 đề xuất lịch sử; QV_SYNTHETIC_RESULTS.csv tách hai đề xuất fixture.

## Tái lập với workspace đầy đủ

Python 3.11 trở lên, thư viện chuẩn; cần các thư mục dữ liệu và mô-đun các chương trước. Chạy tại D:\BTL_Blockchain:

~~~powershell
python chapter4/mechanisms/quadratic_voting/verify_qv.py
~~~

Lệnh chạy 190 bài kiểm, tính toàn mẫu hai lần khi chặn mạng, đối chiếu kết quả byte trong replay/ và checksum cũ. Mỗi lượt nạp nguồn kiểm toàn bộ dữ liệu nên cần chờ hoàn tất. Log và VERIFICATION.json ghi trạng thái thực thi.

Chỉ tính lại kết quả:

~~~powershell
python chapter4/mechanisms/quadratic_voting/run_qv.py
~~~

Output mặc định nằm trong thư mục này; --output chỉ chấp nhận thư mục con. Không dùng runner cũ vì chúng có thể ghi lại kết quả cũ. Không chạy lại prepare_qv.py để tái lập: đó là bước chụp đầu vào và nguồn trước triển khai, cần mạng và có thể thay mốc bảo vệ. SOURCE_MANIFEST.json cùng sources/ đã đủ để xem phiên bản nguồn.

## Tệp và khóa

| Thành phần | Tệp |
| --- | --- |
| Cơ sở và nguồn | QV_THEORY_AND_SELECTION.md, SOURCE_MANIFEST.json, sources/ |
| Thiết kế/giới hạn | QV_MECHANISM_DESIGN.md, QV_SYBIL_ASSESSMENT.md, QV_BEHAVIOR_INTEGRATION.md |
| Mã | qv_mechanism.py, qv_behavior_adapter.py, run_qv.py, verify_qv.py |
| Cấu hình | COMPARISON_CONTRACT.json, BEHAVIOR_CONFIG.json |
| Toàn mẫu lịch sử | QV_RESULTS.csv, khóa snapshot_id duy nhất |
| Fixture | QV_SYNTHETIC_RESULTS.csv, SYBIL_FIXTURE.json, BEHAVIOR_* |
| Bằng chứng thực thi | SUMMARY.json, VERIFICATION.json, *_LOG.txt |
| Bảo toàn/tái lập | PROTECTED_INPUTS.json, INPUT_AUDIT.json, RESULT_MANIFEST.json, DELIVERY_MANIFEST.json |

COMPARISON_CONTRACT.json kế thừa hợp đồng Token-Weighted qua đường dẫn và SHA256, đồng thời ghi công thức, đơn vị, chính sách outcome, phạm vi tín dụng, giả định danh tính và hash mã. Tệp cũ không bị sửa. RESULT_MANIFEST.json bao phủ chín kết quả tái lập; DELIVERY_MANIFEST.json bao phủ bộ bàn giao, không bao phủ chính nó và cache.

## Đọc CSV

source_vp_total và raw_option_vp_json dùng VP gốc. qv_total_score và qv_option_scores_json dùng điểm căn theo ví, không có chuẩn hóa. Các trường qv_weight_* là phân vị/min/max trên cùng tập ví có phiếu cuối. raw_gini/raw_hhi và qv_gini/qv_hhi đo phân bố khác nhau nhưng cùng tập ví; tổng 0 để trống.

status/exclusion_reason xác định mẫu số đánh giá. Cờ outcome_changed_vs_historical khác cờ outcome_changed_due_to_weighting_under_common_policy vì chính sách lịch sử còn có ngưỡng VP. Không cộng ba cờ thay đổi thành tổng tác động. 80 dòng chưa đánh giá vẫn có điểm mô tả nhưng không có cờ thay đổi hợp lệ. Các trường attack_success_rate và monetary_attack_cost để trống có chủ đích.

numeric_certificate_json ghi cách quyết định dấu căn từ VP gốc; điểm hiển thị có thể hòa do làm tròn. Các cờ identity_verified, physical_rights_verified và sybil_resistance đều false. Không sử dụng số ví tham gia làm eligible turnout hoặc số người.
