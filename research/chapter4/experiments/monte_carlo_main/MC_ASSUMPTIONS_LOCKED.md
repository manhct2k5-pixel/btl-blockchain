# SỔ GIẢ ĐỊNH VÀ PHÂN PHỐI ĐÃ KHÓA TRƯỚC KHI THỰC THI (LOCKED ASSUMPTION REGISTER)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ thí nghiệm:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Tài liệu quản lý rủi ro mô hình:** Đóng băng toàn bộ giả định, phân phối ngẫu nhiên và cấu hình tham số trước khi thực hiện mô phỏng chính thức.

---

## 1. PHÂN BIỆT RÕ CÁC LOẠI THAM SỐ TRONG NGHIÊN CỨU

Để đảm bảo tính trung thực khoa học tuyệt đối, mọi tham số trong mô hình được gắn nhãn nguồn gốc minh bạch:

| Nhóm tham số | Nhãn phân loại | Bản chất và phạm vi áp dụng |
|---|---|---|
| **Cấu trúc quản trị Decentraland** | `EMPIRICAL_GOVERNANCE_STRUCTURE` | Cơ cấu Snapshot, ngưỡng đa số đơn giản, cơ chế Token-Weighted thực tế, cấu trúc đề xuất và thời gian bỏ phiếu được quan sát từ Decentraland DAO. |
| **Phân phối giả định phục vụ kiểm tra** | `SYNTHETIC_ASSUMPTION` | Mọi phân phối xác suất về ngân sách attacker, hàm hữu dụng, niềm tin kỳ vọng, giá trị đề xuất và lịch khóa thời gian. **Chưa có dữ liệu giao dịch thực tế chứng minh và không đại diện cho hành vi thực nghiệm của người dùng Decentraland.** |
| **Bất biến toán học & logic** | `INVARIANT_CONSERVATION` | Các định luật bảo toàn quyền biểu quyết nguồn, bảo toàn số dư tiền mặt, tính toán điểm số căn bậc hai của QV và trần Capping. |

---

## 2. BẢNG KHÓA CÁC PHÂN PHỐI NGẪU NHIÊN TRƯỚC KHI CHẠY (FROZEN DISTRIBUTIONS)

Toàn bộ các phân phối sau đây kế thừa từ thiết kế kiểm chuẩn của pilot, được đóng băng trước khi mô phỏng và được mã hóa tất định qua hàm băm SHA-256:

| Tên tham số ngẫu nhiên | Đơn vị | Dạng phân phối và miền giá trị | Dòng ngẫu nhiên (`STREAM`) |
|---|---|---|---|
| `family_main` | Loại | Đều (Uniform) trên `{SWITCH, BRIBE_E, MOBILIZE, SPLIT}` | `scenario_selection` |
| `family_ve` | Loại | Đều trên `{SWITCH, BRIBE_E, MOBILIZE}` | `scenario_selection` |
| `source_vp` (Nhóm MAIN) | VP | Số nguyên đều trong khoảng $[10.000; 300.000]$ | `vp` |
| `mana_balance` (Nhóm VE) | MANA | Số nguyên đều trong khoảng $[10; 100]$ | `vp` |
| `governance_value` ($\chi_{i}$) | Điểm hữu dụng | Số nguyên đều trong khoảng $[-6; 6]$ | `preferences` |
| `attacker_benefit` ($\chi_{A}$) | Điểm hữu dụng | Đều trên tập `{0, 5, 10, 20, 40}` | `preferences` |
| `epsilon` ($\epsilon$) | Điểm hữu dụng | Đều trên tập `{0, 1, 2}` | `preferences` |
| `attacker_budget` | TEST_COIN | Đều trên tập `{0, 2, 4, 8, 16, 32}` | `budgets` |
| `other_budget` | TEST_COIN | Đều trên tập `{0, 1, 3, 8}` | `budgets` |
| `offer` (Chào giá hối lộ) | TEST_COIN | Đều trên tập `{1, 3, 6}` | `attack` |
| `setup_fee` / `action_fee` | TEST_COIN | Đều trên tập `{0, 1}` | `budgets` |
| `resource_cost` / `risk_cost` | Điểm hữu dụng | Đều trên tập `{0, 1}` | `preferences` |
| `opportunity_cost` / `capital_cost` | Điểm hữu dụng | Đều trên tập `{0, 1}` | `preferences` |
| `attacker_belief_keep` | Xác suất Yes | Đều trên tập `{0,00; 0,25; 0,50}` | `information` |
| `attacker_belief_act` | Xác suất Yes | Đều trên tập `{0,50; 0,75; 1,00}` | `information` |
| `voter_belief_keep` | Xác suất Yes | Đều trên tập `{0,00; 0,50; 1,00}` | `information` |
| `voter_belief_act` | Xác suất Yes | Đều trên tập `{0,00; 0,50; 1,00}` | `information` |
| `expected_payment_fraction` | Tỷ phần | Đều trên tập `{0,00; 0,50; 1,00}` | `information` |
| `initial_yes` | Boolean | Bernoulli ($p = 0,5$) | `information` |
| `rights_granted` | Boolean | Bernoulli ($p = 0,9$) | `ownership` |
| `replace_allowed` | Boolean | Bernoulli ($p = 0,9$) | `ownership` |
| `late_action` | Boolean | Bernoulli ($p = 0,05$) | `information` |
| `shared_controller` | Boolean | Bernoulli ($p = 0,25$) | `ownership` |
| `decision_delay` | Giây | Đều trên tập `{1, 2, 3}` | `information` |
| `lock_amount_fraction` (VE) | Tỷ phần | Đều trên tập `{0,5; 1,0}` | `locks` |
| `lock_remaining_fraction` (VE) | Tỷ phần | Đều trên tập `{0,25; 0,50; 1,00}` | `locks` |
| `future_lock_extension` (VE) | Boolean | Bernoulli ($p = 0,25$) | `locks` |

---

## 3. CÁC THAM SỐ CỐ ĐỊNH HỆ THỐNG

- **Master Seed chính thức:** `4302027` (Tách biệt hoàn toàn với pilot seed `4302026`).
- **Cấu trúc quần thể cơ sở:** 4 ví cử tri ban đầu (`0x01`, `0x02`, `0x03`, `0x04`) và 3 ví alias bổ sung cho SPLIT (`0x05`, `0x06`, `0x07`).
- **Mức trần Capping:** $C = 100.000$ VP.
- **Tỷ giá chuyển đổi hữu dụng tiền:** $\lambda_i = 1$ $\chi_i$ / TEST_COIN.
- **Thời điểm mốc:** Epoch $g = 1700000000$, `created_offset = 1`, `start_offset = 2`, `end_offset = 100`, Block 42, Chain ID 1.
- **Mục tiêu tấn công:** `target_outcome = ACCEPTED`, `target_choice = 1 (Yes)`.

---

## 4. QUY TẮC PHỤ THUỘC VÀ BẤT BIẾN NGHIÊM NGẶT

1. **Một Controller - Một Ngân sách:** Dù một chủ thể kiểm soát nhiều ví (khi `shared_controller = True`), chủ thể đó chỉ có một tài khoản ngân sách tiền mặt duy nhất. Tiền mặt không được nhân bản theo số lượng ví.
2. **Quyền biểu quyết SPLIT:** Tất cả ví alias tham gia chia nhỏ đều thuộc quyền kiểm soát của attacker. Số dư ban đầu của alias bằng 0. Quá trình chia nhỏ hoàn tất tại $g - 1 < g = \text{snapshot\_time}$ và bảo toàn 100% VP nguồn:
   $$\sum_{w \in \text{partition}} VP_w = VP_{\text{source}}$$
3. **Bảo chứng hối lộ đỉnh (Peak Escrow):** Attacker phải khóa đủ $100\%$ nghĩa vụ tài chính tối đa (`liability + setup_fee`) trước khi lời mời hối lộ được công bố. Không được cấp tín dụng khống.
4. **Niềm tin ngoại sinh độc lập:** Niềm tin của các tác tử được xác định ngoại sinh tại thời điểm ra quyết định, không thích nghi theo cơ chế và không rò rỉ kết quả của nhánh đối chứng.

---

## 5. CAM KẾT KHÔNG CAN THIỆP HẬU MÔ PHỎNG

Nghiên cứu cam kết:
- Không thay đổi Master Seed, không chạy thử rồi chọn seed cho ra kết quả mong muốn.
- Không điều chỉnh ngân sách, trần Capping, hay cấu hình phân phối sau khi chạy.
- Toàn bộ kết quả mô phỏng (dù tỷ lệ tấn công thành công cao hay thấp, chênh lệch giữa các cơ chế rõ rệt hay không) đều được báo cáo trung thực và lưu vết đầy đủ trong hồ sơ dữ liệu.
