# PHÂN TÍCH ĐỘ NHẠY THEO ĐIỀU KIỆN THÔNG TIN CỦA KỊCH BẢN SPLIT (LOẠI B)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phương pháp:** Tái mô phỏng thực nghiệm (Type B Re-simulation) so sánh ba môi trường thông tin và thời gian đối với hành vi phân tách ví Sybil trước snapshot.

---

## 1. BỐI CẢNH LÝ THUYẾT VÀ BA MÔI TRƯỜNG THÔNG TIN

Trong đợt kiểm toán Mục 4.3 (tài liệu `SPLIT_TIMING_AND_INFORMATION.md`), một phát hiện phương pháp luận then chốt đã được làm sáng tỏ:
- Thời điểm phân bổ tài sản của SPLIT diễn ra tại $t = g - 1$ (trước snapshot $t = g$).
- Tuy nhiên, đề xuất biểu quyết chỉ chính thức được tạo trên hệ thống Snapshot tại $t = g + 10$.
- Việc tác tử ra quyết định phân tách ví tại $t = g - 2$ dựa trên lợi ích kỳ vọng của một đề xuất cụ thể (`attacker_benefit`) đòi hỏi tác tử phải sở hữu thông tin trước thời điểm công bố.

Để đánh giá mức độ phụ thuộc của kết quả mô phỏng vào giả định tiếp cận thông tin này, nghiên cứu đã xây dựng một cơ chế kiểm tra quyền thông tin minh thị trong mã nguồn và thực nghiệm trên ba kịch bản:

### Kịch bản 1: Người đề xuất có thông tin nội bộ (Informed Proposer Scenario - Mốc cơ sở Mục 4.3)
- **Đặc trưng:** Tác tử là người chuẩn bị đưa đề xuất lên DAO (ví dụ nhóm dự án đề xuất nhận tài trợ Grant).
- **Quyền thông tin:** Tác tử biết trước nội dung đề xuất của mình, lựa chọn mục tiêu (`target_choice = 1 - Yes`) và kết quả mục tiêu (`target_outcome = ACCEPTED`) trước khi công bố.
- **Tính khả thi:** Hành vi phân tách ví diễn ra hợp lệ tại $g - 1$ nhằm chuẩn bị số dư đón đầu cuộc bỏ phiếu.

### Kịch bản 2: Cử tri thông thường không biết trước đề xuất (Uninformed Voter Scenario)
- **Đặc trưng:** Tác tử là một thành viên nắm giữ token thông thường trong cộng đồng, hoàn toàn không có quan hệ nội bộ với người tạo đề xuất.
- **Quyền thông tin:** Tại thời điểm $t = g - 2$, đề xuất tương lai ($t = g + 10$) chưa xuất hiện trên giao diện quản trị của DAO.
- **Tính khả thi:** Cử tri thông thường không có căn cứ để đánh giá mức độ thỏa dụng $\Delta U$ cho một đề xuất chưa tồn tại. Việc phân tách ví có mục tiêu cụ thể đối với đề xuất này bị xác định là **không hợp lệ / không khả thi** (`INFEASIBLE_UNINFORMED_VOTER_NO_ADVANCE_PROPOSAL_KNOWLEDGE`).

### Kịch bản 3: Chặn phân tách ví trước snapshot (Blocked Pre-snapshot Split Scenario)
- **Đặc trưng:** Hệ thống quản trị áp dụng cơ chế xác thực danh tính số (Proof of Humanity / SBT), khóa chuyển nhượng trước snapshot hoặc chốt snapshot tức thời không báo trước.
- **Tính khả thi:** Mọi hành vi phân tách số dư để tạo thêm ví trước snapshot đều bị ngăn chặn cấu trúc từ cấp giao thức (`INFEASIBLE_SPLIT_PRE_SNAPSHOT_BLOCKED`).

---

## 2. BẢNG KẾT QUẢ MÔ PHỎNG THỰC NGHIỆM ĐỐI CHIẾU

Kết quả thực thi trên toàn bộ các thế giới thuộc nhóm phân tách ví Sybil (SPLIT):

| Môi trường thông tin | Cơ chế biểu quyết | Số thế giới ($n$) | Khả thi / Đủ điều kiện ($n_{\text{elig}}$) | Lượt kích hoạt ($n_{\text{att}}$) | Số ca thành công ($k_{\text{succ}}$) | Tỷ lệ thành công trên Eligible | Đánh giá an toàn |
|---|---|---:|---:|---:|---:|---:|---|
| **INFORMED_PROPOSER** (Mốc Mục 4.3) | Token-Weighted | 257 | 257 | 138 | **0** | **0,00%** | Tuyệt đối miễn nhiễm trước Sybil |
| | Quadratic Voting | 257 | 257 | 138 | **19** | **7,39%** | Dễ bị xuyên thủng bởi đòn bẩy căn bậc hai |
| | Capping (100k) | 257 | 257 | 138 | **19** | **7,39%** | Dễ bị xuyên thủng do cá voi chia ví thoát trần |
| **UNINFORMED_VOTER** (Không biết trước) | Token-Weighted | 257 | 0 | 0 | **0** | **0,00%** | Hành động không thể nhắm mục tiêu |
| | Quadratic Voting | 257 | 0 | 0 | **0** | **0,00%** | Không có thông tin để kích hoạt chia ví đón đầu |
| | Capping (100k) | 257 | 0 | 0 | **0** | **0,00%** | Không có thông tin để kích hoạt chia ví đón đầu |
| **BLOCKED** (Giao thức ngăn chặn) | Token-Weighted | 257 | 0 | 0 | **0** | **0,00%** | Giao thức triệt tiêu hoàn toàn Sybil |
| | Quadratic Voting | 257 | 0 | 0 | **0** | **0,00%** | Giao thức triệt tiêu hoàn toàn Sybil |
| | Capping (100k) | 257 | 0 | 0 | **0** | **0,00%** | Giao thức triệt tiêu hoàn toàn Sybil |

---

## 3. TÁC ĐỘNG ĐỐI VỚI BẢNG XẾP HẠNG TOÀN DIỆN MỤC 4.3

Khi tổng hợp lại trên toàn bộ 709 cơ hội đủ điều kiện của hệ thống MAIN, kết quả thay đổi theo điều kiện thông tin như sau:

| Môi trường thông tin | Tổng ca thành công TW | Tổng ca thành công QV | Tổng ca thành công CAP | Chênh lệch ($QV - TW$) | Chênh lệch ($CAP - TW$) | Kết luận xếp hạng cơ chế |
|---|---:|---:|---:|---:|---:|---|
| **Giả định Informed Proposer** (Báo cáo 4.3) | 17 (2,40%) | 35 (4,94%) | 36 (5,08%) | **+18 ca (+2,54%)** | **+19 ca (+2,68%)** | **TW an toàn nhất**, QV và CAP có số ca bị thao túng cao gấp đôi. |
| **Giả định Uninformed Voter** (Cử tri bình thường) | 17 (3,76%) | 16 (3,54%) | 17 (3,76%) | **-1 ca (-0,22%)** | **0 ca (0,00%)** | **Cả ba cơ chế tương đương tuyệt đối**, không có cơ chế nào vượt trội có ý nghĩa thống kê. |
| **Giả định Blocked Sybil** (Có phòng vệ danh tính) | 17 (3,76%) | 16 (3,54%) | 17 (3,76%) | **-1 ca (-0,22%)** | **0 ca (0,00%)** | **Cả ba cơ chế tương đương tuyệt đối**, Quadratic Voting nhỉnh hơn 1 ca (không có ý nghĩa). |

---

## 4. LUẬN GIẢI KHOA HỌC VÀ ĐÓNG GÓP PHƯƠNG PHÁP LUẬN

1. **Bản chất của lỗ hổng QV và Capping trong Mục 4.3:**
   Sự suy giảm năng lực phòng thủ của Quadratic Voting và Capping trong đợt Monte Carlo chính thức **không phải là điểm yếu trước mọi loại kẻ tấn công**, mà là sự tổn thương đặc thù trước **kẻ tấn công nội bộ (Insider/Proposer)** có kế hoạch từ trước snapshot.
2. **Khi đối mặt với cử tri thông thường:**
   Nếu kẻ tấn công là một cử tri bên ngoài phản ứng thụ động sau khi đề xuất xuất hiện, cử tri này không thể chia nhỏ ví trước snapshot đã đóng. Khi đó, Quadratic Voting và Capping phát huy hiệu quả phòng thủ tương đương hoặc tốt hơn Token-Weighted.
3. **Phân biệt rạch ròi cơ chế loại bỏ:**
   Số ca thành công giảm từ 19 về 0 trong kịch bản Uninformed Voter và Blocked là do **loại bỏ hành động khỏi tập khả thi cấu trúc** (Structural Infeasibility), chứ không phải do tác tử tự nguyện từ chối thực hiện sau khi so sánh thỏa dụng.
