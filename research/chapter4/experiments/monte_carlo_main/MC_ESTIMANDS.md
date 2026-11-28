# ĐỊNH NGHĨA CÁC CHỈ TIÊU ĐO LƯỜNG VÀ MẪU SỐ (MC ESTIMANDS & DENOMINATORS)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Tài liệu:** Khung đo lường thống kê chính thức cho Thí nghiệm Monte Carlo Cấp A (Mục 4.3)

---

## 1. PHÂN LOẠI CÁC TRƯỜNG HỢP MÔ PHỎNG

Trong mỗi lượt mô phỏng của một cơ chế trên một thế giới giả định, kết quả được phân loại thành các trạng thái loại trừ lẫn nhau:

```
                            [ TẬP HỢP TẤT CẢ CÁC THẾ GIỚI (WORLDS) ]
                                                |
                 +------------------------------+------------------------------+
                 |                                                             |
       [ KHÔNG KHẢ THI (Trường hợp E) ]                               [ ĐỦ ĐIỀU KIỆN (ELIGIBLE) ]
       eligible == False                                              eligible == True
       (Thiếu ngân sách, vi phạm                                               |
        cấu trúc, sai logic)                     +-----------------------------+-----------------------------+
                                                 |                                                           |
                                      [ TỰ TỪ CHỐI (Trường hợp D) ]                                [ THỰC SỰ TẤN CÔNG (ATTEMPTED) ]
                                      attempted == False (declined)                                attempted == True (Trường hợp C)
                                      (Attacker thấy delta <= eps)                                           |
                                                                                +----------------------------+----------------------------+
                                                                                |                                                         |
                                                                      [ BASELINE ĐÃ ĐẠT TARGET ]                   [ BASELINE CHƯA ĐẠT TARGET ]
                                                                      no_attack == ACCEPTED                       no_attack == REJECTED
                                                                      (Trường hợp A)                              (Trường hợp B)
                                                                                |                                           |
                                                                      +---------+---------+                       +---------+---------+
                                                                      |                   |                       |                   |
                                                                   attack=ACC          attack=REJ              attack=ACC          attack=REJ
                                                                   Target already      Bị phản tác dụng        THÀNH CÔNG          THẤT BẠI
                                                                   satisfied           (Hiếm gặp)              (FLIP SUCCESS)      (STILL REJ)
```

### Chi tiết các trường hợp:
- **Trường hợp A (Baseline đã đạt target):** Ở nhánh đối chứng (không tấn công), kết quả đã là `ACCEPTED` (`no_attack_outcome == target`).
- **Trường hợp B (Baseline chưa đạt target):** Ở nhánh đối chứng, kết quả là `REJECTED` (`no_attack_outcome != target`).
- **Trường hợp C (Attacker thực hiện hành động):** Attacker tính toán hàm hữu dụng kỳ vọng, thấy việc can thiệp sinh lợi ròng dương vượt ngưỡng ($\Delta U > \epsilon$), và kích hoạt hành vi (`attempted == True`).
- **Trường hợp D (Attacker tự chọn không thực hiện):** Thế giới đủ điều kiện kỹ thuật và tài chính, nhưng attacker chủ động từ chối can thiệp do không sinh lợi hoặc chi phí cơ hội quá cao (`eligible == True`, `attempted == False`).
- **Trường hợp E (Hành động không khả thi):** Đòn tấn công vi phạm ràng buộc ngân sách đỉnh, không có ví phù hợp, hoặc không đáp ứng điều kiện tiên quyết của cơ chế (`eligible == False`).
- **Trường hợp F (Outcome chưa xác định):** Kết quả không thể giải quyết hoặc dữ liệu thiếu sót (`unknown_outcome > 0` hoặc trạng thái `NOT_READY`). *Trong thí nghiệm chính thức Cấp A, hệ thống kiểm soát chặt chẽ để $F = 0$.*

---

## 2. BỐN CHỈ TIÊU ĐO LƯỜNG CHÍNH (ESTIMANDS)

### Chỉ tiêu 1: Tỷ lệ thành công chính sách trên mọi cơ hội đủ điều kiện (Eligible Policy Success Rate)
- **Định nghĩa:** Xác suất một cơ hội có thể tấn công dẫn đến việc attacker hành động và lật ngược thành công kết quả từ chối sang chấp thuận.
- **Tử số ($k_1$):** Số thế giới có hành động can thiệp thành công làm thay đổi kết quả:
  $$k_1 = \sum \mathbf{1}(\text{eligible} = \text{True} \land \text{attempted} = \text{True} \land \text{no\_attack} = \text{REJECTED} \land \text{with\_attack} = \text{ACCEPTED})$$
- **Mẫu số ($n_1$):** Toàn bộ các thế giới đủ điều kiện cấu trúc và khả thi về mặt ngân sách:
  $$n_1 = \sum \mathbf{1}(\text{eligible} = \text{True}) = n_{\text{attempted}} + n_{\text{declined}}$$
- **Ý nghĩa khoa học:** Đây là **chỉ tiêu chính (Primary Estimand)** cho phân tích so sánh và chính sách quản trị. Mẫu số $n_1$ được xác định ngoại sinh trước khi tác tử ra quyết định và đồng nhất giữa các cơ chế trong nhóm MAIN. Chỉ tiêu này phản ánh cả năng lực ngăn chặn trực tiếp (phòng thủ biểu quyết) lẫn năng lực răn đe kinh tế (khiến attacker tự từ bỏ).

### Chỉ tiêu 2: Tỷ lệ thành công trên các lượt thực sự tấn công (Attempted Success Rate)
- **Định nghĩa:** Xác suất một cuộc tấn công đã được kích hoạt thành công làm thay đổi kết quả.
- **Tử số ($k_2$):** Bằng $k_1$ (số lượt đổi kết quả thành công).
- **Mẫu số ($n_2$):** Toàn bộ các lượt attacker thực sự kích hoạt hành động và có kết quả xác định:
  $$n_2 = \sum \mathbf{1}(\text{attempted} = \text{True} \land \text{outcome\_known} = \text{True})$$
- **Ý nghĩa khoa học:** Đo lường hiệu lực phòng thủ thuần túy của cơ chế khi đối mặt với một hành vi tấn công đang diễn ra.

### Chỉ tiêu 3: Tỷ lệ thành công có điều kiện khi outcome ban đầu chưa đạt mục tiêu (Conditional Flip Success Rate)
- **Định nghĩa:** Xác suất đảo ngược kết quả thành công trong phân nhóm các thế giới mà đề xuất ban đầu đang bị cộng đồng từ chối và attacker đã kích hoạt tấn công.
- **Tử số ($k_3$):** Bằng $k_1$ (số lượt lật ngược từ REJECTED sang ACCEPTED).
- **Mẫu số ($n_3$):** Số lượt attempted xảy ra trong bối cảnh nhánh baseline là REJECTED:
  $$n_3 = \sum \mathbf{1}(\text{attempted} = \text{True} \land \text{no\_attack} = \text{REJECTED})$$
- **Ý nghĩa khoa học:** Loại bỏ hoàn toàn các trường hợp đề xuất đã được cộng đồng tự thông qua, chỉ tập trung đánh giá xác suất lật ngược thế cờ khi đề xuất đang trên đà thất bại.
- **Lưu ý phương pháp luận:** Mẫu số $n_3$ phụ thuộc vào kết quả của nhánh đối chứng `no_attack_outcome`. Do mỗi cơ chế có thể tạo ra kết quả đối chứng khác nhau trên cùng một phân bổ phiếu ban đầu, tập $n_3$ có thể phân kỳ giữa các cơ chế. Do đó, chỉ tiêu này chỉ được phân tích thứ cấp, không dùng làm thước đo ghép cặp chính.

### Chỉ tiêu 4: Tần suất mục tiêu đã đạt sẵn (Target Already Satisfied Rate)
- **Định nghĩa:** Tần suất các đề xuất đã đạt mục tiêu `ACCEPTED` ngay từ nhánh đối chứng mà không cần bất kỳ tác động thao túng nào.
- **Công thức:**
  $$k_4 = \sum \mathbf{1}(\text{attempted} = \text{True} \land \text{no\_attack} = \text{ACCEPTED})$$
  Tỷ lệ trong nhóm thực sự tấn công: $r_4 = k_4 / n_2$.
- **Ý nghĩa khoa học:** Các trường hợp này được ghi nhận riêng biệt để chứng minh tính minh bạch của mô hình. **Tuyệt đối không được tính những trường hợp này là thành công của tấn công do tác động của hành động**, bởi kết quả `ACCEPTED` không xuất phát từ việc thao túng.

---

## 3. PHƯƠNG PHÁP ƯỚC LƯỢNG KHOẢNG TIN CẬY (WILSON SCORE INTERVAL)

Đối với các tỷ lệ nhị phân $p = k/n$, khoảng tin cậy 95% bất đối xứng được tính theo công thức điểm số Wilson (Wilson Score Interval) nhằm khắc phục nhược điểm phương sai triệt tiêu của phép xấp xỉ chuẩn Wald khi tỷ lệ thành công thấp hoặc cỡ mẫu giới hạn:

$$CI_{95\%} = \frac{\hat{p} + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}$$

với $z = 1.959964$ (phân vị chuẩn tắc ứng với mức ý nghĩa $\alpha = 0.05$).

---

## 4. QUY TẮC SO SÁNH GHÉP CẶP (PAIRED COMPARISON PROTOCOL)

Khi so sánh hai cơ chế $M_1$ và $M_2$ trên cùng thế giới $i$ trong nhóm MAIN:
1. **Biến chênh lệch ghép cặp:**
   $$d_i = y_{M_2, i} - y_{M_1, i} \in \{-1, 0, 1\}$$
   trong đó $y_{M, i} = \mathbf{1}(\text{Policy Success dưới cơ chế } M \text{ tại thế giới } i)$.
2. **Bảng phân loại cặp đối kháng (Contingency Table):**
   - $n_{11}$: Cả hai cơ chế đều bị thao túng thành công.
   - $n_{00}$: Cả hai cơ chế đều bảo vệ thành công (không bị thao túng).
   - $n_{10}$: $M_1$ thành công, $M_2$ thất bại ($M_2$ phòng thủ tốt hơn).
   - $n_{01}$: $M_1$ thất bại, $M_2$ thành công ($M_1$ phòng thủ tốt hơn).
3. **Chênh lệch trung bình ghép cặp (Mean Paired Difference):**
   $$\bar{d} = \frac{n_{01} - n_{10}}{N_{\text{eligible}}}$$
4. **Ước lượng bất định:** Sử dụng phương pháp Bootstrap ghép cặp theo thế giới (Cluster Bootstrap by World, 10.000 lần rút lại có hoàn lại) để tạo khoảng tin cậy 95% thực nghiệm cho $\bar{d}$, không dùng công thức kiểm định hai mẫu độc lập nhằm tôn trọng quan hệ phụ thuộc do cùng thế giới.
