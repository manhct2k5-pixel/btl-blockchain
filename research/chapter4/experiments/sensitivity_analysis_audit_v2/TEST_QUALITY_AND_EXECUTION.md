# Chất lượng và thực thi kiểm thử

Quy trình chạy mỗi phạm vi bằng tiến trình pytest mới, tắt pytest cache, lưu stdout/stderr, buộc exit code 0, có ít nhất một bài passed và không có skipped/xfailed/error. Kiểm tra SHA-256 của 1.759 tệp nguồn trước và sau từng phạm vi. Nhật ký chính: `TEST_EXECUTION_LOG.txt`; chi tiết: `*_TEST_LOG.txt`; kết quả máy đọc: `VERIFICATION.json`.

| Phạm vi lịch sử | Passed |
|---|---:|
| sensitivity | 20 |
| main_audit_v2 | 3 |
| main_mc | 10 |
| pilot | 30 |
| attack_model | 50 |
| initialization | 33 |
| behavior | 49 |
| token_weighted | 31 |
| qv | 32 |
| ve_cap | 52 |
| baseline | 45 |
| ch3_margins | 27 |
| ch3_critical | 18 |
| Tổng cũ | **400** |

400 bài cũ đạt không có nghĩa mọi kết luận cũ đúng. Các thiếu sót cụ thể: một số bài sensitivity dùng `if exists` nên có thể không kiểm tra số liệu khi thiếu file; bài pairing tìm chuỗi trong mã thay vì thực thi; bài tồn tại file không kiểm chứng bất biến; bài metadata cũ chấp nhận `success=False`/policy=False cho không hành động. Giữ các bài đó như bằng chứng hành vi lịch sử, bổ sung API V2 đúng nghĩa thay vì sửa nguồn cũ.

Vị trí nguồn: `sensitivity_analysis/tests/test_sensitivity.py` bài 02–04 có nhánh `if reweighting_file.exists()` (dòng 48/59/70); bài 17 (dòng 195) kiểm tra văn bản mã; bài 19 (dòng 211–215) chỉ assert tệp tồn tại; bài 09/18 kiểm tra ngữ nghĩa kết quả cũ. `verify_sensitivity.py:56` gán `original_data_intact=True` không tự tạo manifest toàn nguồn. Bài VE 14 dùng một fixture, không thay thế kiểm chứng toàn bộ sự kiện tương lai của 200 world. Ba bài main_audit_v2 vẫn là kiểm chứng độc lập hữu ích đối với manifest kết quả được chúng bao phủ; không phủ nhận giá trị đó.

32 bài đơn vị mới kiểm tra nghiệm biên/ngoài miền/không tồn tại/trùng đường, pairing bằng ví dụ có đáp án biết trước, seed truyền thật qua generator thay thế, thiếu file phải lỗi, hash thay đổi khi nội dung đổi, quyền/role/content/timeline, UNINFORMED/BLOCKED, phân bổ tổng quát chưa triển khai, null và NOT_EXECUTED, bảo toàn VP/budget, hai chiều VE và sự kiện tương lai. Mười một bài đầu ra yêu cầu dữ liệu thật, đối chiếu 56 ô và 27.034 dòng, mẫu số 2×, capping, bootstrap, seed/stream/hợp đồng hiệu chỉnh, công thức dải chênh lệch, VE bổ sung và tổng hợp độc lập. Không có nhánh bỏ qua vì thiếu kết quả.

Gate trước chạy gồm **432 bài**. Gate cuối đã đạt **443/443 bài**, gồm 400 cũ + 32 đơn vị mới + 11 kiểm thử đầu ra; 0 failures, 0 errors, không skip hay thu thập 0. `VERIFICATION.json` ghi phase=final và 1.759 tệp nguồn không đổi. Một vòng chạy thử Type B đã được dừng khi phát hiện bộ đếm chẩn đoán phụ bị cộng lặp; đã sửa và thêm kiểm tra phân hoạch `worlds=eligible+infeasible+not_ready`, `eligible=attempted+declined`, chạy lại gate trước và tái chạy từ đầu. Các số eligible/attempted/success gốc không bị lỗi này. Không dùng đầu ra chạy dở làm kết quả.
