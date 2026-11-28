# Mục 4.1.2: luật biểu quyết cơ sở

Python 3.10 trở lên, chỉ thư viện chuẩn và module của 4.1.1/Baseline. Chạy từ D:\BTL_Blockchain.

~~~powershell
python chapter4/behavior/run_behavior.py
python chapter4/behavior/verify.py
python chapter4/behavior/render_reports.py
~~~

Lệnh đầu chạy duy nhất fixture SYNTHETIC_TEST_ONLY nhỏ; không nạp hành vi từ retained votes. verify chạy kiểm thử mới và hồi quy 4.1.1, chạy lại có mạng bị chặn vào replay_outputs và đối chiếu byte. render_reports tạo lại tài liệu từ kết quả đã kiểm.

~~~powershell
python chapter4/behavior/run_behavior.py --config chapter4/behavior/outputs/CONFIG.json --check-only --output chapter4/behavior/readiness_only
~~~

CONFIG.json có đủ tham số minh họa để xem schema. Không dùng các giá trị minh họa làm tham số ước lượng Decentraland. Output phải trong thư mục nhiệm vụ. --check-only chỉ kiểm chuẩn bị, không tạo kết quả hành vi. READINESS.ready=false nghĩa chưa chạy; kết quả dẫn xuất cũ trong đúng output folder được xóa để tránh nhầm lần chạy.

## API với bộ khởi tạo

BehaviorSession(initialized_world_B,behavior_config) nối world B đã có; API 4.1.1 không thay đổi. Cấu hình scopes phải đầy đủ, không mặc định tất cả 6.004 ví có quyền. run chỉ thực hiện một lần; decide là hàm thuần nhận decision_view, không nhận world hoặc archive.

CLI hiện chỉ dựng thế giới tổng hợp qua build_world cũ. Chưa có CLI chạy hàng loạt ví lịch sử, chưa đánh giá dự báo hoặc chạy các nhóm thí nghiệm 4.2. Adapter dùng được cho một world B khác khi có cấu hình scope đầy đủ, nhưng không tự điền những quyền/utility còn thiếu.

## Tệp bàn giao

- BEHAVIOR_MODEL, DECISION_RULES và UTILITY_INTEGRATION mô tả động cơ, hành động và đơn vị.
- INFORMATION_AND_SCHEDULING mô tả cửa sổ thông tin và commit đồng thời.
- BEHAVIOR_INPUT_CONTRACT là schema và tiêu chí ready.
- BEHAVIOR_VALIDATION và VERIFICATION.json ghi bằng chứng, không chứng nhận thực nghiệm.
- CH4_4_1_2_REPORT_DRAFT là bản thảo khoa học.

outputs có CONFIG, READINESS, INPUT_AUDIT, SUMMARY, DECISION_HISTORY, DECISION_VIEWS, EVIDENCE_LAYER và FINAL_BALLOTS; OUTPUT_MANIFEST khóa 8 tệp. Rational utility được lưu dạng phân số khi cần; tiền/VP giữ thập phân, null vẫn là thiếu.

PROTECTED_INPUTS khóa 1350 tệp cũ. Không sửa dữ liệu hoặc báo cáo Chương 3, module khởi tạo hay kết quả cũ. Hai log kiểm thử là TEST_LOG.txt và INITIALIZATION_REGRESSION_LOG.txt.

## Những phần chưa triển khai

Không có hành vi tấn công/phòng thủ, chuyển giao, vay, mua quyền, mạng xã hội hoặc Monte Carlo. strategic_extension chỉ là điểm mở và báo NotImplementedError. Tham số sở thích, epsilon, lịch, niềm tin và quyền của fixture là giả định. Muốn mô phỏng tấn công cần một đặc tả và kiểm riêng, không chỉ đổi nhãn vai trò.
