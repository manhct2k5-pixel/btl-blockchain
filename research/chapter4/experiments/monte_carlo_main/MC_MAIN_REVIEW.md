# BÁO CÁO PHẢN BIỆN VÀ ĐÁNH GIÁ CHẤT LƯỢNG KHOA HỌC (MC MAIN REVIEW)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ thí nghiệm:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Tài liệu:** Đánh giá phản biện độc lập sau đợt thực thi Monte Carlo chính thức Mục 4.3.

---

## 1. TỔNG QUAN ĐÁNH GIÁ

Đợt thực thi Monte Carlo chính thức cho Mục 4.3 đã hoàn thành xuất sắc toàn bộ các chỉ tiêu chất lượng và yêu cầu phương pháp luận được đề ra. Với quy mô 1.000 thế giới nhóm MAIN (3.000 lượt mô phỏng có đối chứng ghép cặp) và 200 thế giới nhóm Vote-Escrow riêng (tổng cộng 3.200 lượt chạy), nghiên cứu đã giải quyết triệt để hai vấn đề phương pháp luận còn tồn tại ở đợt pilot, đồng thời cung cấp một bức tranh định lượng hoàn chỉnh, minh bạch và có khả năng tái lập 100%.

---

## 2. ĐÁNH GIÁ CHI TIẾT THEO CÁC TIÊU CHÍ KHOA HỌC

### 2.1. Xử lý Mẫu số và Khung Đo lường (Denominators & Estimands)
- **Điểm xuất sắc:** Mô hình phân định rạch ròi 6 trạng thái kết quả (A, B, C, D, E, F) và xây dựng 4 chỉ tiêu độc lập với các mẫu số rõ ràng.
- **Tính chuẩn xác kinh tế:** Việc ghi nhận riêng Chỉ tiêu 4 (Target Already Satisfied) đã ngăn chặn hiện tượng quy kết sai nguyên nhân thành công, khi có tới gần 60% đề xuất thực chất đã được cộng đồng thông qua sẵn. Việc giữ mẫu số $n_{\text{eligible}} = 709$ cho Chỉ tiêu chính (Chỉ tiêu 1) bảo đảm tính ngoại sinh và công bằng khi so sánh giữa các cơ chế.

### 2.2. Kiểm toán Trật tự Thời gian tại Snapshot (Snapshot Timing Resolution)
- **Điểm xuất sắc:** Bản sửa đổi V2 (`LEVEL_A_WORLD_GENERATOR_V2`) đã giải quyết hoàn toàn sự nhập nhằng về thời gian.
  - Phân bổ ví Sybil SPLIT hoàn tất tại $g - 1 < g = \text{snapshot\_time}$, bảo đảm số dư ví alias đã xác lập trước khi snapshot đọc dữ liệu.
  - Vị thế khóa Vote-Escrow được tạo lập tại $g - 10 < g$, và sự kiện gia hạn tương lai tại $g + 1 > g$ được chứng minh bằng mã nguồn và bài kiểm thử rằng không làm tăng quyền biểu quyết tại snapshot.
- **Trật tự nhân quả:** Dòng thời gian hoàn toàn đơn điệu tăng nghiêm ngặt: $t_{\text{pub}} < t_{\text{dec}} \le t_{\text{act}} < t_{\text{snap}} < t_{\text{created}} < t_{\text{start}} < t_{\text{end}}$.

### 2.3. Quy mô Mẫu và Độ Chuẩn xác Thống kê (Statistical Precision)
- **Điểm xuất sắc:** Quy mô 1.000 thế giới MAIN mang lại $n_{\text{eligible}} = 709$ và $n_{\text{attempted}} = 388$.
- **Độ chính xác:** Sai số biên (Half-width) của khoảng tin cậy 95% Wilson cho chỉ tiêu chính đạt $1,6\% \le 2,0\%$. Sai số hiệu ghép cặp đạt mức $< 0,8\%$.
- **Sức mạnh phân định:** Phát hiện sự chênh lệch có ý nghĩa thống kê giữa TW và QV (+2,54%, Bootstrap 95% CI $[+1,27\%; +3,95\%]$) và giữa TW và Capping (+2,68%, Bootstrap 95% CI $[+1,27\%; +4,23\%]$). Việc dừng lại ở quy mô 1.000 thế giới thay vì chạy 4.612 thế giới là hoàn toàn đúng đắn về mặt lý thuyết và tối ưu về tài nguyên tính toán.

### 2.4. Tính Toàn vẹn và Khả năng Tái lập (Integrity & Reproducibility)
- **Bảo toàn bất biến:** Không có đồng `TEST_COIN` nào sinh ra từ hư không; quyền biểu quyết nguồn được bảo toàn tuyệt đối qua mọi phép phân chia; mỗi controller chỉ có một tài khoản ngân sách duy nhất dù kiểm soát nhiều ví.
- **Tính bất biến theo thứ tự cơ chế (Order Invariance):** Chạy xuôi (`TW->QV->CAP`) và chạy ngược (`CAP->QV->TW`) cho kết quả trùng khớp từng byte.
- **Bảo toàn dữ liệu cũ:** 1.654 tệp tin cũ cùng toàn bộ hồ sơ pilot được bảo vệ nguyên vẹn 100%, không bị ghi đè.

---

## 3. ĐÓNG GÓP KHOA HỌC CỐT LÕI VÀ PHẢN BIỆN LÝ THUYẾT

1. **Vạch trần "Nghịch lý Phòng thủ":** Đóng góp lớn nhất của đợt Monte Carlo Cấp A là việc chỉ ra tính hai mặt của các cơ chế biểu quyết phi tuyến tính. Quadratic Voting và Capping quả thực giảm thiểu ảnh hưởng của cá voi đơn lẻ không chia ví, nhưng lại tạo ra lỗ hổng nghiêm trọng trước hành vi phân tách ví Sybil (SPLIT). Trong một môi trường phi tập trung không có định danh danh tính bắt buộc, hai cơ chế này có nguy cơ bị thao túng cao hơn gấp đôi so với Token-Weighted truyền thống.
2. **Bác bỏ "Ảo tưởng Gini":** Thí nghiệm cung cấp bằng chứng định lượng đanh thép rằng việc giảm hệ số Gini danh nghĩa (từ 0,255 xuống 0,125) hoàn toàn không đồng nghĩa với việc cải thiện an ninh quản trị. Việc chia nhỏ ví nhân tạo làm giảm Gini trên giấy tờ nhưng lại làm tăng khả năng thao túng thực tế.

---

## 4. KẾT LUẬN VỀ MỨC ĐỘ SẴN SÀNG

- **Mục 4.3 đã hoàn thành trọn vẹn ở mức cao nhất.** Toàn bộ hồ sơ số liệu, bảng biểu, mã nguồn, bài kiểm thử và bản thảo báo cáo đã sẵn sàng để đưa vào Luận văn học thuật.
- **Đủ điều kiện vững chắc để chuyển sang Mục 4.4 (Phân tích Độ nhạy Toàn diện):** Nhờ việc cố định trước các estimands và quy trình kiểm thử khép kín, nghiên cứu có thể tự tin bước sang giai đoạn quét tham số độ nhạy (đối với ngân sách, trần Capping, số lượng alias và ngưỡng nhạy cảm $\epsilon$) mà không lo ngại về lỗi logic nền tảng.
