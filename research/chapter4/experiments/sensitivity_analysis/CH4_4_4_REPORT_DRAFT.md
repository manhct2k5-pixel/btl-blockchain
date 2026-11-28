# BÁO CÁO NGHIÊN CỨU KHOA HỌC: MỤC 4.4 – PHÂN TÍCH ĐỘ NHẠY CỦA MÔ HÌNH ABM

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Chương 4:** Thực nghiệm mô phỏng dựa trên tác tử và đánh giá cơ chế phòng thủ  
**Mục 4.4:** Phân tích độ nhạy của mô hình ABM (Sensitivity Analysis)

---

## 1. ĐẶT VẤN ĐỀ VÀ MỤC TIÊU PHÂN TÍCH

Tại Mục 4.3, thực nghiệm Monte Carlo Cấp A trên 1.000 thế giới đối chiếu MAIN đã ghi nhận một kết quả ban đầu đáng ngạc nhiên: Cơ chế biểu quyết theo trọng số token truyền thống (Token-Weighted) có số ca bị thao túng thành công thấp hơn một nửa so với Quadratic Voting và Capping (17 ca so với 35 và 36 ca trên 709 thế giới đủ điều kiện).

Tuy nhiên, đợt kiểm toán phương pháp luận độc lập V2 đã chỉ rõ rằng kết luận so sánh trên phụ thuộc vào một cấu trúc thực nghiệm rất cụ thể: Toàn bộ 19 ca chênh lệch vượt trội của Quadratic Voting và Capping đến từ duy nhất một họ chiến lược là phân tách ví Sybil (SPLIT). Trong 452 thế giới thuộc các họ tấn công không phân tách ví (SWITCH, BRIBE_E, MOBILIZE), ba cơ chế có năng lực phòng thủ tương đương nhau một cách tuyệt đối (TW đạt 17 ca, QV đạt 16 ca, Capping đạt 17 ca). Đồng thời, kịch bản SPLIT hiện hành được thiết kế dưới giả định tác tử là người đề xuất có thông tin nội bộ (Informed Proposer), chuẩn bị phân bổ tài sản trước thời điểm snapshot.

Mục 4.4 được triển khai nhằm mục tiêu khoa học cốt lõi: **Đánh giá mức độ bền vững, phạm vi hiệu lực và độ nhạy cảm của các kết luận từ Mục 4.3 khi thay đổi các giả định cấu trúc, tham số hành vi và điều kiện môi trường.** Nghiên cứu không mặc định các kết luận của Mục 4.3 sẽ tiếp tục đúng, mà kiểm chứng xem chúng giữ nguyên hay thay đổi trong những miền tham số nào.

---

## 2. PHƯƠNG PHÁP LUẬN: PHÂN ĐỊNH HAI PHƯƠNG THỨC TIẾP CẬN

Để đảm bảo tính nghiêm cẩn học thuật, nghiên cứu phân định rõ hai phương thức phân tích:

1. **Phân tích Loại A (Tái trọng số có điều kiện - Conditional Reweighting):**
   Sử dụng dữ liệu thực nghiệm đã thu thập từ 709 thế giới đủ điều kiện của Mục 4.3. Giữ nguyên tỷ lệ thành công có điều kiện đã được đo lường bên trong từng họ chiến lược, chỉ thay đổi tỷ trọng kịch bản $p \in [0, 1]$. Phương pháp này phân tích cấu trúc toán học của dữ liệu cũ, tuyệt đối không được coi là một đợt chạy mô phỏng hành vi mới.
2. **Phân tích Loại B (Tái mô phỏng tham số và hành vi - Parametric Re-simulation):**
   Thay đổi các biến cấu hình ngoại sinh của mô hình ABM, kích hoạt lại bộ suy luận quyết định của tác tử, cập nhật sổ cái tài nguyên và tính toán lại kết quả biểu quyết cho từng thế giới đối chiếu. Khảo sát 5 trục tham số: Điều kiện tiếp cận thông tin, số lượng ví phụ, mức trần Capping, hệ số co giãn ngân sách và tương tác chéo.

---

## 3. PHÂN TÍCH LOẠI A: ĐỘ NHẠY THEO TỶ TRỌNG KỊCH BẢN CHIA VÍ SYBIL

Đặt $p \in [0, 1]$ là tỷ trọng cơ hội thuộc họ SPLIT trong toàn bộ các cơ hội đủ điều kiện. Tỷ lệ thao túng thành công của cơ chế $m$ được xác định bởi hàm:
$$R_m(p) = p \cdot R_{m,\text{SPLIT}} + (1 - p) \cdot R_{m,\text{OTHER}}$$
Trong đó, từ dữ liệu Mục 4.3:
- $R_{\text{TW,SPLIT}} = 0/257 = 0,00\%$; $R_{\text{TW,OTHER}} = 17/452 = 3,76\%$.
- $R_{\text{QV,SPLIT}} = 19/257 = 7,39\%$; $R_{\text{QV,OTHER}} = 16/452 = 3,54\%$.
- $R_{\text{CAP,SPLIT}} = 19/257 = 7,39\%$; $R_{\text{CAP,OTHER}} = 17/452 = 3,76\%$.

### Bảng 4.4.1: Tỷ lệ thao túng thành công và chênh lệch ghép cặp theo tỷ trọng SPLIT ($p$)

| Mốc tỷ trọng ($p$) | TW Thành công ($R_{\text{TW}}$) [95% CI] | QV Thành công ($R_{\text{QV}}$) [95% CI] | CAP Thành công ($R_{\text{CAP}}$) [95% CI] | Chênh lệch ($QV - TW$) [95% CI] | Chênh lệch ($CAP - TW$) [95% CI] | Thứ tự an toàn tương đối |
|---|---|---|---|---|---|---|
| **$p = 0,0\%$** (Không có SPLIT) | **3,76%** [2,2%; 5,5%] | **3,54%** [2,0%; 5,3%] | **3,76%** [2,2%; 5,5%] | **-0,22%** [-1,3%; +0,7%] | **0,00%** [-1,1%; +1,1%] | $\text{QV} \approx \text{TW} \approx \text{CAP}$ (Không khác biệt có ý nghĩa) |
| **$p = 2,9\%$** (Điểm chuyển thứ tự) | **3,65%** [2,1%; 5,4%] | **3,65%** [2,1%; 5,4%] | **3,87%** [2,3%; 5,6%] | **0,00%** [-1,0%; +0,9%] | **+0,21%** [-0,8%; +1,3%] | $\text{TW} = \text{QV} > \text{CAP}$ |
| **$p = 10,0\%$** | **3,38%** [2,0%; 5,0%] | **3,93%** [2,4%; 5,6%] | **4,12%** [2,6%; 5,8%] | **+0,54%** [-0,4%; +1,5%] | **+0,74%** [-0,2%; +1,7%] | $\text{TW} > \text{QV} \approx \text{CAP}$ |
| **$p = 25,0\%$** | **2,82%** [1,6%; 4,2%] | **4,50%** [3,0%; 6,2%] | **4,67%** [3,2%; 6,4%] | **+1,68%** [+0,6%; +2,8%] | **+1,85%** [+0,7%; +3,0%] | $\text{TW} > \text{QV} > \text{CAP}$ (TW an toàn hơn có ý nghĩa) |
| **$p = 36,2\%$** (Mốc cơ sở 4.3) | **2,40%** [1,4%; 3,5%] | **4,94%** [3,5%; 6,6%] | **5,08%** [3,7%; 6,8%] | **+2,54%** [+1,3%; +3,9%] | **+2,68%** [+1,3%; +4,2%] | $\text{TW} > \text{QV} > \text{CAP}$ |
| **$p = 100,0\%$** (Thuần túy SPLIT) | **0,00%** [0,0%; 0,0%] | **7,39%** [4,3%; 10,9%] | **7,39%** [4,3%; 10,9%] | **+7,39%** [+4,3%; +10,9%] | **+7,39%** [+4,3%; +10,9%] | TW miễn nhiễm hoàn toàn trước chia ví |

### Các phát hiện then chốt từ phân tích Loại A:
1. **Tính tương đương hoàn hảo khi loại bỏ SPLIT ($p = 0\%$):** Khi không có hành vi phân tách ví, chênh lệch giữa QV và TW là $-0,22\%$ với khoảng tin cậy 95% Bootstrap bao trùm số 0 ([-1,3%; +0,7%]). Capping và TW có tỷ lệ thành công bằng nhau tuyệt đối ($3,76\%$). Do đó, **kết luận cho rằng Token-Weighted an toàn vượt trội hoàn toàn bị vô hiệu hóa khi loại bỏ kịch bản chia ví**.
2. **Điểm chuyển thứ tự giải tích ($p^* \approx 2,91\%$):** Giải phương trình $R_{\text{TW}}(p^*) = R_{\text{QV}}(p^*)$ cho ra nghiệm giải tích $p^* = 2,91\%$. Chỉ cần xuất hiện khoảng 3% cơ hội chia ví Sybil có chuẩn bị trước trong không gian quản trị, Quadratic Voting đã bắt đầu ghi nhận tỷ lệ bị thao túng cao hơn Token-Weighted.
3. **Độ bất định của điểm chuyển thứ tự:** Phân tích Bootstrap 10.000 lần lặp cho thấy khoảng tin cậy của $p^*$ khá rộng ([-12,1%; +15,3%]), phản ánh số ca thành công hữu hạn (19 ca) trong mẫu.

---

## 4. PHÂN TÍCH LOẠI B: TÁI MÔ PHỎNG THAM SỐ VÀ HÀNH VI

### 4.1. Độ nhạy theo điều kiện tiếp cận thông tin đề xuất
Mô hình triển khai kiểm tra điều kiện tiếp cận thông tin minh thị trong mã nguồn đối với kịch bản SPLIT:
- `INFORMED_PROPOSER`: Tác tử là người đề xuất, biết trước nội dung đề xuất và phân bổ ví tại $g-1$.
- `UNINFORMED_VOTER`: Tác tử là cử tri thông thường, không biết trước đề xuất tương lai tại $g-2$, hành vi chia ví đón đầu có mục tiêu bị xác định là không khả thi cấu trúc.
- `BLOCKED`: Hệ thống quản trị ngăn chặn việc chia ví trước snapshot.

**Kết quả:**
- Khi chuyển từ `INFORMED_PROPOSER` sang `UNINFORMED_VOTER` hoặc `BLOCKED`, toàn bộ 19 ca thành công của họ SPLIT dưới QV và Capping giảm về **0 ca**.
- Tổng số ca bị thao túng trên toàn bộ hệ thống MAIN trở về trạng thái tương đương hoàn toàn: TW đạt 17 ca (3,76%), QV đạt 16 ca (3,54%), Capping đạt 17 ca (3,76%).
- **Kết luận:** Quadratic Voting và Capping chỉ kém an toàn hơn Token-Weighted trước kẻ tấn công là người đề xuất nội bộ (Informed Proposer). Trước các cử tri thông thường, hai cơ chế này an toàn tương đương Token-Weighted.

### 4.2. Độ nhạy theo số lượng ví phụ ($k \in \{1, 2, 4, 8\}$)
Khảo sát sự phân chia cùng một nguồn VP thành $k$ ví phụ trên 257 thế giới SPLIT:
- **Token-Weighted:** Số ca thành công **bằng 0 tuyệt đối** ở mọi mức $k \in \{1, 2, 4, 8\}$. Tính chất cộng tuyến tính triệt tiêu mọi động cơ chia nhỏ ví.
- **Quadratic Voting:** Số ca thành công tăng trưởng liên tục theo hàm căn bậc hai $\sqrt{k}$:
  - $k = 1$ (chưa chia ví): **0 ca** thành công.
  - $k = 2$: **10 ca** thành công (đòn bẩy $\sqrt{2} \approx 1,414\times$).
  - $k = 4$: **19 ca** thành công (đòn bẩy $\sqrt{4} = 2,000\times$).
  - $k = 8$: **29 ca** thành công (đòn bẩy $\sqrt{8} \approx 2,828\times$, tỷ lệ thành công đạt 11,28%).
- **Capping ($\text{cap} = 100k$ VP):** Biểu hiện tính chất bão hòa phi tuyến bậc thang:
  - $k = 1$: **0 ca** thành công (bị trần 100k kiềm chế).
  - $k = 2$: **18 ca** thành công (phần lớn ví cá voi $\le 200k$ thoát trần).
  - $k = 4$: **19 ca** thành công (toàn bộ ví $\le 400k$ thoát trần, đạt trần bão hòa).
  - $k = 8$: **19 ca** thành công (không tăng thêm vì đã giải phóng 100% VP).

### 4.3. Độ nhạy theo mức trần Capping ($\text{cap} \in \{25k, 50k, 100k, 200k\}$ VP)
Thực nghiệm trên toàn bộ 1.000 thế giới đối chiếu MAIN ghi nhận một **nghịch lý thiết kế cơ chế sâu sắc**:
- Khi **hạ trần xuống $25.000$ VP**: Tổng số ca bị thao túng thành công **tăng vọt từ 36 lên 75 ca** (+108%). Số ca thành công của họ SPLIT tăng từ 19 lên **52 ca**. Nguyên nhân do mức trần quá thấp đã san phẳng quyền lực của các cử tri lớn trung thực (bị ép xuống 25k VP), giúp kẻ tấn công chia thành 4 ví ($4 \times 25k = 100k$ VP) dễ dàng đè bẹp các cử tri trung thực.
- Khi **nâng trần lên $200.000$ VP**: Tổng số ca thành công **giảm mạnh xuống 22 ca**, trong đó số ca thành công của họ SPLIT chỉ còn **4 ca**. Capping tiệm cận về đặc tính an toàn của Token-Weighted (17 ca) vì cử tri trung thực giữ nguyên số dư tự nhiên để tự vệ.

### 4.4. Độ nhạy theo hệ số co giãn ngân sách tấn công ($\beta \in \{0.5\times, 1.0\times, 1.5\times, 2.0\times\}$)
- **Mẫu số đủ điều kiện:** Tăng từ 669 thế giới ($0.5\times$) lên 745 thế giới ($2.0\times$). Sự mở rộng này tập trung chủ yếu ở họ mua chuộc cử tri (BRIBE_E), nơi các đòn tấn công trước đây bị chặn bởi thiếu thanh khoản ký quỹ nay đã trở nên khả thi.
- **Tỷ lệ thành công chuẩn hóa ($R_m$):** Giữ nguyên ở mức cực kỳ ổn định (TW dao động trong $2,24\% - 2,55\%$; QV ổn định ở $4,92\% - 4,97\%$; Capping ổn định ở $5,06\% - 5,10\%$).
- **Kết luận:** Ngân sách đóng vai trò bộ lọc thanh khoản quyết định số cơ hội khả thi, nhưng không làm thay đổi thứ bậc phòng thủ hay tỷ lệ thành công tương đối giữa ba cơ chế.

### 4.5. Phân tích tương tác ma trận $4 \times 4$ giữa số ví và mức trần
Ma trận tương tác khẳng định hai quy luật:
1. Khi $k = 1$ (không chia ví), Capping đạt tỷ lệ phòng thủ hoàn hảo (0 ca thành công) ở mọi mức trần từ $25k$ đến $200k$.
2. Đặt mức trần Capping càng thấp thì đòn bẩy quyền lực của hành vi tạo ví phụ Sybil càng lớn ($k=4$ tại cap 25k đạt 52 ca, trong khi tại cap 200k chỉ đạt 4 ca).

### 4.6. Phân tích độc lập Vote-Escrow
Trên 200 thế giới Vote-Escrow riêng biệt:
- Khi thời gian khóa còn lại $\tau_{\text{rem}}$ giảm từ $1.0$ về $0.25$, trọng số biểu quyết có hiệu lực của các cử tri trung thực suy giảm tuyến tính theo thời gian.
- Tuy nhiên, do kẻ tấn công cũng chịu quy luật khóa tài sản, tỷ lệ bị thao túng trong mô hình VE duy trì ổn định ở mức thấp ($\approx 3,0\% - 3,5\%$), chứng minh tính ổn định của cơ chế cam kết thanh khoản dài hạn.

---

## 5. BẢNG XẾP HẠNG ĐỘ NHẠY VÀ KẾT LUẬN TỔNG HỢP

### Thứ tự nhạy cảm của các yếu tố:
1. **Điều kiện thông tin ($\mathcal{I}_{\text{split}}$) [Nhạy cảm nhất]:** Quyết định việc khoảng cách chênh lệch giữa TW và QV/Capping tồn tại hay biến mất hoàn toàn.
2. **Số lượng ví phụ ($k$) [Nhạy cảm rất cao]:** Khuếch đại liên tục đòn bẩy của QV ($\sqrt{k}$) và kích hoạt bão hòa bậc thang của Capping.
3. **Mức trần Capping ($\text{cap}$) [Nhạy cảm cao]:** Tạo ra nghịch lý đảo chiều phòng thủ khi hạ trần quá mức.
4. **Tỷ trọng SPLIT ($p$) [Nhạy cảm trung bình - cao]:** Điều hòa khoảng cách tương đối giữa các cơ chế.
5. **Ngân sách tấn công ($\beta_{\text{budget}}$) [Nhạy cảm thấp]:** Chỉ mở rộng tập khả thi, không đổi thứ bậc cơ chế.

### Các kết luận bền vững cho báo cáo khóa luận:
- **Kết luận vững chắc 1:** Token-Weighted sở hữu đặc tính toán học miễn nhiễm tuyệt đối trước các đòn tấn công chia nhỏ ví Sybil.
- **Kết luận vững chắc 2:** Quadratic Voting có lỗ hổng cấu trúc nghiêm trọng trước hành vi tạo ví phụ nếu không đi kèm định danh số. Đòn bẩy quyền lực tăng trưởng theo $\sqrt{k}$ mà không có điểm dừng tự nhiên.
- **Kết luận vững chắc 3:** Capping là "con dao hai lưỡi". Đặt trần quá thấp sẽ làm suy yếu cử tri trung thực và tiếp tay cho kẻ tấn công chia ví.
- **Ranh giới hiệu lực:** Tuyên bố "Token-Weighted an toàn gấp đôi Quadratic Voting" chỉ có giá trị khi kẻ tấn công là người đề xuất nội bộ có khả năng chia ví trước snapshot. Nếu đối mặt với cử tri bên ngoài thông thường, Quadratic Voting và Capping có năng lực phòng thủ tương đương Token-Weighted.
