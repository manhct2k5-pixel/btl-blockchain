# PHÂN TÍCH CHI PHÍ VÀ THỜI GIAN THỰC HIỆN (MC COST & TIME ANALYSIS)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Định lượng hóa tách bạch chi phí tài chính, chi phí lợi ích và động học thời gian mô phỏng theo từng trạng thái kết quả.

---

## 1. NGUYÊN TẮC HẠCH TOÁN CHI PHÍ KHOA HỌC

Trong mô hình hóa kinh tế học trò chơi và quản trị phi tập trung, việc gộp chung tiền mặt và điểm thỏa dụng vào một chỉ số duy nhất là một sai lầm phương pháp luận nghiêm trọng. Nghiên cứu tuân thủ nguyên tắc tách bạch tuyệt đối hai hệ quy chiếu:

1. **Chi phí tài chính (Financial Costs):** Đo lường bằng đơn vị tiền tệ chuẩn hóa `TEST_COIN`. Đây là dòng tiền thực tế dịch chuyển trên sổ cái kế toán tài nguyên (`ResourceLedger`), tuân thủ định luật bảo toàn dòng tiền.
2. **Chi phí lợi ích và cơ hội (Utility Costs):** Đo lường bằng đơn vị điểm thỏa dụng chủ quan `CHI_i` của từng tác tử. Thỏa dụng là thước đo sở thích cá nhân, **tuyệt đối không được cộng gộp liên cá nhân (no interpersonal welfare aggregation) và không được quy đổi tùy tiện sang USD hay tiền mặt.**

---

## 2. PHÂN TÍCH CHI PHÍ TÀI CHÍNH (ĐƠN VỊ: TEST_COIN)

Dữ liệu kế toán từ 1.000 thế giới nhóm MAIN và 200 thế giới nhóm Vote-Escrow:

### 2.1. Cấu trúc dòng tiền tổng thể
| Chỉ số dòng tiền (TEST_COIN) | Token-Weighted (TW) | Quadratic Voting (QV) | Capping (CAP) | Vote-Escrow (VE) *(nhóm riêng)* |
|---|---:|---:|---:|---:|
| Tổng tiền chuyển giao thực tế (`paid`) | 146 | 146 | 146 | 35 |
| Tổng phí giao dịch / thiết lập (`fees`) | 170 | 170 | 170 | 25 |
| **Tổng chi phí tiền mặt ròng (`cash_expense`)** | **316** | **316** | **316** | **60** |
| Bảo chứng đỉnh tối đa (`max_peak_escrow`) | 12 | 12 | 12 | 12 |
| Tổng tiền bảo chứng được hoàn lại (`refund`) | 100 | 100 | 100 | 51 |

*Ghi chú bảo toàn tiền tệ:* Tại mọi lượt mô phỏng, phương trình bảo toàn luôn được nghiệm đúng:
$$\text{peak\_escrow} = \text{paid} + \text{refund}$$
$$\text{cash\_expense} = \text{paid} + \text{external\_fees}$$

### 2.2. Chi phí tài chính theo phân nhóm kết quả (Success, Failure, Declined)

| Cơ chế | Trạng thái kết quả | Số lượt ($n$) | Tổng tiền ròng (TEST_COIN) | Tiền ròng TB / lượt (TEST_COIN) | Tiền trả hối lộ TB | Phí TB / lượt |
|---|---|---:|---:|---:|---:|---:|
| **Token-Weighted (TW)** | Tự từ chối (`declined`) | 321 | 0 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 371 | 284 | 0,77 | 0,33 | 0,44 |
| | **Tấn công thành công (`success`)** | **17** | **32** | **1,88** | **1,47** | **0,41** |
| **Quadratic Voting (QV)** | Tự từ chối (`declined`) | 321 | 0 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 353 | 273 | 0,77 | 0,34 | 0,43 |
| | **Tấn công thành công (`success`)** | **35** | **43** | **1,23** | **0,71** | **0,51** |
| **Capping (CAP)** | Tự từ chối (`declined`) | 321 | 0 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 352 | 272 | 0,77 | 0,34 | 0,43 |
| | **Tấn công thành công (`success`)** | **36** | **44** | **1,22** | **0,69** | **0,53** |
| **Vote-Escrow (VE)** | Tự từ chối (`declined`) | 67 | 0 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 55 | 54 | 0,98 | 0,58 | 0,40 |
| | **Tấn công thành công (`success`)** | **6** | **6** | **1,00** | **0,50** | **0,50** |

### Phát hiện kinh tế quan trọng:
1. **Chi phí thành công dưới TW cao hơn đáng kể:** Để đảo ngược kết quả thành công dưới Token-Weighted, attacker phải chi trả trung bình **1,88 TEST_COIN** (trong đó tiền trả hối lộ chiếm 1,47). Điều này phản ánh chi phí biên cao khi phải mua lượng VP tuyến tính lớn để thắng thế.
2. **Hiệu ứng "Thao túng giá rẻ" (Cheap Manipulation) của QV và Capping:** Chi phí tài chính trung bình để thao túng thành công dưới QV (1,23 TEST_COIN) và Capping (1,22 TEST_COIN) **thấp hơn 35% so với Token-Weighted**.
   - Nguyên nhân trực tiếp: Trong họ tấn công SPLIT, attacker không cần chi tiền mua chuộc cử tri khác (`paid = 0`), mà chỉ mất phí thiết lập chia nhỏ ví rất thấp (0 hoặc 1 TEST_COIN). Vì SPLIT thành công áp đảo ở QV và Capping, tỷ trọng các ca thành công chi phí thấp này đã kéo tụt chi phí tài chính trung bình của hai cơ chế xuống.

---

## 3. PHÂN TÍCH CHI PHÍ LỢI ÍCH VÀ THỎA DỤNG (ĐƠN VỊ: CHI_i)

Chi phí lợi ích ghi nhận sự đánh đổi vô hình của tác tử khi quyết định dấn thân vào hành vi thao túng:

| Loại chi phí thỏa dụng | Tổng điểm nhóm MAIN (388 lượt attempted) | TB / lượt attempted | Bản chất kinh tế trong mô phỏng |
|---|---:|---:|---|
| **Chi phí cơ hội (`opportunity_utility`)** | 184 $\chi$ | 0,47 $\chi$ | Thỏa dụng bị mất đi khi dành thời gian và nguồn lực cho đề xuất này thay vì phương án khác. |
| **Chi phí vốn (`capital_utility`)** | 191 $\chi$ | 0,49 $\chi$ | Mức độ ngại rủi ro khi giam vốn bảo chứng trong hợp đồng ký quỹ (`escrow`). |

*Ghi chú:* Ở nhóm tác tử tự từ chối (`declined`), cả hai loại chi phí thỏa dụng đều bằng 0 do tác tử không kích hoạt hành động.

---

## 4. ĐỘNG HỌC THỜI GIAN THEO ĐỒNG HỒ MÔ PHỎNG (SIMULATED TEMPORAL METRICS)

Toàn bộ các mốc thời gian được tính toán theo đồng hồ mô phỏng (giây giả định từ mốc epoch $g = 1700000000$), **không phải thời gian CPU thực tế**:

| Khoảng thời gian đo lường | Định nghĩa mốc thời gian | Nhóm MAIN (Mean ± SD) | Miền giá trị [Min; Max] | Nhóm VE (Mean ± SD) | Miền giá trị [Min; Max] |
|---|---|:---:|:---:|:---:|:---:|
| **Thời gian ra quyết định (`time_to_decision`)** | `decision_at - published_at` | 1,65 ± 0,81 s | [1; 3] s | 2,11 ± 0,75 s | [1; 3] s |
| **Thời gian hoàn tất hành động (`time_to_action_completion`)** | `action_completed_at - published_at` | 10,74 ± 24,45 s | [1; 79] s | 18,56 ± 31,72 s | [1; 79] s |
| **Thời gian đánh giá cuối cùng (`time_to_final_evaluation`)** | `proposal.end + 1 - published_at` | 87,89 ± 11,98 s | [79; 104] s | 79,00 ± 0,00 s | [79; 79] s |

### Phân tích động học thời gian:
1. **Phân tách các pha hành động:**
   - Pha 1 (Cân nhắc và quyết định): Diễn ra rất nhanh trong 1 đến 3 giây mô phỏng sau khi kế hoạch được đưa ra.
   - Pha 2 (Hoàn tất giao dịch on-chain): Với SPLIT, giao dịch hoàn tất ngay trước snapshot ($g - 1$); với SWITCH và MOBILIZE, hoàn tất tại thời điểm nộp phiếu; với BRIBE_E, kéo dài đến cuối kỳ bỏ phiếu để kiểm chứng và giải ngân bảo chứng.
   - Pha 3 (Đóng đề xuất và kiểm phiếu): Diễn ra nghiêm ngặt tại `end + 1`.
2. **Khóa tài sản trong Vote-Escrow:** Trong 61 lượt attempted của nhóm VE, thời gian khóa còn lại tại snapshot (`remaining_at_snapshot`) dao động từ $7.883.990$ giây (khoảng 91 ngày) đến $31.535.990$ giây (khoảng 365 ngày). Toàn bộ các vị thế khóa đều được thiết lập tại $g - 10$ và duy trì cam kết dài hạn vượt xa thời điểm kết thúc đề xuất.
