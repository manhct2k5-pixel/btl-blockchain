# BÁO CÁO KIỂM CHỨNG VÀ XÁC THỰC TOÀN VẸN (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Công bố nhật ký kiểm thử, kết quả chạy 13 phạm vi độc lập, cổng kiểm định `SENSITIVITY_GATE.json` và bảng đối chiếu toàn vẹn dữ liệu.

---

## 1. KẾT QUẢ THỰC THI TOÀN BỘ BỘ BÀI KIỂM THỬ (400 BÀI KIỂM THỬ)

Bộ kiểm tra toàn diện `verify_sensitivity.py` thực thi thông qua quy trình pytest ngặt nghèo với cơ chế fail-closed: Nếu bất kỳ một phạm vi nào không thu thập được bài kiểm thử nào ($n = 0$) hoặc có bài kiểm thử bị lỗi, toàn bộ hệ thống kiểm định sẽ lập tức dừng lại và báo lỗi.

Kết quả kiểm định đạt được:
- **Tổng số bài kiểm thử thực sự thực thi:** **400 / 400 bài**.
- **Tỷ lệ thành công:** **100,0% (400 PASSED, 0 FAILED, 0 SKIPPED)**.
- **Thời gian thực thi:** $\approx 35$ giây.

### Bảng số lượng bài kiểm thử theo 13 phạm vi:

| STT | Tên phạm vi kiểm thử (`scope`) | Thư mục kiểm thử | Số bài kiểm thử đạt | Trạng thái xác nhận |
|:---:|---|---|:---:|:---:|
| 1 | `sensitivity` | `chapter4/experiments/sensitivity_analysis/tests/` | **20** | **PASSED [OK]** |
| 2 | `audit_tests` | `chapter4/experiments/monte_carlo_main_audit_v2/tests/` | **3** | **PASSED [OK]** |
| 3 | `main_mc` | `chapter4/experiments/monte_carlo_main/tests/` | **10** | **PASSED [OK]** |
| 4 | `pilot` | `chapter4/experiments/monte_carlo_pilot/tests/` | **30** | **PASSED [OK]** |
| 5 | `attack_model` | `chapter4/experiments/attack_model/tests/` | **50** | **PASSED [OK]** |
| 6 | `initialization` | `chapter4/initialization/tests/` | **33** | **PASSED [OK]** |
| 7 | `behavior` | `chapter4/behavior/tests/` | **49** | **PASSED [OK]** |
| 8 | `token_weighted` | `chapter4/mechanisms/token_weighted/tests/` | **31** | **PASSED [OK]** |
| 9 | `qv` | `chapter4/mechanisms/quadratic_voting/tests/` | **32** | **PASSED [OK]** |
| 10 | `ve_cap` | `chapter4/mechanisms/vote_escrow_capping/tests/` | **52** | **PASSED [OK]** |
| 11 | `baseline` | `baseline/tests/` | **45** | **PASSED [OK]** |
| 12 | `ch3_margins` | `ch3_3_3_1/tests/` | **27** | **PASSED [OK]** |
| 13 | `ch3_critical` | `ch3_3_3_2/tests/` | **18** | **PASSED [OK]** |
| **TỔNG CỘNG** | **13 PHẠM VI TOÀN HỆ THỐNG** | **TOÀN BỘ CƠ SỞ MÃ NGUỒN** | **400** | **100% THÀNH CÔNG** |

---

## 2. KIỂM ĐỊNH 20 TIÊU CHUẨN PHƯƠNG PHÁP LUẬN BẮT BUỘC

Toàn bộ 20 tiêu chuẩn trong hợp đồng nghiên cứu đã được tự động hóa thành 20 bài kiểm thử đơn vị độc lập tại `tests/test_sensitivity.py`:

1. `test_criterion_01_probability_sum_one`: Tái trọng số giữ đúng tổng xác suất bằng 1 ($p + (1-p) = 1$). [ĐẠT]
2. `test_criterion_02_reweighting_at_p_zero`: Tỷ trọng SPLIT bằng 0 loại bỏ hoàn toàn đóng góp của SPLIT, khớp chính xác tỷ lệ của họ OTHER. [ĐẠT]
3. `test_criterion_03_reweighting_at_p_one`: Tỷ trọng SPLIT bằng 1 chỉ giữ lại duy nhất đóng góp của SPLIT. [ĐẠT]
4. `test_criterion_04_reproduce_4_3_baseline`: Tại $p = 257/709$, công thức tái trọng số tái tạo chính xác từng chữ số kết quả gốc của Mục 4.3 (17, 35, 36 ca). [ĐẠT]
5. `test_criterion_05_eligible_attempted_distinction`: Phân biệt tuyệt đối giữa mẫu số đủ điều kiện (`eligible`) và số lượt kích hoạt (`attempted`). [ĐẠT]
6. `test_criterion_06_reweighting_preserves_raw_data`: Phân tích tái trọng số không làm thay đổi bất kỳ ô dữ liệu nào của tệp gốc `MC_MAIN_RESULTS.csv`. [ĐẠT]
7. `test_criterion_07_vp_conservation_on_split`: Tổng quyền biểu quyết chia nhỏ vào các ví luôn bằng chính xác số dư VP nguồn ($\sum \text{VP}_{\text{alias}} = \text{VP}_{\text{source}}$). [ĐẠT]
8. `test_criterion_08_budget_not_multiplied`: Việc chia nhỏ ví không làm nhân bản ngân sách lỏng của kẻ tấn công. [ĐẠT]
9. `test_criterion_09_uninformed_voter_denied_future_info`: Tác tử cử tri thông thường không được phép sử dụng thông tin đề xuất tương lai chưa công bố. [ĐẠT]
10. `test_criterion_10_informed_proposer_allowed_when_configured`: Quyền Informed Proposer được kiểm tra minh thị theo cấu hình thực nghiệm. [ĐẠT]
11. `test_criterion_11_qv_exact_precision`: Trọng số Quadratic Voting được tính toán với độ chính xác cao bằng số thực Decimal 100 chữ số, không bị làm tròn nguyên. [ĐẠT]
12. `test_criterion_12_capping_threshold_exact`: Cơ chế Capping áp dụng đúng ngưỡng trần đã cấu hình ($\min(\text{VP}, \text{cap})$). [ĐẠT]
13. `test_criterion_13_cap_change_does_not_mutate_source_vp`: Thay đổi mức trần Capping không làm đột biến số dư VP gốc trong sổ đăng ký. [ĐẠT]
14. `test_criterion_14_ve_no_future_lock_events`: Cơ chế Vote-Escrow không đọc bất kỳ sự kiện tạo khóa nào sau thời điểm snapshot. [ĐẠT]
15. `test_criterion_15_mechanism_order_invariance`: Đảo ngược thứ tự thực thi cơ chế (TW $\to$ QV $\to$ CAP so với CAP $\to$ QV $\to$ TW) không làm thay đổi kết quả. [ĐẠT]
16. `test_criterion_16_deterministic_reproducibility`: Cùng hạt giống và cấu hình cho kết quả trùng khớp từng byte. [ĐẠT]
17. `test_criterion_17_bootstrap_paired_world_unit`: Thuật toán Bootstrap thực hiện lấy mẫu ghép cặp ở cấp độ đơn vị `world_id`. [ĐẠT]
18. `test_criterion_18_infeasible_not_failed_attack`: Các trường hợp hành động không khả thi được đánh dấu rạch ròi, không tính gộp vào số ca tấn công thất bại. [ĐẠT]
19. `test_criterion_19_no_overwriting_old_mc`: Hồ sơ dữ liệu của Mục 4.3 và Mục 4.1-4.2 được bảo tồn nguyên vẹn. [ĐẠT]
20. `test_criterion_20_model_conditional_declaration`: Hợp đồng thực nghiệm tuyên bố minh thị bản chất giả định tổng hợp `A_SYNTHETIC_ASSUMPTION`. [ĐẠT]

---

## 3. BẢO TOÀN TÍNH TOÀN VẸN DỮ LIỆU CŨ

Nghiên cứu đã đối chiếu mã băm SHA-256 của toàn bộ các tệp tin quan trọng của Mục 4.3 trước và sau khi thực thi phân tích độ nhạy Mục 4.4:
- `chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv`: **KHÔNG ĐỔI (INTACT)**.
- `chapter4/experiments/monte_carlo_main/WORLDS.json`: **KHÔNG ĐỔI (INTACT)**.
- `chapter4/experiments/monte_carlo_main/MC_MAIN_CONTRACT.json`: **KHÔNG ĐỔI (INTACT)**.
- `chapter4/experiments/monte_carlo_main/MC_RESULT_DETAILS.json`: **KHÔNG ĐỔI (INTACT)**.

Toàn bộ dữ liệu của Mục 4.4 được lưu trữ độc lập tại thư mục riêng `chapter4/experiments/sensitivity_analysis/`, bảo đảm tính phân lập tuyệt đối của các giai đoạn nghiên cứu.
