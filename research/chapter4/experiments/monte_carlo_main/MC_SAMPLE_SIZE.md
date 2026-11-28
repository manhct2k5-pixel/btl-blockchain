# LẬP LUẬN KHOA HỌC VỀ CỠ MẪU VÀ ĐỘ CHÍNH XÁC DỰ KIẾN (MC SAMPLE SIZE & STATISTICAL PRECISION)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Tài liệu kỹ thuật:** Thiết kế cỡ mẫu và tính toán độ chuẩn xác tiên nghiệm cho Thí nghiệm Monte Carlo Cấp A (Mục 4.3)

---

## 1. MỤC TIÊU VÀ NGUYÊN TẮC THIẾT KẾ CỠ MẪU

Một sai lầm phổ biến trong mô phỏng là chọn cỡ mẫu cơ học dựa trên những con số tùy tiện (chẳng hạn con số 4.612 thường xuất hiện trong một số tài liệu dự thảo cũ) mà không gắn liền với mục tiêu nghiên cứu cụ thể, cấu trúc dữ liệu ghép cặp và năng lực tính toán.

Trong thí nghiệm này, cỡ mẫu được thiết kế dựa trên:
1. **Mục tiêu so sánh ghép cặp (Paired Comparison):** Triệt tiêu phương sai giữa các thế giới nhờ thiết kế đánh giá 3 cơ chế trên cùng một tập thế giới.
2. **Độ chính xác mục tiêu (Target Precision):** Sai số biên (Half-width / Margin of Error) của khoảng tin cậy 95% cho chỉ tiêu chính phải đạt mức $\le 2\%$.
3. **Phân tích độ nhạy của hiệu ghép cặp:** Đủ sức mạnh thống kê để phát hiện sự khác biệt có ý nghĩa thực chất giữa các cơ chế khi số lượng ca bất đồng (discordant pairs) ở mức thấp.
4. **Đóng băng tiên nghiệm (A-priori Sample Size Freeze):** Cỡ mẫu được chốt cứng trong hợp đồng trước khi thực thi mô phỏng, tuyệt đối không điều chỉnh sau khi xem kết quả.

---

## 2. PHÂN TÍCH TIÊN NGHIỆM DỰA TRÊN KẾT QUẢ PILOT

Từ đợt pilot ($N_{\text{pilot}} = 100$ thế giới MAIN, $N_{\text{ve}} = 20$ thế giới VE), ta thu được các tham số định hướng:

| Tham số đo lường | Ước lượng điểm Pilot | Khoảng tin cậy 95% Wilson Pilot |
|---|---|---|
| Tỷ lệ thế giới đủ điều kiện cấu trúc ($\hat{p}_{\text{elig}}$) | 68,0% (68/100) | [58,3%; 76,3%] |
| Tỷ lệ tác tử thực sự tấn công ($\hat{p}_{\text{att}}$) | 37,0% (37/100) | [28,1%; 46,9%] |
| Tỷ lệ tự từ chối kinh tế ($\hat{p}_{\text{dec}}$) | 31,0% (31/100) | [22,8%; 40,7%] |
| Tỷ lệ nhánh baseline là REJECTED trong attempted | 59,5% (22/37) | [43,5%; 73,7%] |
| Tỷ lệ thành công chính sách (TW) | 5,88% (4/68) | [2,31%; 14,15%] |
| Tỷ lệ thành công chính sách (QV) | 7,35% (5/68) | [3,18%; 16,07%] |
| Tỷ lệ thành công chính sách (CAP) | 8,82% (6/68) | [4,11%; 17,91%] |
| Tỷ lệ các ca bất đồng ghép cặp ($p_{10} + p_{01}$) | 2,0% – 4,0% | [0,5%; 9,8%] |

Nhận xét: Ở quy mô $N = 100$, độ rộng khoảng tin cậy của tỷ lệ thành công khá lớn (dao động từ 11% đến 14%), gây khó khăn cho việc phân định chính xác hiệu quả giữa các cơ chế.

---

## 3. TÍNH TOÁN ĐỘ CHÍNH XÁC VỚI QUY MÔ $N = 1.000$ (NHÓM MAIN) VÀ $N = 200$ (NHÓM VE)

Quy mô được đề xuất và phê duyệt:
- **Nhóm MAIN:** $N = 1.000$ thế giới độc lập ($1.000 \times 3 = 3.000$ lượt mô phỏng).
- **Nhóm VE:** $N = 200$ thế giới độc lập (200 lượt mô phỏng).

### 3.1. Dự báo quy mô mẫu con (Expected Effective Sample Sizes)
Với $N = 1.000$ thế giới MAIN:
- Số thế giới đủ điều kiện cấu trúc dự kiến: $n_{\text{elig}} \approx 1.000 \times 68\% = 680$ thế giới.
- Số lượt thực sự tấn công dự kiến: $n_{\text{att}} \approx 1.000 \times 37\% = 370$ lượt.
- Số lượt baseline REJECTED trong attempted dự kiến: $n_{\text{flip}} \approx 370 \times 59,5\% \approx 220$ lượt.

### 3.2. Sai số biên của Chỉ tiêu 1 (Eligible Policy Success Rate)
Với tỷ lệ thành công chính sách kỳ vọng $p \approx 7\%$ trên mẫu $n_{\text{elig}} = 680$:
- Sai số chuẩn:
  $$SE(\hat{p}) = \sqrt{\frac{p(1-p)}{n_{\text{elig}}}} = \sqrt{\frac{0,07 \times 0,93}{680}} = \sqrt{0,0000957} \approx 0,00978 \text{ (tức } 0,98\%)$$
- Sai số biên (Half-width) ở mức tin cậy 95% ($z = 1,96$):
  $$ME_{95\%} = 1,96 \times SE(\hat{p}) = 1,96 \times 0,00978 \approx 0,0192 \text{ (tức } 1,92\%)$$
- **Đánh giá:** Mức sai số biên $1,92\% \le 2,0\%$ thỏa mãn hoàn hảo tiêu chuẩn kiểm định thống kê khắt khe, thu hẹp độ rộng khoảng tin cậy từ $\pm 6\%$ ở pilot xuống còn $\pm 1,9\%$ ở đợt chính thức.

### 3.3. Độ chính xác của phân tích ghép cặp (Paired Differences)
Khi so sánh hai cơ chế trên cùng $n_{\text{elig}} = 680$ thế giới đủ điều kiện, biến chênh lệch $d_i = y_{B,i} - y_{A,i}$.
- Tỷ lệ các ca bất đồng (discordant pairs) kỳ vọng từ pilot là $p_{\text{disc}} = p_{10} + p_{01} \approx 4\%$.
- Phương sai của chênh lệch trung bình ghép cặp:
  $$\text{Var}(\bar{d}) = \frac{p_{10} + p_{01} - (p_{10} - p_{01})^2}{n_{\text{elig}}} \le \frac{0,04}{680} \approx 0,0000588$$
- Sai số chuẩn của hiệu ghép cặp:
  $$SE(\bar{d}) \approx \sqrt{0,0000588} \approx 0,00767 \text{ (tức } 0,77\%)$$
- Khoảng tin cậy 95% cho chênh lệch ghép cặp có độ rộng chỉ khoảng $\pm 1,5\%$.
- **Đánh giá:** Thiết kế ghép cặp $N = 1.000$ có sức mạnh thống kê rất lớn, cho phép phát hiện sự vượt trội giữa các cơ chế ngay cả khi mức chênh lệch chỉ từ $1,5\% - 2,0\%$.

### 3.4. Nhóm Vote-Escrow ($N = 200$)
- Với $N = 200$ thế giới, số lượt đủ điều kiện dự kiến là $n_{\text{elig}} \approx 140$ và attempted $n_{\text{att}} \approx 74$.
- Sai số chuẩn cho tỷ lệ thành công của VE ($p \approx 14\%$ trên $n_{\text{elig}} = 140$):
  $$SE \approx \sqrt{\frac{0,14 \times 0,86}{140}} \approx 0,0293 \implies ME_{95\%} \approx 5,7\%$$
- Quy mô 200 thế giới đảm bảo khảo sát đầy đủ phổ đa dạng của thời gian khóa và lượng MANA mà không gây lãng phí tài nguyên tính toán cho một cơ chế mang tính phân tích độc lập.

---

## 4. KẾT LUẬN VỀ QUY MÔ THÍ NGHIỆM

1. Quy mô $N = 1.000$ (MAIN) và $N = 200$ (VE) là tối ưu về mặt khoa học, đảm bảo sai số biên của chỉ tiêu chính $\le 2\%$, sai số hiệu ghép cặp $< 1\%$, đáp ứng trọn vẹn yêu cầu xuất bản học thuật Cấp A.
2. Không cần thiết và không có cơ sở lý thuyết để mở rộng lên 4.612 thế giới, vì việc tăng gấp 4,6 lần cỡ mẫu chỉ giảm sai số biên thêm khoảng $0,9\%$ trong khi tăng tải tính toán và không giải quyết được bất định mô hình bản chất của Cấp A.
3. Toàn bộ thiết kế cỡ mẫu này được chốt cứng và mã hóa vào `MC_MAIN_CONTRACT.json`.
