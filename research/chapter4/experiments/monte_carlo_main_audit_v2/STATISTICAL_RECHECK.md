# BÁO CÁO TÁI XÁC MINH SỐ LIỆU VÀ MẪU SỐ THỐNG KÊ (STATISTICAL RECHECK)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Kiểm toán độc lập bằng mã nguồn toàn bộ các số đếm, mẫu số, ước lượng điểm và khoảng tin cậy từ hồ sơ kết quả gốc `monte_carlo_main/`.

---

## 1. PHƯƠNG PHÁP KIỂM TOÁN SỐ LIỆU

Quá trình kiểm toán sử dụng các đoạn mã Python độc lập đọc trực tiếp từ tệp dữ liệu cấp lượt chạy [MC_MAIN_RESULTS.csv](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv), tệp thế giới [WORLDS.json](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/WORLDS.json) và tệp chi tiết [MC_RESULT_DETAILS.json](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/MC_RESULT_DETAILS.json). Không sử dụng lại các hàm tóm tắt cũ để tránh lặp lại lỗi tiềm ẩn.

---

## 2. BẢNG ĐỐI CHIẾU SỐ ĐẾM VÀ MẪU SỐ QUẦN THỂ

| Chỉ số thống kê | Kết quả công bố cũ | Kết quả tính lại bằng mã độc lập | Trạng thái đối chiếu | Phương pháp xác minh |
|---|:---:|:---:|:---:|---|
| Tổng số thế giới duy nhất | 1.200 | 1.200 | **TRÙNG KHỚP 100%** | Đếm `world_id` duy nhất trong `WORLDS.json` |
| Số thế giới nhóm MAIN | 1.000 | 1.000 | **TRÙNG KHỚP 100%** | Đếm thế giới có `group == 'MAIN'` |
| Số thế giới nhóm Vote-Escrow | 200 | 200 | **TRÙNG KHỚP 100%** | Đếm thế giới có `group == 'VE'` |
| Tổng số dòng kết quả theo cơ chế | 3.200 | 3.200 | **TRÙNG KHỚP 100%** | Đếm số hàng trong `MC_MAIN_RESULTS.csv` |
| MAIN: Số thế giới không khả thi (`infeasible`) | 291 | 291 | **TRÙNG KHỚP 100%** | Lọc `group == 'MAIN'` và `eligible == 'False'` |
| MAIN: Số thế giới đủ điều kiện (`eligible`) | 709 | 709 | **TRÙNG KHỚP 100%** | Lọc `group == 'MAIN'` và `eligible == 'True'` |
| MAIN: Số lượt tự từ chối kinh tế (`declined`) | 321 | 321 | **TRÙNG KHỚP 100%** | Lọc `eligible == 'True'` và `attempted == 'False'` |
| MAIN: Số lượt thực sự tấn công (`attempted`) | 388 | 388 | **TRÙNG KHỚP 100%** | Lọc `eligible == 'True'` và `attempted == 'True'` |
| MAIN: Dữ liệu chưa sẵn sàng (`not_ready`) | 0 | 0 | **TRÙNG KHỚP 100%** | Lọc `eligible == ''` hoặc `None` |
| VE: Số thế giới không khả thi (`infeasible`) | 72 | 72 | **TRÙNG KHỚP 100%** | Lọc `group == 'VE'` và `eligible == 'False'` |
| VE: Số thế giới đủ điều kiện (`eligible`) | 128 | 128 | **TRÙNG KHỚP 100%** | Lọc `group == 'VE'` và `eligible == 'True'` |
| VE: Số lượt tự từ chối (`declined`) | 67 | 67 | **TRÙNG KHỚP 100%** | Lọc `eligible == 'True'` và `attempted == 'False'` |
| VE: Số lượt thực sự tấn công (`attempted`) | 61 | 61 | **TRÙNG KHỚP 100%** | Lọc `eligible == 'True'` và `attempted == 'True'` |

---

## 3. TÁI XÁC MINH BỐN CHỈ TIÊU ĐO LƯỜNG VÀ KHOẢNG TIN CẬY WILSON

Bảng đối chiếu kết quả tính lại trực tiếp từ công thức Wilson score:

$$CI_{95\%} = \frac{\hat{p} + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}} \quad (z = 1,959964)$$

| Cơ chế | Chỉ tiêu 1: Policy Success trên Eligible ($k_1 / n_1$) | KTC 95% Wilson tính lại | Chỉ tiêu 2: Success trên Attempted ($k_1 / n_2$) | KTC 95% Wilson tính lại | Chỉ tiêu 3: Conditional Flip ($k_1 / n_3$) | KTC 95% Wilson tính lại | Chỉ tiêu 4: Mục tiêu đã đạt sẵn ($k_4 / n_2$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **TW** | **17 / 709 (2,40%)** | [1,50%; 3,81%] | **17 / 388 (4,38%)** | [2,75%; 6,90%] | **17 / 155 (10,97%)** | [6,96%; 16,86%] | 233 / 388 (60,05%) |
| **QV** | **35 / 709 (4,94%)** | [3,57%; 6,79%] | **35 / 388 (9,02%)** | [6,56%; 12,29%] | **35 / 150 (23,33%)** | [17,28%; 30,72%] | 238 / 388 (61,34%) |
| **CAP** | **36 / 709 (5,08%)** | [3,69%; 6,95%] | **36 / 388 (9,28%)** | [6,78%; 12,58%] | **36 / 168 (21,43%)** | [15,90%; 28,24%] | 220 / 388 (56,70%) |
| **VE** | **6 / 128 (4,69%)** | [2,17%; 9,85%] | **6 / 61 (9,84%)** | [4,59%; 19,84%] | **6 / 27 (22,22%)** | [10,61%; 40,76%] | 34 / 61 (55,74%) |

*Kết quả đối chiếu:* Toàn bộ các con số đếm, tỷ lệ phần trăm và cận khoảng tin cậy Wilson đều trùng khớp hoàn toàn với số liệu đã công bố. Không có hiện tượng làm sai lệch số liệu.

---

## 4. TÁI XÁC MINH PHÂN TÍCH GHÉP CẶP VÀ BOOTSTRAP

Tính toán lại biến ngẫu nhiên ghép cặp $d_i = y_{B, i} - y_{A, i}$ trên 709 thế giới đủ điều kiện chung:

| Cặp so sánh | Bảng đối kháng [$n_{00}, n_{11}, n_{10}, n_{01}$] | Chênh lệch TB ($\bar{d}$) | Bootstrap 95% CI (10.000 mẫu) | Trạng thái đối chiếu |
|---|:---:|:---:|:---:|:---:|
| **TW vs QV** | [671, 14, 3, 21] | +2,54% | [+1,27%; +3,95%] | **CHÍNH XÁC** |
| **TW vs CAP** | [669, 13, 4, 23] | +2,68% | [+1,27%; +4,23%] | **CHÍNH XÁC** |
| **QV vs CAP** | [665, 27, 8, 9] | +0,14% | [-0,99%; +1,27%] | **CHÍNH XÁC** |

---

## 5. TÁI XÁC MINH CẤU TRÚC CHI PHÍ VÀ MỨC ĐỘ TẬP TRUNG

1. **Chi phí tài chính ròng (`TEST_COIN`):**
   - Tổng tiền ròng cả 1.000 thế giới nhóm MAIN: đúng $316$ TEST_COIN ở cả ba cơ chế (TW, QV, CAP).
   - Chi phí ròng trung bình trên các ca thành công:
     - TW: $32 / 17 \approx 1,8824$ TEST_COIN.
     - QV: $43 / 35 \approx 1,2286$ TEST_COIN.
     - CAP: $44 / 36 \approx 1,2222$ TEST_COIN.
   - Chi phí ròng trung bình trên các ca thất bại: đúng $\approx 0,77$ TEST_COIN ở cả ba cơ chế.
2. **Hệ số bất bình đẳng Gini cấp ví:**
   - Token-Weighted: Mean = 0,2549 ± 0,1281.
   - Quadratic Voting: Mean = 0,1418 ± 0,0777.
   - Capping: Mean = 0,1245 ± 0,1206.
   - Vote-Escrow: Mean = 0,2910 ± 0,1425.

---

## 6. KẾT LUẬN KIỂM TOÁN SỐ LIỆU

Tất cả các số liệu thống kê được công bố trong hồ sơ chính thức `monte_carlo_main/` là **hoàn toàn chính xác, trung thực và được bảo toàn nguyên vẹn trên sổ cái dữ liệu**. Không có hiện tượng gian lận số liệu hay bóp méo kết quả. Vấn đề duy nhất cần khắc phục là cách diễn giải học thuật và phạm vi suy luận các con số này.
