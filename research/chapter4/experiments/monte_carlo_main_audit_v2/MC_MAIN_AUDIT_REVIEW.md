# BÁO CÁO TỔNG KẾT KIỂM TOÁN ĐỘC LẬP MỤC 4.3 (MC MAIN AUDIT REVIEW)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Tài liệu:** Đánh giá kiểm toán chính thức sau khi rà soát và khắc phục ba vấn đề phương pháp luận.

---

## 1. TỔNG QUAN KẾT QUẢ KIỂM TOÁN

Đợt kiểm toán độc lập đã tiến hành rà soát toàn diện hồ sơ thực thi Monte Carlo Cấp A của Mục 4.3, phát hiện và xử lý chính xác ba vấn đề kỹ thuật và phương pháp luận:

1. **Khắc phục lỗi thu thập kiểm thử:** Giải quyết triệt để sự cố `Ran 0 tests` trong kịch bản kiểm tra cổng của [verify_main.py](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/verify_main.py). Thiết lập runner mới thực thi thực tế toàn bộ 377 bài kiểm thử (bao gồm 10 bài kiểm thử mới của `main_mc`) với tỷ lệ đạt 100%, có nhật ký đối chiếu chi tiết từng bài tại [TEST_EXECUTION_LOG.txt](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main_audit_v2/TEST_EXECUTION_LOG.txt).
2. **Làm rõ môi trường thông tin của kịch bản SPLIT:** Phân định rõ ràng kịch bản phân tách ví trước snapshot ($g - 1 < g < g + 10$) thuộc về **Tình huống A: Tác tử là người khởi tạo đề xuất có thông tin nội bộ (Informed Proposer Sybil)**. Bóc tách định lượng mức độ phụ thuộc: sự chênh lệch phòng thủ giữa QV/Capping và TW phụ thuộc 100% vào sự hiện diện của họ SPLIT; nếu không có SPLIT, tỷ lệ thành công của cả ba cơ chế là ngang ngửa nhau trên 452 thế giới còn lại.
3. **Thống nhất công thức toán học của Quadratic Voting:** Xác định chính xác mã nguồn thực thi căn bậc hai thực độ chính xác cao $VP^{1/2}$ (100 chữ số thập phân, không làm tròn nguyên), đính chính sai lệch ký hiệu $\lfloor\sqrt{VP}\rfloor$ trong tài liệu thiết kế ban đầu.
4. **Hiệu chỉnh sáu kết luận học thuật vượt quá bằng chứng:** Chuyển đổi toàn bộ các nhận định mang tính khái quát hóa quá đà hoặc cảm tính thành các kết luận khách quan, chặt chẽ và có căn cứ định lượng rõ ràng tại [CH4_4_3_REPORT_REVISED.md](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main_audit_v2/CH4_4_3_REPORT_REVISED.md).

---

## 2. TRẢ LỜI MƯỜI CÂU HỎI KẾT LUẬN KIỂM TOÁN

### 1. Đã thực sự chạy bao nhiêu bài kiểm thử?
Đã thực sự thực thi **377 bài kiểm thử** (10 bài mới của `main_mc` và 367 bài của các mô-đun trước đó), toàn bộ đều đạt 100% mà không có bất kỳ lỗi hoặc thất bại nào.

### 2. Mười bài kiểm thử mới có đạt không?
**Đạt 10/10 bài kiểm thử.** Toàn bộ 10 bài kiểm thử đơn vị và tích hợp trong `test_main_mc.py` đều chạy thành công trên môi trường Pytest, kiểm chứng đầy đủ 18 tiêu chí hệ thống (bảo toàn tiền tệ, bảo toàn quyền biểu quyết, tính độc lập trật tự cơ chế và tính toàn vẹn thời gian).

### 3. Kịch bản SPLIT có sử dụng thông tin chưa được phép biết không?
Trong mô hình hiện hành, tác tử ra quyết định chia ví tại $g - 2$ dựa trên lợi ích kỳ vọng của một đề xuất cụ thể được tạo sau đó tại $g + 10$. Đây là thông tin chưa được công bố ra công chúng. Kịch bản này chỉ hợp lệ về mặt lý thuyết khi tác tử được định nghĩa là **Informed Proposer** (người khởi tạo đề xuất có kế hoạch từ trước), không hợp lệ nếu coi tác tử là cử tri bên ngoài phản ứng thụ động.

### 4. Điều kiện nào cho phép tác tử chuẩn bị chia ví trước proposal?
Tác tử chỉ có thể chuẩn bị chia ví trước snapshot nhằm phục vụ một đề xuất cụ thể khi tác tử đó chính là người soạn thảo, người đề xuất (Proposer) hoặc nắm giữ thông tin nội bộ về thời điểm và nội dung đề xuất sắp đưa ra biểu quyết.

### 5. Kết quả so sánh TW, QV và Capping phụ thuộc vào SPLIT đến mức nào?
**Phụ thuộc hoàn toàn (100%).** 
- Trong 257 cơ hội thuộc họ SPLIT: TW có 0 ca bị thao túng, trong khi QV và Capping cùng có 19 ca bị thao túng (7,39%).
- Trong 452 cơ hội còn lại (không có SPLIT): TW có 17 ca, QV có 16 ca, và Capping có 17 ca bị thao túng. Tỷ lệ thành công của cả ba cơ chế trong phân nhóm này là hoàn toàn tương đương nhau (khoảng 3,5% - 3,8%).
- Toàn bộ sự vượt trội về số ca bị thao túng của QV (35 so với 17) và Capping (36 so với 17) trên tổng thể đều bắt nguồn từ họ tấn công SPLIT.

### 6. Công thức QV nào thực sự được thực thi?
Mã nguồn thực thi **căn bậc hai thực liên tục với độ chính xác cao**: $W(VP) = VP^{1/2}$ (sử dụng `Decimal.sqrt()` với 100 chữ số thập phân trong [qv_mechanism.py](file:///d:/BTL_Blockchain/chapter4/mechanisms/quadratic_voting/qv_mechanism.py) và thuật toán `radical_sign` chính xác 320 chữ số thập phân). Hoàn toàn không có phép làm tròn xuống số nguyên.

### 7. Có cần chạy lại Monte Carlo không?
**Không cần chạy lại mô phỏng.** Bộ dữ liệu 1.200 thế giới và 3.200 lượt kết quả trong `MC_MAIN_RESULTS.csv` là hoàn toàn chính xác về mặt số học, logic thời gian và quy tắc bảo toàn dưới kịch bản đã khai báo. Vấn đề chỉ nằm ở việc làm rõ điều kiện thông tin của SPLIT, đính chính ký hiệu công thức QV trong tài liệu và điều chỉnh cách diễn giải các kết luận.

### 8. Những kết luận nào phải chỉnh?
Đã chỉnh sửa 6 nhóm kết luận:
1. Không khẳng định QV/Capping dễ bị thao túng hơn gấp đôi một cách tổng quát; chỉ rõ điều này phụ thuộc vào kịch bản chia ví trước snapshot của người đề xuất (Informed Proposer).
2. Không tuyên bố Token-Weighted miễn nhiễm mọi dạng Sybil; chỉ khẳng định tính bất biến về tổng trọng số tuyến tính trước hành vi chia nhỏ ví.
3. Không suy diễn kết quả mô phỏng thành lỗ hổng thực tế tại Decentraland DAO.
4. Không coi mối quan hệ giữa Gini thấp và tỷ lệ thao túng cao là quan hệ nhân quả.
5. Không dùng 4 trường hợp hối lộ thành công để khái quát hóa rằng cơ chế bất lực trước hối lộ.
6. Không so sánh chi phí trung bình gộp trên các tập ca thành công có thành phần khác nhau.

### 9. Các số liệu gốc có còn hợp lệ trong phạm vi đã khai báo không?
**Hợp lệ 100%.** Tất cả các con số đếm, tỷ lệ phần trăm, khoảng tin cậy Wilson và chênh lệch ghép cặp Bootstrap đều được tái xác minh trùng khớp từng con số từ dữ liệu gốc.

### 10. Đã đủ điều kiện chuyển sang 4.4. Phân tích độ nhạy chưa?
**Đã hoàn toàn đủ điều kiện.** Việc kiểm toán đã làm sáng tỏ ranh giới giá trị của mô hình, giúp thiết lập mục tiêu trọng tâm cho Mục 4.4: kiểm tra độ nhạy của tương quan phòng thủ khi thay đổi tỷ trọng kịch bản SPLIT, thay đổi mức trần Capping, số lượng ví alias và ngân sách của tác tử.
