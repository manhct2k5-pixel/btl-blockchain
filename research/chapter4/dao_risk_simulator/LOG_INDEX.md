# Nhật ký và bằng chứng bàn giao

- **VERIFICATION.json, TEST_EXECUTION_LOG.txt, VERIFICATION_CONSOLE.txt:** kết quả chính thức của lần chạy cuối, 505/505 bài.
- **APP_TEST_LOG.txt:** 62 bài service/UI của ứng dụng trong lần chạy cuối.
- **INITIALIZATION_TEST_LOG.txt, BEHAVIOR_TEST_LOG.txt, TOKEN_WEIGHTED_TEST_LOG.txt, QV_TEST_LOG.txt, VE_CAP_TEST_LOG.txt, ATTACK_MODEL_TEST_LOG.txt, PILOT_TEST_LOG.txt, MAIN_MC_TEST_LOG.txt, MAIN_AUDIT_V2_TEST_LOG.txt, SENSITIVITY_TEST_LOG.txt, SENSITIVITY_AUDIT_V2_TEST_LOG.txt, BASELINE_TEST_LOG.txt, CH3_MARGINS_TEST_LOG.txt, CH3_CRITICAL_TEST_LOG.txt:** 14 phạm vi hồi quy, tổng443 bài.
- **DEMO_EXECUTION_LOG.txt và demos/DEMO_RESULTS.json:** năm demo đã thực thi, điều kiện kỳ vọng đều đạt.
- **BROWSER_VALIDATION.json và screenshots/:** thao tác trình duyệt thật, tình trạng server và ảnh giao diện desktop/mobile.
- **UI_EVALUATION_INTERNAL.md:** đánh giá giao diện bằng tác tử độc lập cùng nhà cung cấp. Không gọi là đánh giá chéo nhà cung cấp.
- **DEVELOPMENT_SERVICE_TEST_LOG.txt, DEVELOPMENT_UI_TEST_LOG.txt, screenshots/development_execution.png:** bằng chứng trong lúc phát triển, có thể chứa lỗi đã sửa; không dùng thay kết quả cuối.

Checksum bàn giao nằm trong CHECKSUMS.json; không tự băm CHECKSUMS.json và không gồm cache Python/pytest. Hash tệp cũ được giữ riêng trong PROTECTED_INPUTS.json, không tái tạo manifest đó sau khi chạy.
