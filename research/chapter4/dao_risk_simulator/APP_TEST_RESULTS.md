# Kết quả kiểm thử ứng dụng

Phiên bản DAO-RISK-SIMULATOR-1.0. Kết quả chính thức trong VERIFICATION.json/TEST_EXECUTION_LOG.txt, log từng phạm vi ở thư mục này. Mỗi scope chạy bằng subprocess mới, pytest có collection>0, exit0, không skip/xfailed/error; SHA-256 nguồn kiểm trước/sau.

**505/505 bài đạt:62 kiểm thử4.5 và443 hồi quy**. Trong62 bài,46 kiểm service và16 kiểm UI, gồm các trường hợp tham số hóa. Năm demo thực thi đạt5/5 điều kiện kỳ vọng, không cộng năm demo thành năm bài pytest.

| Phạm vi | Số bài |
|---|---:|
| initialization |33|
| behavior |49|
| token_weighted |31|
| qv |32|
| ve_cap |52|
| attack_model |50|
| pilot |30|
| main_mc |10|
| main_audit_v2 |3|
| sensitivity |20|
| sensitivity_audit_v2 |43|
| baseline |45|
| ch3_margins |27|
| ch3_critical |18|
| app |62|
| Tổng |**505**|

## Ánh xạ22 yêu cầu kiểm thử

| Yêu cầu | Kiểm chứng thực thi |
|---|---|
|1 Import app | test_pages_import_and_render_without_errors,6trang |
|2 Đúng module | test_real_modules_loaded, kiểm absolute engine path |
|3 Kịch bản chạy thật | test_valid_scenario_calls_actual_engine_and_matches |
|4 Không khả thi đúng lý do | test_flash_infeasible_for_snapshot_reason |
|5 VP âm/không hữu hạn | test_bad_vp_rejected,5trường hợp |
|6 Cap không hợp lệ | test_bad_cap_rejected,4trường hợp |
|7 Thiếu grant | test_string_label_without_grant_not_ready; UI grant not default |
|8 Grant sai | test_bad_grant_denied,role/timing/principal/content |
|9 General chưa triển khai | test_uninformed_targeted_and_general_are_distinct |
|10 Không đọc khóa tương lai | test_ve_future_extension_not_read_at_snapshot |
|11 Không nhân VP | test_split_conserves_source_and_cash,k1/2/4/8 |
|12 Không tạo tiền | Cùng bài trên kiểm identity từng principal; VE scale không tạo ngân sách |
|13 Decline không là failure | test_declined_not_attempted_failure |
|14 Mẫu số0 | test_zero_denominators_null_and_display |
|15 QV đúng công thức | test_actual_qv_not_floor_and_source_unchanged + đối chiếu model thật |
|16 Cùng seed/config | test_same_request_reproducible; batch repeatable |
|17 Xuất/nhập lại | test_export_import_roundtrip_and_unknown_kept; test_import_json_and_execute_without_default_overwrite |
|18 Ghép cặp | test_paired_metrics_known_answers + UI3cơ chế cùngworld |
|19 Không ghép VE sai | test_ve_not_pooled_with_vp; UI ve_stays_separate |
|20 Không thay lịch sử | test_prior_results_immutable và protect sau từngscope |
|21 Loại kết quả cũ | test_changed_parameter_and_version_change_identity; no_simulation_result_cache; hai test UI thay tham số/phiên bản |
|22 Không tự tạo risk score | test_no_undefined_risk_score |

Các bài bổ sung kiểm giới hạn batch, TypeA endpoint, TypeB thực sự đổi điểm, duplicate grid, malformed JSON và unknown attempted outcome. Hồi quy cho lỗi co giãn MANA được giữ trong test_ve_mana_scale_regression_no_budget_creation.

Một số lượt kiểm thử đầu phát hiện lỗi ở nhánh mana_scale và cách lấy reason tổng quát; đã sửa trong service, không sửa model cũ. Test UI ban đầu dùng sai API membership session_state cũng được sửa trong test. Chỉ log chạy cuối505bài là kết quả bàn giao. Test legacy cũ vẫn có các giới hạn từng nêu ở4.4V2; đạt hồi quy không chứng minh mọi kết luận lịch sử là đúng.

## Giao diện thực tế

Streamlit đã khởi động127.0.0.1:8501. Đã cấp grant, bấm chạy một lượt và đối chứng trên trình duyệt; kết quả/biểu đồ được render từ service. AppTest bao phủ6trang, lỗi đầu vào, import, batch, VE, TypeB và cache/version. Ảnh desktop/mobile tại screenshots/. agent-browser có lỗi snapshot cây truy cập trên trang cấu hình; doctor không phát hiện lỗi môi trường, nên kiểm bằng rendered text, thao tác semantic locator và ảnh; không xem snapshot lỗi là bằng chứng pass.
