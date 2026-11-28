# PHÂN TÍCH ĐÓNG GÓP CỦA TỪNG HỌ TẤN CÔNG VÀ MỨC PHỤ THUỘC VÀO KỊCH BẢN SPLIT

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu phân tích:** Đánh giá mức độ nhạy cảm và sự phụ thuộc của các kết luận so sánh cơ chế vào kịch bản phân tách ví Sybil (SPLIT).

---

## 1. BẢNG TỔNG HỢP KẾT QUẢ THEO PHẠM VI HỌ TẤN CÔNG

Từ 709 thế giới đủ điều kiện khả thi trong nhóm MAIN, việc phân tích bóc tách giữa kịch bản SPLIT và các kịch bản còn lại mang lại bức tranh định lượng rõ nét:

| Phạm vi khảo sát | Mẫu số Eligible ($n$) | Số ca thành công Token-Weighted | Số ca thành công Quadratic Voting | Số ca thành công Capping | Chênh lệch ($QV - TW$) | Chênh lệch ($CAP - TW$) |
|---|---:|:---:|:---:|:---:|:---:|:---:|
| **Phân nhóm SPLIT (Chia ví Sybil)** | **257** | **0 (0,00%)** | **19 (7,39%)** | **19 (7,39%)** | **+19 ca (+7,39%)** | **+19 ca (+7,39%)** |
| **Phân nhóm còn lại (SWITCH + BRIBE + MOBILIZE)** | **452** | **17 (3,76%)** | **16 (3,54%)** | **17 (3,76%)** | **-1 ca (-0,22%)** | **0 ca (0,00%)** |
| **TOÀN BỘ 709 THẾ GIỚI ELIGIBLE (Chỉ tiêu chính)** | **709** | **17 (2,40%)** | **35 (4,94%)** | **36 (5,08%)** | **+18 ca (+2,54%)** | **+19 ca (+2,68%)** |

### Nhận định then chốt:
Toàn bộ sự khác biệt vượt trội về số ca bị thao túng thành công của Quadratic Voting (35 so với 17 ca của TW) và Capping (36 so với 17 ca của TW) **đến từ duy nhất 19 ca thành công trong họ tấn công SPLIT**. 

Trong 452 cơ hội không có hành vi chia ví trước snapshot, tỷ lệ thành công của cả ba cơ chế là hoàn toàn tương đương nhau (TW đạt 17 ca, QV đạt 16 ca, Capping đạt 17 ca).

---

## 2. PHÂN TÍCH CHI TIẾT THEO BỐN HỌ CHIẾN LƯỢC TẤN CÔNG

Bảng số liệu chi tiết về số lượng cơ hội, số lượt kích hoạt và kết quả thành công cho từng họ chiến lược:

| Họ chiến lược tấn công | Thế giới đủ điều kiện ($n_{\text{elig}}$) | Lượt thực sự tấn công ($n_{\text{att}}$) | Tỷ lệ kích hoạt ($n_{\text{att}} / n_{\text{elig}}$) | Thành công TW ($k$) | Thành công QV ($k$) | Thành công CAP ($k$) | Điều kiện thông tin cần có | Giới hạn mô hình hóa hiện hành |
|---|---:|---:|---:|:---:|:---:|:---:|---|---|
| **SWITCH** (Cá voi đổi phiếu) | 177 | 107 | 60,45% | 10 (5,65%) | 8 (4,52%) | 8 (4,52%) | Phản ứng sau khi proposal mở; chỉ cần quan sát phiếu của bản thân | Giả định cá voi đơn lẻ không phối hợp với cử tri khác |
| **BRIBE_E** (Hối lộ bảo chứng) | 95 | 44 | 46,32% | 4 (4,21%) | 4 (4,21%) | 4 (4,21%) | Quan sát đề xuất đang mở; công bố chào giá công khai có bảo chứng | Hợp đồng xác minh phiếu bầu giả định vận hành hoàn hảo |
| **MOBILIZE** (Kêu gọi cử tri) | 180 | 99 | 55,00% | 3 (1,67%) | 4 (2,22%) | 5 (2,78%) | Nhận biết các ví hợp lệ chưa bỏ phiếu trong kỳ biểu quyết | Cử tri được vận động bỏ phiếu theo hàm thỏa dụng ngoại sinh |
| **SPLIT** (Chia nhỏ ví Sybil) | 257 | 138 | 53,70% | **0 (0,00%)** | **19 (7,39%)** | **19 (7,39%)** | **Chuẩn bị trước snapshot ($g - 1$); giả định tác tử là Informed Proposer** | Chưa mô hình hóa chi phí quản lý nhiều ví và rủi ro danh tính |

---

## 3. ĐẶC ĐIỂM CHÊNH LỆCH GHÉP CẶP TRONG TỪNG PHÂN NHÓM

### 3.1. Phân nhóm tấn công cá voi đơn lẻ (Họ SWITCH)
- Trong 177 thế giới thuộc họ SWITCH, tác tử sở hữu ví lớn tự đổi phiếu ủng hộ đề xuất.
- Kết quả đối đầu ghép cặp:
  - $TW \text{ vs } QV$: $n_{10} = 3, n_{01} = 1 \implies \bar{d} = -1,13\%$.
  - $TW \text{ vs } CAP$: $n_{10} = 4, n_{01} = 2 \implies \bar{d} = -1,13\%$.
- **Ý nghĩa:** Khi không có hành vi phân tách ví, Quadratic Voting và Capping phát huy đúng vai trò thiết kế ban đầu: kiềm chế sức mạnh biểu quyết của cá voi, giúp giảm tỷ lệ bị thao túng khoảng 1,1% so với Token-Weighted.

### 3.2. Phân nhóm tấn công mua chuộc và vận động (Họ BRIBE_E và MOBILIZE)
- Trong 95 thế giới thuộc họ BRIBE_E, cả ba cơ chế đều bị xuyên thủng ở đúng 4 thế giới giống hệt nhau ($n_{10} = 0, n_{01} = 0$).
- Trong 180 thế giới thuộc họ MOBILIZE, số ca thành công lần lượt là 3 (TW), 4 (QV), 5 (CAP).
- **Ý nghĩa:** Cấu trúc toán học của cơ chế biểu quyết không tạo ra sự khác biệt đáng kể khi tác tử sử dụng dòng tiền để mua chuộc cử tri hoặc chi tiền vận động cử tri thụ động.

### 3.3. Phân nhóm phân tách ví Sybil (Họ SPLIT)
- Trong 257 thế giới thuộc họ SPLIT:
  - Token-Weighted: 0 ca thành công (tỷ lệ 0,00%).
  - Quadratic Voting: 19 ca thành công (tỷ lệ 7,39%).
  - Capping: 19 ca thành công (tỷ lệ 7,39%).
- Cặp so sánh ghép cặp:
  - $TW \text{ vs } QV$: $n_{10} = 0, n_{01} = 19 \implies \bar{d} = +7,39\%$.
  - $TW \text{ vs } CAP$: $n_{10} = 0, n_{01} = 19 \implies \bar{d} = +7,39\%$.
  - $QV \text{ vs } CAP$: $n_{10} = 7, n_{01} = 7 \implies \bar{d} = 0,00\%$.
- **Ý nghĩa:** Sự khác biệt phòng thủ giữa các cơ chế hoàn toàn bị chi phối bởi phản ứng trước hành vi chia ví. Tính tuyến tính của TW triệt tiêu động cơ chia ví, trong khi tính phi tuyến của QV và ngưỡng trần của Capping tạo ra đòn bẩy quyền lực khổng lồ cho hành vi phân tách ví.

---

## 4. KẾT LUẬN KIỂM TOÁN VỀ MỨC PHỤ THUỘC VÀO SPLIT

1. **Tính nhạy cảm cao của kết luận tổng thể:** Kết luận "Quadratic Voting và Capping có tỷ lệ bị thao túng cao gấp đôi Token-Weighted" phụ thuộc chặt chẽ vào giả định rằng tác tử có khả năng và động cơ chia nhỏ ví trước thời điểm snapshot (kịch bản Informed Proposer Sybil).
2. **Nếu loại bỏ kịch bản chia ví trước snapshot:** Khi chỉ xét các hành động phản ứng sau khi đề xuất xuất hiện (SWITCH, BRIBE_E, MOBILIZE), năng lực phòng thủ của Token-Weighted (3,76%), Quadratic Voting (3,54%) và Capping (3,76%) là ngang ngửa nhau.
3. **Quy tắc phương pháp luận:** Phân tích không có SPLIT được đưa vào báo cáo như một **phân tích đóng góp bổ sung (Sensitivity & Contribution Analysis)** nhằm làm sáng tỏ cơ chế tác động. Phân tích này không thay thế chỉ tiêu chính trên toàn bộ 709 thế giới đã chốt trước trong hợp đồng nghiên cứu.
