# PHÂN TÍCH ĐỘ NHẠY THEO TỶ TRỌNG KỊCH BẢN CHIA VÍ SYBIL (LOẠI A)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái trọng số có điều kiện (Conditional Reweighting) trên 709 thế giới đủ điều kiện của đợt Monte Carlo Mục 4.3 kết hợp Bootstrap ghép cặp 10.000 lần lặp.

---

## 1. NỀN TẢNG PHƯƠNG PHÁP VÀ MÔ HÌNH TOÁN HỌC

Trong đợt thực nghiệm Monte Carlo Mục 4.3, không gian mẫu gồm 709 thế giới đủ điều kiện khả thi được phân chia thành hai nhóm riêng biệt:
1. **Phân nhóm phân tách ví Sybil (SPLIT):** Gồm 257 thế giới, trong đó tác tử là người đề xuất có thông tin nội bộ (Informed Proposer), chủ động chia số dư ví lớn thành 4 ví trước thời điểm snapshot.
2. **Phân nhóm các kịch bản còn lại (OTHER - Gồm SWITCH, BRIBE_E, MOBILIZE):** Gồm 452 thế giới, trong đó tác tử phản ứng sau khi đề xuất đã được công bố công khai.

Tỷ lệ thành công có điều kiện quan sát được từ dữ liệu gốc:

| Phân nhóm kịch bản | Mẫu số ($n$) | Số ca thành công TW ($k$) | Tỷ lệ thành công TW ($R_{\text{TW}}$) | Số ca thành công QV ($k$) | Tỷ lệ thành công QV ($R_{\text{QV}}$) | Số ca thành công CAP ($k$) | Tỷ lệ thành công CAP ($R_{\text{CAP}}$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **SPLIT** (Chia ví Sybil) | 257 | 0 | **0,000%** | 19 | **7,393%** | 19 | **7,393%** |
| **OTHER** (Các họ còn lại) | 452 | 17 | **3,761%** | 16 | **3,540%** | 17 | **3,761%** |
| **Tổng thể Mục 4.3** | 709 | 17 | **2,398%** | 35 | **4,937%** | 36 | **5,078%** |

Đặt $p \in [0, 1]$ là tỷ trọng cơ hội thuộc họ SPLIT trong toàn bộ các cơ hội đủ điều kiện. Tỷ lệ thành công của cơ chế $m \in \{\text{TW}, \text{QV}, \text{CAP}\}$ được mô tả bởi hàm tái trọng số tuyến tính:
$$R_m(p) = p \cdot R_{m,\text{SPLIT}} + (1 - p) \cdot R_{m,\text{OTHER}}$$

Đây là phép biến đổi toán học phân tích cấu trúc trên dữ liệu đã thu thập, không tạo ra hành vi mô phỏng mới.

---

## 2. BẢNG KẾT QUẢ TÁI TRỌNG SỐ TẠI CÁC MỐC CHUẨN

Bảng tổng hợp tỷ lệ thành công và chênh lệch ghép cặp kèm khoảng tin cậy Bootstrap 95% (10.000 lần lặp, lấy mẫu lại theo đơn vị world):

| Tỷ trọng SPLIT ($p$) | TW Thành công ($R_{\text{TW}}$) [95% CI] | QV Thành công ($R_{\text{QV}}$) [95% CI] | CAP Thành công ($R_{\text{CAP}}$) [95% CI] | Chênh lệch ($QV - TW$) [95% CI] | Chênh lệch ($CAP - TW$) [95% CI] | Thứ tự an toàn (Từ tốt nhất đến kém nhất) |
|---|---|---|---|---|---|---|
| **$p = 0,0\%$** (Không có SPLIT) | **3,76%** [2,2%; 5,5%] | **3,54%** [2,0%; 5,3%] | **3,76%** [2,2%; 5,5%] | **-0,22%** [-1,3%; +0,7%] | **0,00%** [-1,1%; +1,1%] | $\text{QV} \approx \text{TW} \approx \text{CAP}$ (Không khác biệt có ý nghĩa) |
| **$p = 2,9\%$** (Điểm chuyển thứ tự) | **3,65%** [2,1%; 5,4%] | **3,65%** [2,1%; 5,4%] | **3,87%** [2,3%; 5,6%] | **0,00%** [-1,0%; +0,9%] | **+0,21%** [-0,8%; +1,3%] | $\text{TW} = \text{QV} > \text{CAP}$ |
| **$p = 10,0\%$** | **3,38%** [2,0%; 5,0%] | **3,93%** [2,4%; 5,6%] | **4,12%** [2,6%; 5,8%] | **+0,54%** [-0,4%; +1,5%] | **+0,74%** [-0,2%; +1,7%] | $\text{TW} > \text{QV} \approx \text{CAP}$ |
| **$p = 20,0\%$** | **3,01%** [1,8%; 4,4%] | **4,31%** [2,8%; 6,0%] | **4,49%** [3,0%; 6,2%] | **+1,30%** [+0,3%; +2,3%] | **+1,48%** [+0,4%; +2,5%] | $\text{TW} > \text{QV} > \text{CAP}$ (TW an toàn hơn có ý nghĩa) |
| **$p = 25,0\%$** | **2,82%** [1,6%; 4,2%] | **4,50%** [3,0%; 6,2%] | **4,67%** [3,2%; 6,4%] | **+1,68%** [+0,6%; +2,8%] | **+1,85%** [+0,7%; +3,0%] | $\text{TW} > \text{QV} > \text{CAP}$ |
| **$p = 36,2\%$** (Mốc cơ sở Mục 4.3) | **2,40%** [1,4%; 3,5%] | **4,94%** [3,5%; 6,6%] | **5,08%** [3,7%; 6,8%] | **+2,54%** [+1,3%; +3,9%] | **+2,68%** [+1,3%; +4,2%] | $\text{TW} > \text{QV} > \text{CAP}$ |
| **$p = 50,0\%$** | **1,88%** [1,1%; 2,8%] | **5,47%** [3,9%; 7,3%] | **5,58%** [4,1%; 7,4%] | **+3,59%** [+2,0%; +5,3%] | **+3,70%** [+2,1%; +5,4%] | $\text{TW} > \text{QV} > \text{CAP}$ |
| **$p = 75,0\%$** | **0,94%** [0,5%; 1,4%] | **6,43%** [4,4%; 8,8%] | **6,49%** [4,5%; 8,9%] | **+5,49%** [+3,2%; +8,0%] | **+5,55%** [+3,3%; +8,1%] | $\text{TW} > \text{QV} > \text{CAP}$ |
| **$p = 100,0\%$** (Toàn bộ là SPLIT) | **0,00%** [0,0%; 0,0%] | **7,39%** [4,3%; 10,9%] | **7,39%** [4,3%; 10,9%] | **+7,39%** [+4,3%; +10,9%] | **+7,39%** [+4,3%; +10,9%] | $\text{TW}$ miễn nhiễm hoàn toàn với phân tách ví |

---

## 3. XÁC ĐỊNH ĐIỂM CHUYỂN THỨ TỰ (CROSSOVER POINT) VÀ ĐỘ BẤT ĐỊNH

### 3.1. Nghiệm giải tích điểm chuyển thứ tự giữa TW và QV
Phương trình cân bằng tỷ lệ thành công giữa Token-Weighted và Quadratic Voting:
$$R_{\text{TW}}(p^*) = R_{\text{QV}}(p^*)$$
$$(1 - p^*) \frac{17}{452} = p^* \frac{19}{257} + (1 - p^*) \frac{16}{452}$$
$$(1 - p^*) \left(\frac{17 - 16}{452}\right) = p^* \frac{19}{257} \iff \frac{1 - p^*}{452} = p^* \frac{19}{257}$$
$$p^* = \frac{\frac{1}{452}}{\frac{19}{257} + \frac{1}{452}} = \frac{0,002212}{0,073930 + 0,002212} \approx 0,029056 \quad (2,91\%)$$

### 3.2. Đánh giá độ bất định thống kê của điểm chuyển thứ tự
Phương pháp Bootstrap 10.000 lần lặp trên mẫu thế giới cho kết quả:
- **Giá trị trung bình Bootstrap:** $\bar{p}^* = 2,59\%$.
- **Khoảng tin cậy 95% Bootstrap:** $[-12,1\%; +15,3\%]$.

### 3.3. Luận giải ý nghĩa khoa học
1. **Khoảng tin cậy chứa giá trị 0:** Do mẫu số thành công trong nhóm SPLIT tương đối nhỏ (chỉ có 19 ca thành công trên 257 cơ hội), độ bất định mẫu đối với tham số $p^*$ là rất lớn. Khoảng tin cậy bao trùm cả giá trị $0\%$ chỉ ra rằng ta **không thể bác bỏ giả thuyết rằng hai cơ chế có năng lực phòng thủ tương đương nhau tại các mức $p$ rất thấp**.
2. **Ngưỡng nhạy cảm cực kỳ thấp:** Giá trị giải tích $p^* \approx 2,91\%$ cho thấy: Chỉ cần trong không gian quản trị xuất hiện xấp xỉ **3% cơ hội chia ví Sybil có chuẩn bị trước**, Quadratic Voting đã bắt đầu ghi nhận tỷ lệ thao túng thành công cao hơn Token-Weighted.
3. **Capping và Token-Weighted:** Tại $p = 0\%$, cả hai cơ chế có tỷ lệ thành công bằng nhau ($17/452 = 3,76\%$). Với mọi $p > 0\%$, do $R_{\text{CAP,SPLIT}} = 7,39\% > R_{\text{TW,SPLIT}} = 0\%$, Capping luôn có tỷ lệ bị thao túng cao hơn Token-Weighted.

---

## 4. BIỂU DIỄN HÀNH VI ĐỘ ĐƯỜNG CONG TÁI TRỌNG SỐ

Mô tả xu hướng biến thiên của tỷ lệ thành công theo $p$:

```
Tỷ lệ thao túng (%)
 8% ┤                                                   ╭── QV & CAP (7,39%)
    │                                            ╭──────╯
 6% ┤                                    ╭───────╯
    │                             ╭──────╯
 4% ┼─ TW (3,76%) ───────╭────────╯
    │  QV (3,54%) ─╮─────╯
 2% ┤              ╰──────────────────────────────────────────╮
    │                                                         ╰── TW (0,00%)
 0% ┴─────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────
         p=0%      p=10%     p=25%    p=36.2%    p=50%     p=75%    p=100%
                (p*=2.9%)           (Mục 4.3)
```

### Kết luận quan trọng:
- Khi **$p = 0$** (loại bỏ hoàn toàn giả định chia ví Sybil trước snapshot), **không có cơ chế nào vượt trội áp đảo**. Quadratic Voting có số ca bị tấn công ít hơn TW đúng 1 ca trên 452 thế giới (-0,22%), hoàn toàn không có ý nghĩa thống kê ($p > 0,05$).
- Kết luận của Mục 4.3 rằng "Token-Weighted an toàn gấp đôi Quadratic Voting và Capping" là một **kết luận phụ thuộc chặt chẽ vào sự hiện diện của kịch bản phân tách ví Sybil trước snapshot** ($p \ge 20\%$).
