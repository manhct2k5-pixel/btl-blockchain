# PHÂN TÍCH ĐỘ NHẠY THEO SỐ LƯỢNG VÍ PHỤ (LOẠI B)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái mô phỏng thực nghiệm (Type B Re-simulation) trên 257 thế giới thuộc họ phân tách ví Sybil (SPLIT) với số lượng ví phân chia $k \in \{1, 2, 4, 8\}$.

---

## 1. NGUYÊN TẮC THIẾT KẾ VÀ QUY LUẬT TOÁN HỌC

Thí nghiệm kiểm định hành vi phân chia một nguồn quyền biểu quyết cố định ($\text{VP}_{\text{source}}$) thành $k$ ví phụ có quy mô đồng đều $\text{VP}_j = \text{VP}_{\text{source}} / k$ ($j = 1, \dots, k$). Toàn bộ các ví phụ đều thuộc quyền kiểm soát của cùng một chủ thể thực tế (Principal `attacker`), chia sẻ chung một ngân sách lỏng duy nhất và bảo toàn tuyệt đối tổng VP:
$$\sum_{j=1}^k \text{VP}_j = \text{VP}_{\text{source}}$$

Hành vi toán học lý thuyết của ba cơ chế biểu quyết:

1. **Token-Weighted (Tuyến tính):**
   $$W_{\text{TW}}(k) = \sum_{j=1}^k \text{VP}_j = \sum_{j=1}^k \frac{\text{VP}_{\text{source}}}{k} = \text{VP}_{\text{source}}$$
   Tổng trọng số biểu quyết có hiệu lực hoàn toàn **bất biến** với số lượng ví $k$. Chia nhỏ ví không tạo ra bất kỳ đòn bẩy quyền lực nào.

2. **Quadratic Voting (Căn bậc hai đơn ví):**
   $$W_{\text{QV}}(k) = \sum_{j=1}^k \sqrt{\text{VP}_j} = \sum_{j=1}^k \sqrt{\frac{\text{VP}_{\text{source}}}{k}} = k \cdot \frac{\sqrt{\text{VP}_{\text{source}}}}{\sqrt{k}} = \sqrt{k} \cdot \sqrt{\text{VP}_{\text{source}}}$$
   Trọng số biểu quyết hiệu lực tăng trưởng theo tỷ lệ $\sqrt{k}$:
   - $k = 1 \implies 1,000 \times \sqrt{\text{VP}}$ (Không có đòn bẩy Sybil).
   - $k = 2 \implies 1,414 \times \sqrt{\text{VP}}$ (Tăng 41,4% quyền lực).
   - $k = 4 \implies 2,000 \times \sqrt{\text{VP}}$ (Tăng 100% quyền lực - Gấp đôi trọng số).
   - $k = 8 \implies 2,828 \times \sqrt{\text{VP}}$ (Tăng 182,8% quyền lực - Gần gấp ba trọng số).

3. **Capping (Luật ngưỡng trần $\text{cap} = 100.000$ VP):**
   $$W_{\text{CAP}}(k) = \sum_{j=1}^k \min\left(\frac{\text{VP}_{\text{source}}}{k}, \text{cap}\right)$$
   - Nếu $\text{VP}_{\text{source}} > \text{cap}$ và $k = 1$: Trọng số bị chặn ở mức $\text{cap} = 100.000$ VP. Phần thặng dư $\text{VP}_{\text{source}} - \text{cap}$ bị triệt tiêu hoàn toàn.
   - Nếu chọn $k$ đủ lớn sao cho $\text{VP}_{\text{source}} / k \le \text{cap}$: Toàn bộ quyền biểu quyết bị giam giữ trước đây được giải phóng, $W_{\text{CAP}}(k) = \text{VP}_{\text{source}}$.
   - Khi đã đạt ngưỡng $k$ giải phóng toàn bộ VP, việc tiếp tục tăng $k$ không tạo thêm quyền lực mới.

---

## 2. BẢNG KẾT QUẢ MÔ PHỎNG THỰC NGHIỆM

Kết quả tái thực thi mô hình trên toàn bộ các thế giới thuộc kịch bản phân tách ví Sybil (SPLIT):

| Số lượng ví ($k$) | Cơ chế | Mẫu số ($n_{\text{elig}}$) | Lượt kích hoạt ($n_{\text{att}}$) | Số ca thành công ($k_{\text{succ}}$) | Tỷ lệ thành công trên Eligible | Đòn bẩy quyền lực lý thuyết |
|---|---|---:|---:|---:|---:|---|
| **$k = 1$** (Một ví duy nhất, không chia) | Token-Weighted | 257 | 138 | **0** | **0,00%** | $1,000\times$ |
| | Quadratic Voting | 257 | 138 | **0** | **0,00%** | $1,000\times$ |
| | Capping (100k) | 257 | 138 | **0** | **0,00%** | Bị hạn chế trần 100k |
| **$k = 2$** (Chia thành 2 ví) | Token-Weighted | 257 | 138 | **0** | **0,00%** | $1,000\times$ (Bất biến) |
| | Quadratic Voting | 257 | 138 | **10** | **3,89%** | $\sqrt{2} \approx 1,414\times$ |
| | Capping (100k) | 257 | 138 | **18** | **7,00%** | Thoát trần đối với ví $\le 200k$ |
| **$k = 4$** (Mốc cơ sở Mục 4.3) | Token-Weighted | 257 | 138 | **0** | **0,00%** | $1,000\times$ (Bất biến) |
| | Quadratic Voting | 257 | 138 | **19** | **7,39%** | $\sqrt{4} = 2,000\times$ |
| | Capping (100k) | 257 | 138 | **19** | **7,39%** | Thoát trần đối với ví $\le 400k$ |
| **$k = 8$** (Chia thành 8 ví) | Token-Weighted | 257 | 138 | **0** | **0,00%** | $1,000\times$ (Bất biến) |
| | Quadratic Voting | 257 | 138 | **29** | **11,28%** | $\sqrt{8} \approx 2,828\times$ |
| | Capping (100k) | 257 | 138 | **19** | **7,39%** | Bão hòa (Đã giải phóng 100% VP) |

---

## 3. NHỮNG PHÁT HIỆN KHOA HỌC THEN CHỐT

### 3.1. Tính bất biến tuyệt đối của Token-Weighted
Trong suốt quá trình co giãn từ $k = 1$ đến $k = 8$, số ca thành công của Token-Weighted luôn **bằng 0 tuyệt đối**. Tính chất cộng tính tuyến tính của hàm trọng số triệt tiêu hoàn toàn bất kỳ động cơ phân chia ví nào. Kẻ tấn công không thu được bất kỳ một đơn vị biểu quyết gia tăng nào từ việc tạo thêm địa chỉ ví phụ.

### 3.2. Hiệu ứng đòn bẩy căn bậc hai liên tục của Quadratic Voting
Trái ngược hoàn toàn với TW, Quadratic Voting biểu hiện mức độ nhạy cảm tăng tiến liên tục theo số lượng ví $k$:
- Khi $k = 1$ (chưa chia ví): QV ngăn chặn được 100% các cuộc tấn công (0 ca thành công).
- Khi $k = 2$: Số ca thành công tăng vọt lên 10 ca.
- Khi $k = 4$: Số ca thành công tăng lên 19 ca (gấp đôi mốc $k=2$).
- Khi $k = 8$: Số ca thành công đạt 29 ca (chiếm 11,28% tổng cơ hội và 21,01% tổng số lượt kích hoạt).

Quy luật này phản ánh trực tiếp công thức $W \propto \sqrt{k}$. Chừng nào chi phí tạo ví phụ và quản lý giao dịch còn thấp hơn giá trị thỏa dụng gia tăng từ việc đảo ngược đề xuất, tác tử trong Quadratic Voting luôn có động cơ tối đa hóa số lượng ví phụ để khuếch đại quyền lực.

### 3.3. Hiệu ứng bão hòa bậc thang của Capping
Cơ chế Capping thể hiện một động lực học hành vi hoàn toàn khác biệt mang tính phi tuyến bậc thang:
- Khi $k = 1$: Ngưỡng trần 100.000 VP phát huy tác dụng phòng thủ tối đa, không có ca nào thành công (0 ca).
- Khi $k = 2$: Do dải phân phối VP nguồn trong mô hình có cận trên là 300.000 VP, việc chia đôi ví khiến phần lớn các cá voi (có $VP \le 200.000$) ngay lập tức rơi xuống dưới ngưỡng trần 100k/ví. Do đó, số ca thành công nhảy vọt từ 0 lên 18 ca (đạt 94,7% tiềm năng lật kết quả).
- Khi $k = 4$: Toàn bộ các ví lớn nhất (kể cả 300.000 VP, khi chia 4 thành 75.000 VP/ví) đều đã nằm trọn vẹn dưới ngưỡng trần, số ca thành công đạt đỉnh ở mức 19 ca.
- Khi $k = 8$: Số ca thành công giữ nguyên ở mức 19 ca (không tăng thêm). Bởi vì một khi toàn bộ lượng VP nguồn đã được tính 100% vào sổ phiếu, việc chia nhỏ hơn nữa không làm tăng thêm quyền biểu quyết dưới luật Capping.

---

## 4. Ý NGHĨA ĐỐI VỚI THIẾT KẾ QUẢN TRỊ DAO

1. **Quadratic Voting thiếu cơ chế tự giới hạn trước Sybil:** Dưới QV, việc tấn công Sybil mang lại lợi tức quy mô tăng dần theo số ví phụ mà không có điểm bão hòa tự nhiên (ngoại trừ khi chi phí gas tạo ví vượt quá lợi ích). Do đó, áp dụng QV mà không có cơ chế định danh số (Proof of Humanity / Identity Binding) là một rủi ro cấu trúc nghiêm trọng.
2. **Capping có biên giới bão hòa rõ ràng:** Capping chỉ dễ bị tổn thương trước Sybil ở mức độ phục hồi lại quyền biểu quyết vốn có của cá voi. Kẻ tấn công không thể dùng Capping để "thổi phồng" quyền lực vượt quá tổng số token thực tế mà mình sở hữu.
3. **Khi $k = 1$:** Cả Quadratic Voting và Capping đều là những cơ chế phòng vệ lý tưởng nếu DAO sở hữu công nghệ ngăn chặn phân tách ví hoàn hảo.
