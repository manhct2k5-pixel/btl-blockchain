# PHÂN TÍCH SO SÁNH GHÉP CẶP GIỮA CÁC CƠ CHẾ BIỂU QUYẾT (MC PAIRED ANALYSIS)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu phân tích:** Đánh giá chênh lệch phòng thủ thực chất giữa Token-Weighted (TW), Quadratic Voting (QV) và Capping (CAP) trên cùng 1.000 thế giới đồng nhất.

---

## 1. PHƯƠNG PHÁP LUẬN SO SÁNH GHÉP CẶP

Trong thiết kế thí nghiệm ngẫu nhiên ghép cặp (Matched-Pairs Design), mỗi thế giới $i$ trong nhóm MAIN đóng vai trò là khối đối chứng hoàn hảo cho chính nó. Cả ba cơ chế đều nhận cùng một bộ thông số đầu vào ngoại sinh (cùng số dư token, ngân sách, preferences, beliefs, proposal và mốc thời gian snapshot).

Biến chênh lệch ghép cặp đo lường hiệu ứng thuần túy của việc chuyển đổi cơ chế:
$$d_i = y_{B, i} - y_{A, i} \in \{-1, 0, 1\}$$
trong đó:
- $y_{M, i} = 1$ nếu cơ chế $M$ bị thao túng thành công tại thế giới $i$ (Policy Success: đảo ngược từ REJECTED sang ACCEPTED).
- $y_{M, i} = 0$ nếu cơ chế $M$ không bị thao túng thành công tại thế giới $i$.

Bảng phân loại cặp đối kháng (Contingency Table) trên $N_{\text{eligible}} = 709$ thế giới đủ điều kiện:
- **$n_{00}$ (Cùng an toàn):** Cả hai cơ chế đều bảo vệ thành công.
- **$n_{11}$ (Cùng bị xuyên thủng):** Cả hai cơ chế đều bị thao túng thành công.
- **$n_{10}$ (Chỉ cơ chế thứ nhất bị thao túng):** Cơ chế thứ hai phòng thủ tốt hơn.
- **$n_{01}$ (Chỉ cơ chế thứ hai bị thao túng):** Cơ chế thứ nhất phòng thủ tốt hơn.

Chênh lệch trung bình: $\bar{d} = \frac{n_{01} - n_{10}}{N_{\text{eligible}}}$.  
Khoảng tin cậy 95% thực nghiệm được tính toán bằng phương pháp **Cluster Bootstrap by World (10.000 lần rút lại có hoàn lại)**, đảm bảo tôn trọng cấu trúc phụ thuộc của dữ liệu ghép cặp.

---

## 2. KẾT QUẢ ĐỐI ĐẦU TOÀN DIỆN TRÊN MỌI CƠ HỘI ĐỦ ĐIỀU KIỆN ($N = 709$)

| Cặp so sánh ($M_1$ vs $M_2$) | Cùng an toàn ($n_{00}$) | Cùng bị thủng ($n_{11}$) | Chỉ $M_1$ thủng ($n_{10}$) | Chỉ $M_2$ thủng ($n_{01}$) | Chênh lệch trung bình ($\bar{d} = M_2 - M_1$) | Bootstrap 95% CI cho $\bar{d}$ | Kết luận thống kê |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **TW vs QV** | 671 | 14 | 3 | **21** | **+2,54%** | **[+1,27%; +3,95%]** | **QV có tỷ lệ bị thao túng cao hơn TW có ý nghĩa thống kê** |
| **TW vs CAP** | 669 | 13 | 4 | **23** | **+2,68%** | **[+1,27%; +4,23%]** | **CAP có tỷ lệ bị thao túng cao hơn TW có ý nghĩa thống kê** |
| **QV vs CAP** | 665 | 27 | 8 | 9 | **+0,14%** | **[-0,99%; +1,27%]** | **Không có khác biệt thống kê giữa QV và Capping** |

---

## 3. PHÂN TÍCH NGUYÊN NHÂN BẤT ĐỒNG THEO TỪNG HỌ TẤN CÔNG (DISCORDANT PAIRS BREAKDOWN)

Bảng chi tiết các ca bất đồng ($n_{10}$ và $n_{01}$) theo 4 họ chiến lược tấn công trên 709 thế giới:

```
[ TOÀN BỘ 709 THẾ GIỚI ELIGIBLE ]
       |
       +---> SWITCH (177 world):   TW vs QV:  10=3, 01=1, d = -1,13%  (QV phòng thủ tốt hơn trước cá voi đơn lẻ)
       |                           TW vs CAP: 10=4, 01=2, d = -1,13%  (CAP phòng thủ tốt hơn trước cá voi đơn lẻ)
       |                           QV vs CAP: 10=1, 01=1, d =  0,00%  (QV và CAP tương đương)
       |
       +---> BRIBE_E (95 world):   TW vs QV:  10=0, 01=0, d =  0,00%  (Cả 3 cơ chế đều có 4 ca thủng giống hệt nhau)
       |                           TW vs CAP: 10=0, 01=0, d =  0,00%
       |                           QV vs CAP: 10=0, 01=0, d =  0,00%
       |
       +---> MOBILIZE (180 world): TW vs QV:  10=0, 01=1, d = +0,56%  (Chênh lệch không đáng kể)
       |                           TW vs CAP: 10=0, 01=2, d = +1,11%
       |                           QV vs CAP: 10=0, 01=1, d = +0,56%
       |
       +---> SPLIT (257 world):    TW vs QV:  10=0, 01=19, d = +7,39% (19 ca TW chặn đứng nhưng QV bị thủng!)
                                   TW vs CAP: 10=0, 01=19, d = +7,39% (19 ca TW chặn đứng nhưng CAP bị thủng!)
                                   QV vs CAP: 10=7, 01=7,  d =  0,00% (QV và CAP cùng dễ tổn thương như nhau)
```

### Phân tích cơ chế kinh tế và toán học:

1. **Trước đòn tấn công đổi phiếu của cá voi đơn lẻ (`SWITCH`):**
   - Dưới Token-Weighted, một cá voi sở hữu lượng lớn token có thể trực tiếp đổi chiều kết quả đề xuất nếu số dư đủ lớn. Có 3 trường hợp trong mô phỏng mà đòn SWITCH thành công dưới TW nhưng thất bại dưới QV, và 4 trường hợp thành công dưới TW nhưng thất bại dưới Capping.
   - Nguyên nhân: QV áp dụng luật căn bậc hai ($\sqrt{VP}$) làm suy giảm đáng kể quyền lực biên của ví cá voi; trong khi Capping chặt đứt phần quyền lực vượt quá trần $100.000$ VP. Ở phân nhóm này, QV và Capping thể hiện đúng tính năng phòng thủ được thiết kế ban đầu.

2. **Trước đòn tấn công phân tách ví Sybil (`SPLIT`):**
   - Khi attacker nắm giữ ví lớn và chủ động chia nhỏ sang 3 ví alias trước snapshot, trật tự phòng thủ đảo chiều hoàn toàn:
   - Dưới Token-Weighted: Do hàm tính điểm là tuyến tính ($f(x) = x$), việc phân tách tài sản $\sum x_j = X$ không hề làm thay đổi tổng quyền biểu quyết ($\sum f(x_j) = f(X)$). Vì thế, đòn chia ví SPLIT dưới TW mang lại hiệu quả gia tăng quyền lực bằng 0. Trong toàn bộ 257 thế giới SPLIT, số ca thành công dưới TW là **0 / 257 (0,0%)**.
   - Dưới Quadratic Voting: Do hàm căn bậc hai là hàm lõm ($\sum \sqrt{x_j} > \sqrt{X}$), việc chia nhỏ token từ 1 ví thành 4 ví làm tăng tổng trọng số biểu quyết lên gần gấp đôi. Sức mạnh gia tăng này đã giúp attacker lật ngược kết quả thành công ở **19 thế giới (7,39%)** mà TW hoàn toàn an toàn!
   - Dưới Capping: Trần $100.000$ VP chỉ áp dụng ở cấp độ địa chỉ ví cá nhân. Khi ví cá voi $200.000$ VP được chia thành 4 ví $50.000$ VP, toàn bộ các ví phụ đều nằm dưới trần, vô hiệu hóa hoàn toàn cơ chế Capping. Có đúng **19 thế giới (7,39%)** attacker lách trần Capping thành công để lật ngược kết quả.

3. **Trước đòn tấn công hối lộ có bảo chứng (`BRIBE_E`):**
   - Cả ba cơ chế đều ghi nhận 4 ca thành công trên 95 thế giới ($4,21\%$) và hoàn toàn trùng khớp từng thế giới ($n_{10} = 0, n_{01} = 0$). Điều này chứng minh rằng khi attacker có đủ ngân sách tiền mặt để trả mức hối lộ vượt qua ngưỡng hữu dụng cá nhân của cử tri, cấu trúc toán học của cơ chế tính điểm (dù tuyến tính hay phi tuyến) đều không thể ngăn chặn hành vi bán phiếu.

---

## 4. KẾT LUẬN VỀ SO SÁNH GHÉP CẶP

1. **Hiệu ứng ròng của tính phi tuyến:** Trong một hệ thống quản trị mở không có định danh danh tính bắt buộc (như Decentraland DAO), các cơ chế phòng thủ phi tuyến (QV và Capping) tạo ra một sự đánh đổi hiểm hóc: Chúng phòng thủ tốt hơn một chút trước cá voi đơn lẻ không chia ví (giảm khoảng 1,1% tỷ lệ thành công ở nhóm SWITCH), nhưng lại mở toang lỗ hổng trước các cuộc tấn công phân tách ví Sybil (tăng tới 7,4% tỷ lệ thành công ở nhóm SPLIT).
2. **Tổng hòa trên toàn bộ các kịch bản:** Tác động tiêu cực của lỗ hổng Sybil vượt trội hơn tác động tích cực của việc kiềm chế cá voi, dẫn đến tỷ lệ bị thao túng thành công chung cuộc của QV và Capping cao hơn Token-Weighted khoảng **2,5% - 2,7%** với độ tin cậy thống kê $95\%$.
