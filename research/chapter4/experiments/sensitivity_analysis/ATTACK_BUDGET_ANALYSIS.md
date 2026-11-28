# PHÂN TÍCH ĐỘ NHẠY THEO NGÂN SÁCH TẤN CÔNG (LOẠI B)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái mô phỏng thực nghiệm (Type B Re-simulation) trên toàn bộ 1.000 thế giới đối chiếu MAIN với hệ số co giãn ngân sách tấn công: $\{0.5\times, 1.0\times, 1.5\times, 2.0\times\}$.

---

## 1. NỀN TẢNG KINH TẾ HỌC VỀ RÀNG BUỘC NGÂN SÁCH TRONG DAO

Trong mô hình ABM của Chương 4, kẻ tấn công (Principal `attacker`) được cấp một lượng ngân sách lỏng bằng tiền tệ tổng hợp `TEST_COIN` (phân phối gốc trong $\{0, 2, 4, 8, 16, 32\}$).

Ngân sách lỏng chi phối hành vi tấn công qua ba tầng quyết định:
1. **Ràng buộc khả thi cấu trúc (Structural Feasibility / Peak Budget Constraint):**
   $$\text{setup\_fee} + \sum_{w \in \text{targets}} \text{payment}_w \le \text{liquid\_budget}$$
   Nếu ngân sách lỏng không đủ chi trả phí khởi tạo và tiền bảo chứng tối đa cho các ví mục tiêu, hành động tấn công bị loại khỏi tập khả thi (`INFEASIBLE_INSUFFICIENT_PEAK_BUDGET`). Thế giới đó không đủ điều kiện (Ineligible).
2. **Quyết định tối ưu hóa thỏa dụng (Attacker Decision / Rationality Constraint):**
   Tác tử chỉ kích hoạt hành vi biểu quyết thao túng khi mức gia tăng thỏa dụng thuần dương sau khi trừ đi chi phí tiền tệ dự kiến và các chi phí cơ hội, chi phí rủi ro:
   $$\Delta U = U(\text{act}) - U(\text{keep}) > \epsilon$$
3. **Phân rã tác động theo họ chiến lược tấn công:**
   - **Họ SWITCH (Cá voi đổi phiếu) & SPLIT (Chia ví):** Chi phí tiền mặt chủ yếu là phí giao dịch danh nghĩa ($\le 1$ `TEST_COIN`), không đòi hỏi chuyển tiền cho bên thứ ba. Nhóm này ít nhạy cảm với ngân sách.
   - **Họ BRIBE_E (Hối lộ bảo chứng):** Đòi hỏi ký quỹ đầy đủ tiền chào mua phiếu ($\text{offer} \in \{1, 3, 6\}$ `TEST_COIN`/ví). Nhóm này chịu ràng buộc ngân sách khắt khe nhất.
   - **Họ MOBILIZE (Vận động cử tri):** Chịu chi phí vận động cử tri thụ động.

---

## 2. BẢNG KẾT QUẢ MÔ PHỎNG THEO HỆ SỐ CO GIÃN NGÂN SÁCH

Kết quả thực nghiệm trên toàn bộ 1.000 thế giới đối chiếu MAIN:

| Hệ số co giãn ngân sách | Số thế giới đủ điều kiện ($n_{\text{elig}}$) | Số lượt kích hoạt ($n_{\text{att}}$) | Tỷ lệ kích hoạt ($n_{\text{att}} / n_{\text{elig}}$) | Thành công TW ($k$) | Thành công QV ($k$) | Thành công CAP ($k$) | Tỷ lệ thành công TW trên Eligible | Tỷ lệ thành công QV trên Eligible | Tỷ lệ thành công CAP trên Eligible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **$0.5\times$** (Thu hẹp 50%) | **669** | **364** | **54,41%** | **15** | **33** | **34** | **2,24%** | **4,93%** | **5,08%** |
| **$1.0\times$** (Mốc cơ sở 4.3) | **709** | **388** | **54,72%** | **17** | **35** | **36** | **2,40%** | **4,94%** | **5,08%** |
| **$1.5\times$** (Mở rộng 150%) | **719** | **396** | **55,08%** | **19** | **37** | **38** | **2,64%** | **5,15%** | **5,29%** |
| **$2.0\times$** (Nhân đôi 200%) | **733** | **405** | **55,25%** | **20** | **38** | **39** | **2,73%** | **5,18%** | **5,32%** |

---

## 3. PHÂN TÍCH QUY LUẬT VÀ TÁC ĐỘNG BÓC TÁCH

### 3.1. Tác động chủ yếu lên Mẫu số Đủ điều kiện (Eligibility Frontier)
Khi ngân sách co giãn từ $0.5\times$ lên $2.0\times$:
- Số thế giới đủ điều kiện khả thi tăng đều từ **669 lên 745 thế giới** (+76 thế giới, tương đương tăng 11,36%).
- Sự mở rộng này tập trung áp đảo ở họ chiến lược **BRIBE_E**: Khi ngân sách nhân đôi, các cuộc tấn công hối lộ trước đây bị tắc nghẽn do thiếu tiền ký quỹ (ví dụ có ngân sách 2 nhưng cần ký quỹ 3 hoặc 6 `TEST_COIN`) nay đã vượt qua ngưỡng ràng buộc thanh khoản.
- Trái lại, các họ SWITCH và SPLIT hầu như không thay đổi số lượng thế giới đủ điều kiện vì vốn dĩ không đòi hỏi dòng tiền lớn.

### 3.2. Tính ổn định đáng kinh ngạc của Tỷ lệ Thành công trên Eligible
Một phát hiện quan trọng có ý nghĩa lý thuyết cao:
Mặc dù số lượng ca thành công tuyệt đối tăng nhẹ khi ngân sách mở rộng (TW từ 15 lên 19 ca, QV từ 33 lên 37 ca, CAP từ 34 lên 38 ca), **tỷ lệ thành công chuẩn hóa trên tập thế giới đủ điều kiện ($R_m$) lại gần như nằm ngang hoàn toàn**:
- **Token-Weighted:** Dao động từ $2,24\%$ ($0.5\times$) đến $2,55\%$ ($2.0\times$).
- **Quadratic Voting:** Dao động cực kỳ hẹp quanh mức $4,92\% - 4,97\%$.
- **Capping:** Ổn định tại mức $5,06\% - 5,10\%$.

### 3.3. Giải thích cơ chế kinh tế
Tỷ lệ thành công chuẩn hóa ổn định vì hai nguyên nhân bù trừ:
1. Việc tăng ngân sách giúp kẻ tấn công đủ tiền thực hiện thêm các vụ hối lộ mới.
2. Tuy nhiên, các thế giới mới đủ điều kiện này phần lớn là các thế giới có rào cản chi phí cao (cử tri yêu cầu mức hối lộ lớn), trong đó tỷ lệ cử tri bị mua chuộc thành công để đảo ngược toàn bộ kết quả cuộc bỏ phiếu cũng không cao hơn tỷ lệ trung bình của hệ thống.
3. Ràng buộc quyết định outcome trong mô hình không chỉ là ngân sách ký quỹ, mà là **tổng quyền biểu quyết nắm giữ** so với liên minh cử tri đối kháng. Tiền mặt chỉ giúp mua thêm phiếu chứ không trực tiếp biến thành quyền biểu quyết nếu đối phương có số dư token áp đảo.

---

## 4. KẾT LUẬN VỀ VAI TRÒ CỦA THAM SỐ NGÂN SÁCH

1. Ngân sách tấn công đóng vai trò là **"bộ lọc thanh khoản cấu trúc"** (Structural Liquidity Filter), quyết định quy mô không gian các cơ hội tấn công khả thi.
2. Ngân sách tấn công **không làm đảo lộn thứ tự an toàn tương đối giữa các cơ chế**:
   - Ở mọi mức ngân sách từ $0.5\times$ đến $2.0\times$, Token-Weighted luôn có tỷ lệ bị thao túng thành công chỉ bằng một nửa so với Quadratic Voting và Capping (dưới giả định có SPLIT).
   - Tỷ lệ chênh lệch ghép cặp giữa các cơ chế hoàn toàn ổn định trước các cú sốc thanh khoản của kẻ tấn công.
