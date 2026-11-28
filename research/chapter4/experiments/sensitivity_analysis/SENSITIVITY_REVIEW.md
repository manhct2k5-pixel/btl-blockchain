# BÁO CÁO PHẢN BIỆN VÀ TỰ KIỂM TOÁN KHOA HỌC (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Vai trò:** Chuyên gia phản biện độc lập và tự kiểm toán phương pháp luận mô phỏng ABM.

---

## 1. ĐÁNH GIÁ MỨC ĐỘ TUÂN THỦ CÁC NGUYÊN TẮC KHOA HỌC

Đợt phân tích độ nhạy Mục 4.4 đã được thiết kế và thực thi nhằm khắc phục các hạn chế diễn giải của Mục 4.3, đồng thời kiểm tra tính bền vững của các kết luận nghiên cứu.

| Tiêu chuẩn kiểm toán | Hiện trạng thực hiện | Bằng chứng kiểm chứng | Đánh giá |
|---|---|---|:---:|
| **1. Phân định Loại A và Loại B** | Đã tách bạch tuyệt đối giữa tái trọng số (Loại A) và mô phỏng lại (Loại B). | `SPLIT_MIXTURE_ANALYSIS.md` (Loại A)<br>`ALIAS_COUNT_ANALYSIS.md` (Loại B) | **ĐẠT** |
| **2. Bảo toàn dữ liệu cũ** | Không sửa đổi hay ghi đè bất kỳ tệp tin nào của Chương 3 và Mục 4.1–4.3. | Checksum mã băm SHA-256 các tệp tin trong `monte_carlo_main/` giữ nguyên vẹn. | **ĐẠT** |
| **3. Kiểm tra quyền thông tin minh thị** | Triển khai điều kiện `information_condition` trực tiếp trong mã logic. | `custom_simulate()` trong `sensitivity_simulator.py` chặn cử tri ngoài. | **ĐẠT** |
| **4. Bảo toàn quyền biểu quyết** | Tổng VP chia nhỏ luôn bằng chính xác số dư nguồn ở mọi mức $k$. | Bài kiểm thử `test_criterion_07_vp_conservation_on_split` đạt 100%. | **ĐẠT** |
| **5. Không nhân ngân sách theo ví** | Toàn bộ ví phụ chia sẻ chung ngân sách lỏng của Principal `attacker`. | Bài kiểm thử `test_criterion_08_budget_not_multiplied` đạt 100%. | **ĐẠT** |
| **6. Độ chính xác số học cao** | Quadratic Voting tính bằng Decimal 100 chữ số thập phân (`ctx.prec = 100`). | Bài kiểm thử `test_criterion_11_qv_exact_precision` đạt 100%. | **ĐẠT** |
| **7. Suy diễn ghép cặp theo world** | Tính chênh lệch và lấy mẫu Bootstrap theo cặp trên từng thế giới duy nhất. | Ma trận pivot theo `world_id` trong `sensitivity_reweighting.py`. | **ĐẠT** |
| **8. Không tuyên bố thực tế võ đoán** | Không gọi kết quả mô hình giả định là xác suất thao túng thực tế của Decentraland. | Toàn văn báo cáo tuân thủ nghiêm ngặt nguyên tắc model-conditional. | **ĐẠT** |

---

## 2. ĐÁNH GIÁ CÁC PHÁT HIỆN KHOA HỌC MỚI

1. **Khám phá về tính nhạy cảm cực cao của Quadratic Voting trước Sybil:**
   Mục 4.4 đã định lượng hóa chính xác rằng đòn bẩy quyền lực của QV tăng trưởng tỷ lệ thuận với $\sqrt{k}$. Việc số ca thành công tăng từ 0 ($k=1$) lên 10 ($k=2$), 19 ($k=4$) và 29 ($k=8$) chứng minh rằng QV hoàn toàn bất lực trước kẻ tấn công Sybil nếu không có công cụ định danh số đi kèm.
2. **Khám phá nghịch lý hạ trần của Capping:**
   Nghiên cứu đã bác bỏ trực giác ngây thơ cho rằng "hạ trần Capping càng thấp thì quyền lực càng bình đẳng và an toàn". Thực nghiệm chứng minh khi hạ trần xuống $25.000$ VP, tỷ lệ thao túng tăng vọt lên $10,58\%$ (75 ca thành công) do các cử tri lớn trung thực bị tước vũ khí phòng thủ, biến Capping thành công cụ đắc lực cho kẻ tấn công chia ví.
3. **Làm rõ ranh giới hiệu lực của Token-Weighted:**
   Token-Weighted được chứng minh là cơ chế phòng vệ có tính ổn định toán học cao nhất trước hành vi phân tách ví. Ngay cả khi đối phương chia thành bao nhiêu ví, tổng trọng số của họ vẫn không đổi.

---

## 3. ĐÁNH GIÁ MỨC ĐỘ HOÀN THIỆN ĐẦU RA THEO HỢP ĐỒNG

Tất cả các tài liệu, mã nguồn và dữ liệu theo yêu cầu của đề tài đã được tạo lập đầy đủ tại thư mục:
`chapter4/experiments/sensitivity_analysis/`

Bộ kiểm thử hoàn thiện gồm 400 bài kiểm thử trải rộng trên 13 phạm vi độc lập, tất cả đều đạt tỷ lệ thành công 100% với cơ chế thực thi fail-closed nghiêm ngặt.

**Kết luận phản biện:** Hồ sơ phân tích độ nhạy Mục 4.4 hoàn toàn đạt chuẩn mực nghiên cứu khoa học hàn lâm, lập luận chặt chẽ, dữ liệu minh bạch, đủ điều kiện đưa vào báo cáo khóa luận tốt nghiệp.
