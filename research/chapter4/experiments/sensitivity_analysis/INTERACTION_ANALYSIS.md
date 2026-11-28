# PHÂN TÍCH TƯƠNG TÁC GIỮA SỐ LƯỢNG VÍ PHỤ VÀ MỨC TRẦN CAPPING

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái mô phỏng thực nghiệm (Type B Re-simulation) trên ma trận $4 \times 4$ gồm 16 cấu hình tổ hợp giữa số lượng ví phụ ($k \in \{1, 2, 4, 8\}$) và mức trần Capping ($\text{cap} \in \{25k, 50k, 100k, 200k\}$ VP).

---

## 1. NỀN TẢNG LÝ THUYẾT VÀ QUY LUẬT TOÁN HỌC

Trong cơ chế Capping, một cá voi sở hữu lượng quyền biểu quyết nguồn $V$ khi phân chia thành $k$ ví phụ sẽ đạt được tổng quyền lực có hiệu lực:
$$W(k, \text{cap}) = \sum_{j=1}^k \min\left(\frac{V}{k}, \text{cap}\right) = k \cdot \min\left(\frac{V}{k}, \text{cap}\right)$$

Hai trạng thái cấu trúc của quyền biểu quyết kẻ tấn công:
1. **Trạng thái bị giới hạn một phần ($V/k > \text{cap}$):** Khi số lượng ví chưa đủ lớn, mỗi ví vẫn vượt trần. Tổng quyền lực của kẻ tấn công bị chặn ở mức $W = k \cdot \text{cap} < V$.
2. **Trạng thái giải phóng toàn bộ quyền lực ($V/k \le \text{cap}$):** Khi số lượng ví đạt hoặc vượt ngưỡng tối thiểu:
   $$k^* = \left\lceil \frac{V}{\text{cap}} \right\rceil$$
   Mỗi ví phụ đều có số dư nằm dưới mức trần, do đó $W = k \cdot (V/k) = V$. Kẻ tấn công thu hồi được 100% quyền biểu quyết tự nhiên của mình.

### Tác động hai chiều lên cán cân quyền lực:
- **Phía kẻ tấn công:** Tăng $k$ giúp phân tán token để hạ thấp số dư từng ví xuống dưới mức trần.
- **Phía cử tri trung thực:** Cử tri trung thực không phân tách ví ($k = 1$). Nếu mức trần Capping bị hạ thấp, quyền lực phòng thủ của các cá voi trung thực sẽ bị suy giảm từ $V_{\text{honest}}$ xuống còn $\min(V_{\text{honest}}, \text{cap})$.

Do đó, sự tương tác giữa $k$ và $\text{cap}$ tạo ra một bài toán cân bằng chiến lược gay cấn trong thiết kế cơ chế.

---

## 2. MA TRẬN KẾT QUẢ TƯƠNG TÁC THỰC NGHIỆM

Bảng số ca bị thao túng thành công trên 257 thế giới thuộc họ SPLIT dưới 16 tổ hợp $(k, \text{cap})$:

| Số ví phụ ($k$) \ Ngưỡng trần (`cap_vp`) | **$25.000$ VP** | **$50.000$ VP** | **$100.000$ VP** (Cơ sở 4.3) | **$200.000$ VP** |
|---|:---:|:---:|:---:|:---:|
| **$k = 1$** (Một ví duy nhất) | **0 ca** (0,0%) | **0 ca** (0,0%) | **0 ca** (0,0%) | **0 ca** (0,0%) |
| **$k = 2$** (Chia thành 2 ví) | **14 ca** (5,4%) | **18 ca** (7,0%) | **18 ca** (7,0%) | **2 ca** (0,8%) |
| **$k = 4$** (Chia thành 4 ví) | **52 ca** (20,2%) | **40 ca** (15,6%) | **19 ca** (7,4%) | **4 ca** (1,6%) |
| **$k = 8$** (Chia thành 8 ví) | **52 ca** (20,2%) | **40 ca** (15,6%) | **19 ca** (7,4%) | **4 ca** (1,6%) |

---

## 3. PHÂN TÍCH QUY LUẬT TƯƠNG TÁC SÂU SẮC

### 3.1. Dòng $k = 1$: Năng lực phòng thủ hoàn hảo khi không có Sybil
Khi $k = 1$ (kẻ tấn công chỉ dùng một ví duy nhất), cơ chế Capping đạt **tỷ lệ thành công bằng 0 tuyệt đối** ở mọi mức trần từ $25k$ đến $200k$. Điều này khẳng định: Nếu một DAO có khả năng ngăn chặn hoàn toàn việc phân tách ví (nhờ công nghệ định danh Proof of Humanity), Capping là một cơ chế phòng vệ có hiệu quả cao trước cá voi đơn lẻ.

### 3.2. Cột $\text{cap} = 25.000$ VP: Rủi ro khi trần bị hạ quá thấp
Ở mức trần $25.000$ VP:
- Tại $k = 1$: 0 ca thành công.
- Tại $k = 2$: 14 ca thành công (tác tử có tối đa $2 \times 25k = 50k$ VP).
- Tại $k = 4$: Số ca thành công **nhảy vọt lên 52 ca** (20,2%).
- Tại $k = 8$: Giữ nguyên ở mức 52 ca.
**Giải thích:** Khi mức trần là $25k$, cử tri trung thực lớn nhất cũng chỉ có $25k$ VP. Kẻ tấn công chỉ cần chia thành 4 ví là đã sở hữu $4 \times 25k = 100k$ VP, áp đảo hoàn toàn các cử tri trung thực đã bị trần $25k$ kiềm chế.

### 3.3. Cột $\text{cap} = 200.000$ VP: Năng lực kháng cự Sybil ở mức trần cao
Ở mức trần $200.000$ VP:
- Tại $k = 1$: 0 ca.
- Tại $k = 2$: 2 ca.
- Tại $k = 4$: 4 ca.
- Tại $k = 8$: 4 ca.
**Giải thích:** Ở mức trần $200k$, các cử tri trung thực giữ trọn vẹn số dư tự nhiên của họ (hầu hết $<200k$). Ngay cả khi kẻ tấn công chia thành 4 hay 8 ví để gom đủ $250k - 300k$ VP, họ cũng chỉ đạt được quyền lực tương đương với Token-Weighted thông thường chứ không được hưởng lợi từ việc đối phương bị trần cắt giảm.

### 3.4. Điểm bão hòa theo cột (Column Saturation)
Quan sát các cột, số ca thành công đạt trạng thái bão hòa tuyệt đối ngay khi $k$ đủ lớn để đưa các phân đoạn của cá voi xuống dưới trần:
- Tại $\text{cap} = 100k$: Bão hòa tại $k = 4$ (19 ca ở cả $k=4$ và $k=8$).
- Tại $\text{cap} = 50k$: Bão hòa tại $k = 4$ (40 ca ở cả $k=4$ và $k=8$).
- Tại $\text{cap} = 25k$: Bão hòa tại $k = 4$ (52 ca ở cả $k=4$ và $k=8$).
- Tại $\text{cap} = 200k$: Bão hòa tại $k = 4$ (4 ca ở cả $k=4$ và $k=8$).

---

## 4. KẾT LUẬN CHO THIẾT KẾ QUẢN TRỊ DAO

1. **Hiệu ứng đòn bẩy nghịch:** Đặt mức trần Capping càng thấp thì đòn bẩy quyền lực tương đối của hành vi tạo ví phụ Sybil càng lớn.
2. **Quy tắc điều phối chính sách:**
   - Nếu DAO **chưa có cơ chế định danh số** hiệu quả: Không nên đặt mức trần Capping quá thấp (nên đặt ở vùng trần cao như $200k$ VP hoặc duy trì Token-Weighted để tránh mở đường cho Sybil).
   - Nếu DAO **đã có định danh số chống Sybil mạnh mẽ** ($k = 1$ được bảo đảm): Có thể tự tin hạ mức trần xuống $50k$ hoặc $25k$ để hạn chế tối đa sự chi phối của các nhóm cá voi độc quyền.
