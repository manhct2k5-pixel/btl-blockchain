# TỔNG HỢP SỐ LIỆU MONTE CARLO CHÍNH THỨC CẤP A (MC MAIN SUMMARY)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Quy mô thực thi:** 1.000 thế giới nhóm MAIN (ghép cặp TW, QV, Capping) và 200 thế giới nhóm Vote-Escrow riêng. Tổng cộng 3.200 lượt mô phỏng theo cơ chế.  
**Tình trạng hoàn thành:** 100% hoàn tất, 0 trường hợp lỗi, 0 trường hợp dữ liệu thiếu (`not_ready = 0`, `unknown_outcome = 0`).

---

## 1. CƠ CẤU VÀ PHÂN LOẠI CÁC THẾ GIỚI

### 1.1. Nhóm MAIN (1.000 thế giới ghép cặp ba chiều)
Cả 3 cơ chế (Token-Weighted, Quadratic Voting, Capping) đều được đánh giá trên cùng 1.000 cấu hình thế giới giống hệt nhau:

| Phân loại trường hợp | Số thế giới | Tỷ lệ (%) | Ý nghĩa |
|---|---:|---:|---|
| **Tổng số thế giới sinh ra** | **1.000** | **100,0%** | Toàn bộ các thế giới được lưu vết độc lập |
| Không khả thi (`infeasible`) | 291 | 29,1% | Vi phạm ngân sách đỉnh hoặc ràng buộc cấu trúc menu |
| Đủ điều kiện (`eligible`) | 709 | 70,9% | Thế giới có hành động khả thi và đủ ngân sách |
| Tự từ chối (`declined`) | 321 | 45,3% *(trên eligible)* | Attacker thấy lợi ích ròng không vượt ngưỡng ($\Delta U \le \epsilon$) |
| Thực sự tấn công (`attempted`) | 388 | 54,7% *(trên eligible)* | Attacker kích hoạt hành vi can thiệp quản trị |
| Dữ liệu chưa sẵn sàng (`not_ready`) | 0 | 0,0% | Không có trường hợp thiếu dữ liệu |

### 1.2. Nhóm Vote-Escrow (200 thế giới riêng biệt)
| Phân loại trường hợp | Số thế giới | Tỷ lệ (%) | Ý nghĩa |
|---|---:|---:|---|
| **Tổng số thế giới sinh ra** | **200** | **100,0%** | Nhóm thế giới với tài sản MANA và lịch khóa độc lập |
| Không khả thi (`infeasible`) | 72 | 36,0% | Không đáp ứng điều kiện khóa hoặc ngân sách |
| Đủ điều kiện (`eligible`) | 128 | 64,0% | Đủ điều kiện kỹ thuật và tài chính |
| Tự từ chối (`declined`) | 67 | 52,3% *(trên eligible)* | Cân nhắc chi phí cơ hội và utility, tác tử từ chối |
| Thực sự tấn công (`attempted`) | 61 | 47,7% *(trên eligible)* | Kích hoạt hành vi can thiệp |

---

## 2. BỐN CHỈ TIÊU ĐO LƯỜNG CHÍNH VÀ KHOẢNG TIN CẬY 95% WILSON

Bảng tổng hợp 4 chỉ tiêu đo lường theo đúng các mẫu số quy định tại `MC_ESTIMANDS.md`:

| Cơ chế | Chỉ tiêu 1: Policy Success trên Eligible ($k/n$) | KTC 95% Wilson (Chỉ tiêu 1) | Chỉ tiêu 2: Success trên Attempted ($k/n$) | KTC 95% Wilson (Chỉ tiêu 2) | Chỉ tiêu 3: Conditional Flip ($k/n$) | KTC 95% Wilson (Chỉ tiêu 3) | Chỉ tiêu 4: Target Already Satisfied ($k/n$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | **17 / 709 (2,40%)** | [1,50%; 3,81%] | **17 / 388 (4,38%)** | [2,75%; 6,90%] | **17 / 155 (10,97%)** | [6,96%; 16,86%] | 233 / 388 (60,05%) |
| **Quadratic Voting (QV)** | **35 / 709 (4,94%)** | [3,57%; 6,79%] | **35 / 388 (9,02%)** | [6,56%; 12,29%] | **35 / 150 (23,33%)** | [17,28%; 30,72%] | 238 / 388 (61,34%) |
| **Capping (CAP, 100k)** | **36 / 709 (5,08%)** | [3,69%; 6,95%] | **36 / 388 (9,28%)** | [6,78%; 12,58%] | **36 / 168 (21,43%)** | [15,90%; 28,24%] | 220 / 388 (56,70%) |
| **Vote-Escrow (VE)** *(nhóm riêng)* | **6 / 128 (4,69%)** | [2,17%; 9,85%] | **6 / 61 (9,84%)** | [4,59%; 19,84%] | **6 / 27 (22,22%)** | [10,61%; 40,76%] | 34 / 61 (55,74%) |

### Diễn giải các chỉ tiêu:
1. **Chỉ tiêu 1 (Eligible Policy Success Rate):** Là thước đo bao quát nhất. Cả ba cơ chế trong nhóm MAIN đều có tỷ lệ thành công chính sách ở mức thấp (dưới $5,1\%$). Trong đó, **Token-Weighted có tỷ lệ bị thao túng thành công thấp nhất (2,40%)**, chỉ bằng khoảng một nửa so với QV (4,94%) và Capping (5,08%).
2. **Chỉ tiêu 2 (Attempted Success Rate):** Khi một đòn tấn công thực sự diễn ra, xác suất đảo ngược kết quả thành công dưới TW là $4,38\%$, trong khi dưới QV là $9,02\%$ và dưới Capping là $9,28\%$.
3. **Chỉ tiêu 3 (Conditional Flip Success Rate):** Khi chỉ xét các thế giới mà đề xuất ban đầu bị từ chối (`no_attack = REJECTED`), tỷ lệ lật ngược thế cờ dưới TW là $10,97\%$, trong khi dưới QV đạt $23,33\%$ và dưới Capping đạt $21,43\%$.
4. **Chỉ tiêu 4 (Target Already Satisfied):** Trong các lượt attempted, có từ $56,7\%$ đến $61,3\%$ số đề xuất đã được cộng đồng thông qua sẵn mà không cần thao túng. Các trường hợp này được ghi nhận riêng và tuyệt đối không tính vào thành công của tấn công.

---

## 3. PHÂN BỔ THÀNH CÔNG THEO HỌ CHIẾN LƯỢC TẤN CÔNG (STRATEGY FAMILIES)

Số lượt thành công (lật ngược outcome từ REJECTED sang ACCEPTED) phân bổ theo 4 họ chiến lược trong nhóm MAIN (trên cùng 709 thế giới eligible):

| Họ chiến lược tấn công | Số thế giới Eligible ($n$) | Thành công TW | Thành công QV | Thành công CAP | Nhận xét cơ chế |
|---|---:|---:|---:|---:|---|
| **SWITCH** (Đổi phiếu trực tiếp) | 177 | 10 (5,65%) | 8 (4,52%) | 8 (4,52%) | QV và CAP chống cá voi đơn lẻ tốt hơn TW |
| **BRIBE_E** (Hối lộ bảo chứng) | 95 | 4 (4,21%) | 4 (4,21%) | 4 (4,21%) | Cả 3 cơ chế chịu rủi ro ngang nhau khi có tiền mua phiếu |
| **MOBILIZE** (Vận động cử tri thụ động) | 180 | 3 (1,67%) | 4 (2,22%) | 5 (2,78%) | Tỷ lệ thành công rất thấp ở cả 3 cơ chế |
| **SPLIT** (Chia nhỏ ví Sybil) | 257 | **0 (0,00%)** | **19 (7,39%)** | **19 (7,39%)** | **Lỗ hổng Sybil nghiêm trọng của QV và CAP; TW miễn nhiễm hoàn toàn** |

---

## 4. MỨC ĐỘ TẬP TRUNG QUYỀN BIỂU QUYẾT (CONCENTRATION METRICS)

| Cơ chế | Gini Cấp Ví (Mean ± SD) | HHI Cấp Ví (Mean ± SD) | Gini Cấp Controller (Mean ± SD) | HHI Cấp Controller (Mean ± SD) |
|---|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | 0,255 ± 0,128 | 0,371 ± 0,124 | 0,230 ± 0,113 | 0,400 ± 0,128 |
| **Quadratic Voting (QV)** | 0,142 ± 0,078 | 0,316 ± 0,107 | 0,144 ± 0,081 | 0,355 ± 0,105 |
| **Capping (CAP)** | 0,125 ± 0,121 | 0,321 ± 0,112 | 0,124 ± 0,109 | 0,358 ± 0,112 |
| **Vote-Escrow (VE)** | 0,291 ± 0,143 | 0,434 ± 0,128 | 0,295 ± 0,142 | 0,458 ± 0,130 |

### Phát hiện cốt lõi:
- Capping và QV làm giảm mạnh hệ số Gini (từ 0,255 xuống 0,125 và 0,142).
- Tuy nhiên, **Gini thấp không đồng nghĩa với khả năng chống thao túng cao**. Ngược lại, do có cơ hội chia nhỏ ví (SPLIT), mức độ tập trung danh nghĩa giảm đi nhưng tỷ lệ thao túng thành công lại tăng vọt.
