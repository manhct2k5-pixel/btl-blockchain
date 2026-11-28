# TỔNG HỢP VÀ XẾP HẠNG ĐỘ NHẠY CỦA CÁC YẾU TỐ (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Tổng hợp toàn diện kết quả phân tích độ nhạy Mục 4.4, xếp hạng các yếu tố theo mức độ tác động và xác lập các kết luận vững chắc.

---

## 1. BẢNG XẾP HẠNG MỨC ĐỘ NHẠY CẢM CỦA CÁC YẾU TỐ KHẢO SÁT

Nghiên cứu đánh giá và xếp hạng 5 nhóm yếu tố dựa trên mức độ tác động của chúng đối với:
1. Thứ tự an toàn tương đối giữa các cơ chế phòng thủ.
2. Biên độ thay đổi tỷ lệ thao túng thành công ($R_m$).
3. Không gian các cơ hội tấn công khả thi cấu trúc ($n_{\text{elig}}$).

| Thứ hạng | Yếu tố khảo sát | Loại phân tích | Miền biến thiên | Mức độ tác động lên kết luận so sánh cơ chế | Cơ chế nhạy cảm nhất | Cơ chế ổn định nhất | Tóm tắt phát hiện khoa học |
|:---:|---|---|---|:---:|:---:|:---:|---|
| **1** | **Điều kiện tiếp cận thông tin đề xuất** ($\mathcal{I}_{\text{split}}$) | Loại B (Tái mô phỏng) | `INFORMED_PROPOSER` vs `UNINFORMED_VOTER` vs `BLOCKED` | **CỰC KỲ CAO** (Làm đảo lộn hoàn toàn kết luận xếp hạng) | Quadratic Voting & Capping | Token-Weighted | Khi bỏ quyền biết trước đề xuất, toàn bộ 19 ca chênh lệch biến mất; ba cơ chế trở nên tương đương tuyệt đối ($\approx 3,6\%$). |
| **2** | **Số lượng ví phụ chia nhỏ** ($k$) | Loại B (Tái mô phỏng) | $k \in \{1, 2, 4, 8\}$ | **RẤT CAO** (Khuếch đại phi tuyến tính quyền lực tấn công) | Quadratic Voting | Token-Weighted (Bất biến) | TW bất biến tuyệt đối ở mức 0 ca. QV tăng tiến liên tục theo $\sqrt{k}$ (0 $\to$ 10 $\to$ 19 $\to$ 29 ca). Capping bão hòa ở $k=4$ (19 ca). |
| **3** | **Mức trần quyền biểu quyết** ($\text{cap}$) | Loại B (Tái mô phỏng) | $25k \to 200k$ VP | **CAO** (Thay đổi mạnh mẽ nội bộ cơ chế Capping) | Capping | Token-Weighted & QV (Không đổi) | Nghịch lý hạ trần: Hạ trần xuống $25k$ làm số ca thất thủ tăng hơn gấp đôi (từ 36 lên 75 ca) do san phẳng cử tri trung thực. |
| **4** | **Tỷ trọng kịch bản SPLIT** ($p$) | Loại A (Tái trọng số) | $p \in [0, 1]$ | **TRUNG BÌNH - CAO** (Quyết định khoảng cách chênh lệch) | Cả ba cơ chế | Không có | Tại $p = 0\%$, ba cơ chế tương đương. Điểm cắt giải tích xuất hiện tại $p^* \approx 2,91\%$. Khi $p \ge 20\%$, TW an toàn hơn rõ rệt. |
| **5** | **Ngân sách tấn công** ($\beta_{\text{budget}}$) | Loại B (Tái mô phỏng) | $0.5\times \to 2.0\times$ | **THẤP** (Không làm đổi thứ bậc cơ chế) | BRIBE_E (Khả thi) | SWITCH & SPLIT | Tăng ngân sách mở rộng số cơ hội khả thi (+11,4%), nhưng tỷ lệ thành công chuẩn hóa trên tập đủ điều kiện gần như nằm ngang. |

---

## 2. BẢNG ĐỐI CHIẾU CÁC KẾT LUẬN CỦA MỤC 4.3 VÀ TÍNH ỔN ĐỊNH TẠI MỤC 4.4

| Tuyên bố kết luận tại Mục 4.3 | Tình trạng kiểm chứng tại Mục 4.4 | Mức độ ổn định | Điều kiện biên và giới hạn hiệu lực xác lập bởi Mục 4.4 |
|---|---|:---:|---|
| **1. "Token-Weighted an toàn hơn Quadratic Voting gấp hai lần"** | **Chỉ đúng trong điều kiện biên hẹp** | **KÉM ỔN ĐỊNH** | Kết luận này **chỉ đúng** khi tồn tại kịch bản phân tách ví Sybil với tỷ trọng $p \ge 20\%$ và kẻ tấn công có thông tin nội bộ trước snapshot (Informed Proposer). Nếu kẻ tấn công là cử tri thông thường hoặc $p = 0\%$, hai cơ chế tương đương nhau. |
| **2. "Token-Weighted miễn nhiễm hoàn toàn với hành vi phân tách ví"** | **Được kiểm chứng đúng tuyệt đối** | **VỮNG CHẮC TUYỆT ĐỐI** | Tính tuyến tính của TW triệt tiêu mọi lợi ích của việc chia ví ở mọi cấu hình $k \in \{1, 2, 4, 8\}$ (luôn đạt 0 ca thành công). |
| **3. "Quadratic Voting tạo đòn bẩy quyền lực cho kẻ tấn công chia ví"** | **Được kiểm chứng đúng và lượng hóa chính xác** | **VỮNG CHẮC** | Trọng số có hiệu lực tăng trưởng theo đúng hàm $\sqrt{k}$. Số ca thành công tăng liên tục từ 0 ($k=1$) lên 29 ($k=8$). |
| **4. "Capping là cơ chế phòng thủ hiệu quả trước cá voi"** | **Được kiểm chứng có điều kiện** | **CÓ ĐIỀU KIỆN** | Capping chỉ hiệu quả khi cá voi không chia ví ($k=1$). Nếu cá voi có khả năng chia từ 2 ví trở lên, cơ chế Capping bị vô hiệu hóa nhanh chóng. |
| **5. "Hạ thấp mức trần Capping giúp quản trị bình đẳng và an toàn hơn"** | **BỊ BÁC BỎ HOÀN TOÀN** | **NGHỊCH LÝ ĐẢO CHIỀU** | Hạ trần xuống $25k$ VP khiến hệ thống dễ bị thao túng nhất (75 ca thành công) do vô hiệu hóa khả năng tự vệ của các cử tri lớn trung thực trước Sybil. |
| **6. "Chi phí tấn công quyết định năng lực phòng thủ của cơ chế"** | **Được chuẩn hóa lại** | **ỔN ĐỊNH TƯƠNG ĐỐI** | Ngân sách chỉ đóng vai trò bộ lọc thanh khoản ban đầu, không thay đổi tỷ lệ phòng thủ tương đối giữa ba cơ chế. |

---

## 3. Ý NGHĨA KHOA HỌC VÀ KHUYẾN NGHỊ THIẾT KẾ CHO DECENTRALAND DAO

1. **Quadratic Voting không thể triển khai đơn lẻ:**
   Quadratic Voting chỉ phát huy tính ưu việt trong các môi trường có giải pháp ràng buộc danh tính số mạnh (Proof of Humanity, Soulbound Tokens). Nếu triển khai QV trên mạng lưới mở không có định danh như Decentraland, rủi ro bị thao túng qua chia ví Sybil là cực kỳ lớn.
2. **Cân nhắc cẩn trọng khi áp dụng Capping:**
   Việc đặt trần Capping thấp mà không có công cụ phát hiện ví liên kết sẽ phản tác dụng, biến cơ chế phòng thủ thành công cụ trợ lực cho kẻ tấn công Sybil.
3. **Giá trị phòng thủ nội tại của Token-Weighted:**
   Mặc dù bị chỉ trích là thiếu dân chủ và tập trung quyền lực cho cá voi, Token-Weighted sở hữu một đặc tính phòng vệ toán học vô cùng vững chắc: Miễn nhiễm hoàn toàn trước các đòn tấn công Sybil chia nhỏ ví.
