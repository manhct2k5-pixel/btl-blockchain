# GIỚI HẠN PHƯƠNG PHÁP LUẬN CỦA PHÂN TÍCH ĐỘ NHẠY (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Công bố minh bạch các giả định giới hạn, điều kiện biên và ranh giới diễn giải của các kết quả phân tích độ nhạy.

---

## 1. TÍNH CHẤT PHỤ THUỘC MÔ HÌNH VÀ KHÔNG SUY DIỄN THỰC CHỨNG

1. **Kết quả có điều kiện mô hình (Model-Conditional Results):**
   Mọi phát hiện về tỷ lệ thao túng thành công và chênh lệch phòng thủ giữa Token-Weighted, Quadratic Voting, Capping và Vote-Escrow đều là kết quả suy diễn logic từ các luật hành vi và phân phối tham số giả định được khai báo trong hợp đồng thí nghiệm. Nghiên cứu **tuyệt đối không tuyên bố** rằng các tỷ lệ này phản ánh xác suất hay tần suất xảy ra các vụ thao túng ngoài đời thực tại Decentraland DAO.
2. **Không đồng nhất độ nhạy mô phỏng với biến động rủi ro thực tế:**
   Việc một tham số (như tỷ trọng kịch bản SPLIT hay mức trần Capping) tạo ra sự thay đổi mạnh về kết quả trong mô hình ABM chỉ chứng minh tính nhạy cảm về mặt cấu trúc toán học của mô hình, không đồng nghĩa với việc rủi ro quản trị thực tế của Decentraland DAO sẽ biến thiên tương ứng.

---

## 2. HỆ ĐƠN VỊ TIỀN TỆ TỔNG HỢP VÀ THỎA DỤNG TRỪU TƯỢNG

1. **Tiền tệ tổng hợp (`TEST_COIN`):**
   Chi phí tấn công, tiền bảo chứng hối lộ và số dư ngân sách được đo lường hoàn toàn bằng đồng tiền quy ước `TEST_COIN`. Mô hình không phản ánh các biến động kinh tế vĩ mô, biến động tỷ giá hối đoái của token MANA/USD, độ trượt giá thanh khoản (slippage) trên các sàn giao dịch phi tập trung (DEX), hay chi phí phí gas Ethereum/Polygon biến động theo tắc nghẽn mạng lưới.
2. **Đơn vị thỏa dụng cá nhân ($\chi_i$):**
   Quyết định biểu quyết và động cơ tấn công được điều khiển bởi hàm thỏa dụng Von Neumann - Morgenstern trừu tượng với đơn vị cá nhân riêng biệt cho từng tác tử (`CHI_attacker`, `CHI_voter`). Việc chuyển đổi từ tiền sang thỏa dụng thông qua tham số ngoại sinh `money_to_utility` là một xấp xỉ tuyến tính phục vụ kiểm thử logic hành vi, chưa được hiệu chỉnh theo hàm thỏa dụng thực tế của cử tri Web3.

---

## 3. GIẢ ĐỊNH VỀ ĐIỀU KIỆN TIẾP CẬN THÔNG TIN NỘI BỘ (INFORMED PROPOSER)

1. **Tính lý tưởng hóa của kịch bản SPLIT:**
   Trong kịch bản Informed Proposer, tác tử được giả định có thông tin hoàn hảo và tất định về đề xuất tương lai (mục tiêu chấp thuận, lựa chọn đồng thuận) trước thời điểm snapshot ($t = g - 1$). Trong thực tế quản trị DAO, người đề xuất đối mặt với sự bất định lớn từ các vòng thảo luận cộng đồng trên Discourse Forum (Pre-proposal Poll), các phản hồi chỉnh sửa đề xuất, và thời điểm chốt block snapshot có thể bị biến động ngẫu nhiên trên blockchain.
2. **Không mô hình hóa chi phí vận hành ví Sybil phức tạp:**
   Việc phân tách ví được mô hình hóa theo dạng phân bổ số dư tức thời. Mô hình chưa tính đến các chi phí thực tế như phí giao dịch chuyển token qua nhiều bước, rủi ro liên kết địa chỉ ví trên chuỗi (On-chain Cluster Analysis) và công sức vận hành hạ tầng ký giao dịch tự động.

---

## 4. ĐỘ BẤT ĐỊNH THỐNG KÊ DO MẪU SỐ HIẾM GẶP

1. **Cỡ mẫu các sự kiện thao túng thành công:**
   Trong tổng số 709 thế giới đủ điều kiện, số ca thành công trong nhóm SPLIT là 19 ca (chiếm 7,39%). Do các biến cố thành công là hiện tượng hiếm gặp trong không gian mẫu hữu hạn, các ước lượng điểm (chẳng hạn như điểm chuyển thứ tự giải tích $p^* \approx 2,91\%$) đi kèm với khoảng tin cậy Bootstrap tương đối rộng ($[-12,1\%; +15,3\%]$).
2. **Tính chất bảo thủ trong diễn giải:**
   Do khoảng tin cậy bao trùm cả giá trị $0\%$, nghiên cứu không khẳng định một cách võ đoán rằng $p^* = 2,91\%$ là một "ngưỡng tới hạn thực tế", mà chỉ coi đây là một minh họa toán học về sự nhạy cảm cao của cơ chế Quadratic Voting trước đòn tấn công Sybil.

---

## 5. RANH GIỚI PHẠM VI GIỮA MAIN VÀ VOTE-ESCROW

1. **Tính bất khả so sánh trực tiếp:**
   Quần thể Vote-Escrow (VE) được khởi tạo với số dư MANA và lịch trình khóa thời gian độc lập với nhóm MAIN. Do cấu trúc tài sản gốc khác nhau, kết quả của VE không thể đưa vào bảng xếp hạng đối đầu trực tiếp cùng với Token-Weighted, QV và Capping.
2. **Phạm vi áp dụng của Vote-Escrow:**
   Phân tích VE trong nghiên cứu này mang tính chất phân tích độ nhạy độc lập về tác động của thời hạn khóa và tỷ lệ khóa, phục vụ việc đánh giá nguyên lý cơ chế thay vì so sánh cạnh tranh trực tiếp.
