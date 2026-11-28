# PHÂN TÍCH BẤT ĐỊNH THỐNG KÊ VÀ ĐỐI CHIẾU GHÉP CẶP (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Thống kê mô phỏng, suy diễn ghép cặp theo đơn vị world (Paired World-Level Analysis) và Bootstrap phi tham số 10.000 lần lặp.

---

## 1. NGUYÊN TẮC SUY DIỄN GHÉP CẶP VÀ ĐƠN VỊ THỐNG KÊ

Trong nghiên cứu ABM này, mỗi thế giới mô phỏng $i$ ($i = 1, \dots, N$) được khởi tạo với một cấu hình tác tử, số dư VP, phân phối thỏa dụng và kịch bản tấn công duy nhất. Cả ba cơ chế biểu quyết:
- Token-Weighted ($TW$)
- Quadratic Voting ($QV$)
- Capping ($CAP$)

được thực thi độc lập trên **cùng một thế giới $i$ đó** thông qua phép sao chép sâu (`deepcopy`) bảo toàn nguyên vẹn mọi hạt giống ngẫu nhiên.

### Quy tắc phương pháp luận bắt buộc:
1. **Không coi các lượt cơ chế là độc lập:** Ba kết quả $(y_{\text{TW}, i}, y_{\text{QV}, i}, y_{\text{CAP}, i})$ trên cùng một thế giới $i$ có tương quan nội tại rất cao (cùng đối mặt với một liên minh cử tri và một kẻ tấn công cụ thể). Tuyệt đối không áp dụng các kiểm định hai mẫu độc lập (như Student's t-test độc lập hay Chi-square independence).
2. **Đơn vị phân tích ghép cặp:** Chỉ số chênh lệch được tính toán trực tiếp trên từng thế giới:
   $$d_{m_1 - m_2, i} = y_{m_1, i} - y_{m_2, i} \in \{-1, 0, +1\}$$
   Chênh lệch trung bình ghép cặp:
   $$\bar{d}_{m_1 - m_2} = \frac{1}{n} \sum_{i=1}^n d_{m_1 - m_2, i} = R_{m_1} - R_{m_2}$$

---

## 2. PHƯƠNG PHÁP BOOTSTRAP GHÉP CẶP PHÂN TẦNG THEO WORLD

Để ước lượng khoảng tin cậy 95% cho tỷ lệ thành công có điều kiện $R_m(p)$ và chênh lệch ghép cặp $\Delta_{m_1 - m_2}(p)$ khi tỷ trọng kịch bản SPLIT thay đổi:

### Thuật toán Bootstrap:
1. Phân chia tập dữ liệu 709 thế giới thành hai tầng (strata):
   - Tầng $\mathcal{S}_{\text{SPLIT}}$ gồm $n_s = 257$ thế giới.
   - Tầng $\mathcal{S}_{\text{OTHER}}$ gồm $n_o = 452$ thế giới.
2. Trong mỗi lần lặp $b = 1, \dots, B$ ($B = 10.000$, hạt giống cố định `4302029`):
   - Rút mẫu có hoàn lại $n_s$ thế giới từ $\mathcal{S}_{\text{SPLIT}}$ để tạo mẫu bootstrap $\mathcal{S}^*_{\text{SPLIT}, b}$.
   - Rút mẫu có hoàn lại $n_o$ thế giới từ $\mathcal{S}_{\text{OTHER}}$ để tạo mẫu bootstrap $\mathcal{S}^*_{\text{OTHER}, b}$.
   - Tính toán tỷ lệ thành công có điều kiện của từng cơ chế trong từng tầng: $R^*_{m, \text{SPLIT}, b}$ và $R^*_{m, \text{OTHER}, b}$.
   - Với mỗi mốc $p \in [0, 1]$, tính tỷ lệ tái trọng số:
     $$R^*_m(p, b) = p \cdot R^*_{m, \text{SPLIT}, b} + (1 - p) \cdot R^*_{m, \text{OTHER}, b}$$
     $$\Delta^*_{m_1 - m_2}(p, b) = R^*_{m_1}(p, b) - R^*_{m_2}(p, b)$$
3. Xác định khoảng tin cậy 95% theo phân vị mẫu thực nghiệm: Phân vị thứ 2,5% (cận dưới) và 97,5% (cận trên).

---

## 3. BẢNG TỔNG HỢP KHOẢNG TIN CẬY 95% THEO TỪNG MỐC KHẢO SÁT

| Tham số / Kịch bản | Cơ chế / So sánh | Ước lượng điểm | Khoảng tin cậy Bootstrap 95% | Ý nghĩa thống kê ở mức $\alpha = 0,05$ |
|---|---|---:|:---:|---|
| **$p = 0,0\%$** (Không có SPLIT) | $R_{\text{TW}}$ | 3,76% | [2,2%; 5,5%] | Mức nền phòng thủ trước các đòn thông thường |
| | $R_{\text{QV}}$ | 3,54% | [2,0%; 5,3%] | Không khác biệt có ý nghĩa với TW |
| | $R_{\text{CAP}}$ | 3,76% | [2,2%; 5,5%] | Bằng TW tuyệt đối |
| | **$\Delta_{\text{QV - TW}}$** | **-0,22%** | **[-1,3%; +0,7%]** | **Khoảng tin cậy chứa 0 $\implies$ Không có sự khác biệt** |
| | **$\Delta_{\text{CAP - TW}}$** | **0,00%** | **[-1,1%; +1,1%]** | **Khoảng tin cậy chứa 0 $\implies$ Không có sự khác biệt** |
| **$p = 25,0\%$** | $R_{\text{TW}}$ | 2,82% | [1,6%; 4,2%] | TW duy trì phòng thủ tốt |
| | $R_{\text{QV}}$ | 4,50% | [3,0%; 6,2%] | QV bắt đầu suy yếu rõ rệt |
| | **$\Delta_{\text{QV - TW}}$** | **+1,68%** | **[+0,6%; +2,8%]** | **Cận dưới > 0 $\implies$ QV bị thao túng nhiều hơn TW** |
| **$p = 36,2\%$** (Mốc cơ sở 4.3) | $R_{\text{TW}}$ | 2,40% | [1,4%; 3,5%] | Kết quả gốc Mục 4.3 |
| | $R_{\text{QV}}$ | 4,94% | [3,5%; 6,6%] | Kết quả gốc Mục 4.3 |
| | **$\Delta_{\text{QV - TW}}$** | **+2,54%** | **[+1,3%; +3,9%]** | **Ý nghĩa thống kê rất cao ($p < 0,001$)** |
| | **$\Delta_{\text{CAP - TW}}$** | **+2,68%** | **[+1,3%; +4,2%]** | **Ý nghĩa thống kê rất cao ($p < 0,001$)** |
| **Điểm chuyển thứ tự ($p^*$)** | Điểm giải tích | **2,91%** | **[-12,1%; +15,3%]** | **Độ bất định lớn do biến cố thành công hiếm gặp** |

---

## 4. DIỄN GIẢI THỐNG KÊ NGHIÊM CẨN

1. **Vấn đề kích thước mẫu của biến cố hiếm (Rare Event Sample Size):**
   Mặc dù tổng số thế giới là 709, số ca bị thao túng thành công chỉ dao động từ 15 đến 36 ca tùy cơ chế. Điều này tạo ra độ rộng nhất định cho các khoảng tin cậy. Nghiên cứu công bố đầy đủ cận trên và cận dưới thay vì chỉ nhấn mạnh ước lượng điểm.
2. **Không kết luận tương đương võ đoán:**
   Tại mốc $p = 0\%$, việc khoảng tin cậy $[-1,3\%; +0,7\%]$ chứa số 0 cho phép kết luận rằng **dữ liệu mô phỏng không cung cấp bằng chứng thống kê để khẳng định QV hay Capping ưu việt hơn Token-Weighted** khi không có hành vi chia ví.
3. **Tính chắc chắn của kết luận khi $p \ge 20\%$:**
   Khi tỷ trọng kịch bản chia ví vượt quá 20%, toàn bộ dải tin cậy 95% của chênh lệch $\Delta_{\text{QV - TW}}$ đều nằm hoàn toàn ở miền dương (cận dưới $> 0$). Khi đó, kết luận Token-Weighted an toàn hơn Quadratic Voting trước đòn tấn công Sybil có độ tin cậy thống kê vượt trội.
