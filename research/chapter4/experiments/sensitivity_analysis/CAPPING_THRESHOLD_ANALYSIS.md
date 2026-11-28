# PHÂN TÍCH ĐỘ NHẠY THEO MỨC TRẦN CAPPING (LOẠI B)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái mô phỏng thực nghiệm (Type B Re-simulation) trên toàn bộ 1.000 thế giới đối chiếu MAIN với 4 mức trần quyền biểu quyết: $\text{cap} \in \{25.000, 50.000, 100.000, 200.000\}$ VP.

---

## 1. MỤC TIÊU VÀ NỀN TẢNG KINH TẾ HỌC CỦA CƠ CHẾ CAPPING

Cơ chế Capping áp dụng hàm giới hạn phi tuyến:
$$w_i = \min(\text{VP}_i, \text{cap})$$

Trong Mục 4.3, mức trần $\text{cap} = 100.000$ VP là một giả định nghiên cứu được thiết lập trước. Thí nghiệm Mục 4.4 kiểm tra tính nhạy cảm của hệ thống quản trị khi di chuyển mức trần trong dải phân phối VP thực nghiệm của các ví cử tri (từ $10.000$ đến $300.000$ VP).

Hai cơ chế tác động xung đột khi thay đổi mức trần Capping:
1. **Hiệu ứng kiềm chế cá voi (Whale Containment Effect):** Khi hạ thấp mức trần, quyền biểu quyết của các ví cá voi lớn bị cắt giảm mạnh, giúp giảm nguy cơ bị chi phối bởi các cuộc tấn công đơn lẻ (như đổi phiếu SWITCH).
2. **Hiệu ứng làm suy yếu cử tri trung thực và khuyến khích Sybil (Honest Disarmament & Sybil Vulnerability):** Khi mức trần quá thấp, các cử tri lớn trung thực bị tước bỏ phần lớn quyền lực biểu quyết. Trong khi đó, kẻ tấn công chủ động phân tách tài sản thành nhiều ví nhỏ nằm ngay dưới mức trần, tạo ra ưu thế áp đảo và dễ dàng lật ngược kết quả biểu quyết.

---

## 2. BẢNG KẾT QUẢ MÔ PHỎNG THỰC NGHIỆM ĐỊNH LƯỢNG

Kết quả thực nghiệm trên toàn bộ 1.000 thế giới đối chiếu MAIN (709 thế giới đủ điều kiện):

| Mức trần Capping (`cap_vp`) | Mẫu số Eligible ($n_{\text{elig}}$) | Lượt kích hoạt ($n_{\text{att}}$) | Tổng ca thành công ($k_{\text{total}}$) | Tỷ lệ thành công tổng thể | Ca thành công SPLIT ($k_{\text{split}}$) | Tỷ lệ thành công họ SPLIT | Ca thành công Không SPLIT ($k_{\text{other}}$) | Tỷ lệ thành công Không SPLIT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **$25.000$ VP** (Trần rất thấp) | 709 | 388 | **75** | **10,58%** | **52** (trên 257) | **20,23%** | **23** (trên 452) | **5,09%** |
| **$50.000$ VP** (Trần trung bình thấp) | 709 | 388 | **59** | **8,32%** | **40** (trên 257) | **15,56%** | **19** (trên 452) | **4,20%** |
| **$100.000$ VP** (Mốc cơ sở Mục 4.3) | 709 | 388 | **36** | **5,08%** | **19** (trên 257) | **7,39%** | **17** (trên 452) | **3,76%** |
| **$200.000$ VP** (Trần cao, sát TW) | 709 | 388 | **22** | **3,10%** | **4** (trên 257) | **1,56%** | **18** (trên 452) | **3,98%** |
| *Đối chứng Token-Weighted (Mục 4.3)* | *709* | *388* | ***17*** | ***2,40%*** | ***0*** *(trên 257)* | ***0,00%*** | ***17*** *(trên 452)* | ***3,76%*** |

---

## 3. PHÂN TÍCH QUY LUẬT BIẾN THIÊN

```
Số ca bị thao túng thành công
 80 ┼── Total: 75 ca
 70 ┤   SPLIT: 52 ca
 60 ┤               ╭── Total: 59 ca
 50 ┤               │   SPLIT: 40 ca
 40 ┤               │
 30 ┤               │               ╭── Total: 36 ca (Mục 4.3)
 20 ┼─ Other: 23 ca ┴─ Other: 19 ca ┼── Other: 17 ca ──╭── Total: 22 ca
 10 ┤                               │   SPLIT: 19 ca   │   Other: 18 ca
  0 ┴───────────────────────────────┴──────────────────┴── SPLIT: 4 ca
               25k                 50k               100k              200k
                                   Mức trần Capping (VP)
```

### 3.1. Nghịch lý của việc hạ thấp mức trần Capping quá mức
Khi mức trần giảm từ $100.000$ VP xuống $25.000$ VP:
- Tổng số ca bị thao túng thành công **tăng vọt hơn gấp đôi**, từ 36 ca lên 75 ca (tỷ lệ thất thủ tăng từ 5,08% lên 10,58%).
- Đóng góp chính vào sự sụp đổ phòng thủ này là **họ tấn công phân tách ví Sybil (SPLIT)**: Số ca thành công tăng phi mã từ 19 ca lên **52 ca** (tỷ lệ thành công đạt 20,23%).
- **Cơ chế kinh tế:** Dải phân phối VP nguồn của các cử tri dao động từ $10.000$ đến $300.000$ VP. Khi áp mức trần $25.000$ VP, hầu hết các cử tri trung thực có số dư lớn bị san phẳng quyền lực xuống còn đúng $25.000$ VP. Trái lại, kẻ tấn công chia nhỏ số dư thành 4 ví phụ (mỗi ví $\le 25.000$ VP) sẽ sở hữu tổng cộng $4 \times 25.000 = 100.000$ VP có hiệu lực, dễ dàng đánh bại các cử tri trung thực đã bị "tước vũ khí".

### 3.2. Hiệu ứng tiệm cận Token-Weighted khi nâng trần lên $200.000$ VP
Khi mức trần tăng lên $200.000$ VP:
- Số ca thành công của họ SPLIT giảm mạnh từ 19 ca xuống chỉ còn **4 ca** (tỷ lệ thành công chỉ còn 1,56%).
- Tổng số ca bị thao túng thành công giảm xuống **22 ca** (so với 17 ca của Token-Weighted).
- **Cơ chế kinh tế:** Ở mức trần $200.000$ VP, đa số các cử tri trung thực giữ trọn vẹn số dư token tự nhiên của mình. Khi kẻ tấn công chia ví thành 4 phần nhỏ (ví dụ từ $280.000$ VP thành 4 ví $70.000$ VP), tổng quyền lực của kẻ tấn công là $280.000$ VP, nhưng giờ đây đối phương cũng giữ nguyên quyền lực tự nhiên của họ chứ không bị trần kiềm chế. Do đó, ưu thế lật ngược kết quả của đòn tấn công Sybil bị suy giảm nghiêm trọng.

### 3.3. Đánh giá tính ổn định ở các họ không phân tách ví
Ở các kịch bản không phân tách ví (SWITCH, BRIBE_E, MOBILIZE), số ca thành công dao động rất hẹp:
- $25.000$ VP: 23 ca (5,09%).
- $50.000$ VP: 19 ca (4,20%).
- $100.000$ VP: 17 ca (3,76%).
- $200.000$ VP: 18 ca (3,98%).
Điều này chứng minh rằng đối với các đòn tấn công mua chuộc hoặc vận động cử tri, việc điều chỉnh mức trần Capping không tạo ra sự biến động mang tính đột phá về khả năng phòng thủ.

---

## 4. BÀI HỌC VỀ THIẾT KẾ CƠ CHẾ QUẢN TRỊ DAO

1. **Không tồn tại một mức trần Capping tối ưu tuyệt đối mà không gắn với cơ chế chống Sybil:** Nếu hạ trần để chống cá voi, DAO vô tình tạo ra "mảnh đất màu mỡ" cho các đòn tấn công chia ví Sybil. Nếu nâng trần để chống Sybil, cơ chế Capping lại dần thoái hóa trở về Token-Weighted thông thường.
2. **Khuyến nghị chính sách cho Decentraland DAO:** Mức trần $100.000$ VP trong Mục 4.3 nằm ở vùng chuyển tiếp cân bằng tương đối. Tuy nhiên, nếu không đi kèm với giải pháp xác thực danh tính để ngăn chặn việc tạo ví phụ, việc áp dụng Capping đơn lẻ luôn mang lại rủi ro bị thao túng cao hơn so với Token-Weighted.
