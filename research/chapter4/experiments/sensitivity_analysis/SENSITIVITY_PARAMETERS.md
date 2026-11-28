# DANH MỤC THAM SỐ KHẢO SÁT ĐỘ NHẠY (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Tài liệu:** Bảng đăng ký tham số, đơn vị đo lường, miền giá trị khảo sát và căn cứ lý thuyết kinh tế quản trị DAO.

---

## 1. BẢNG DANH MỤC THAM SỐ KHẢO SÁT

| Ký hiệu tham số | Tên tham số đầy đủ | Loại phân tích | Đơn vị tính | Giá trị cơ sở (Mục 4.3) | Miền giá trị khảo sát (Mục 4.4) | Căn cứ thiết kế và ý nghĩa kinh tế học |
|---|---|---|---|---|---|---|
| $p$ | **Tỷ trọng kịch bản chia ví Sybil** (`split_ratio`) | Loại A (Tái trọng số) | Tỷ số ($[0, 1]$) | $257/709 \approx 0,3625$ ($36,25\%$) | Lưới liên tục 101 điểm từ $0,00$ đến $1,00$; các mốc chuẩn $\{0; 0,029; 0,1; 0,2; 0,25; 0,362; 0,5; 0,75; 1,0\}$ | Khảo sát mức độ phụ thuộc của thứ bậc an toàn cơ chế vào tần suất xảy ra đòn tấn công chia ví Sybil có chuẩn bị trước. |
| $\mathcal{I}_{\text{split}}$ | **Điều kiện tiếp cận thông tin đề xuất** (`information_condition`) | Loại B (Tái mô phỏng) | Phân loại định danh | `INFORMED_PROPOSER` (Tác tử biết trước đề xuất) | 1. `INFORMED_PROPOSER`<br>2. `UNINFORMED_VOTER`<br>3. `BLOCKED` | Kiểm tra tính hợp lệ về mặt thời gian và thông tin: Phân biệt người đề xuất nội bộ có chủ đích với cử tri thông thường không thể biết trước nội dung đề xuất tương lai. |
| $k$ | **Số lượng ví phụ chia nhỏ** (`alias_count`) | Loại B (Tái mô phỏng) | Số nguyên dương (ví) | $k = 4$ (1 ví gốc + 3 ví phụ) | $k \in \{1, 2, 4, 8\}$ | Đánh giá quy luật toán học: Tính bất biến tuyến tính của TW ($\sum VP/k = VP$), đòn bẩy căn bậc hai của QV ($k \sqrt{VP/k} = \sqrt{k}\sqrt{VP}$), và hiệu ứng thoát trần của Capping ($\min(VP/k, \text{cap})$). |
| $\text{cap}$ | **Ngưỡng trần quyền biểu quyết** (`cap_vp`) | Loại B (Tái mô phỏng) | VP (Điểm biểu quyết) | $100.000$ VP/ví | $\text{cap} \in \{25.000, 50.000, 100.000, 200.000\}$ VP | Kiểm định ngưỡng trần tối ưu: Cân bằng giữa khả năng hạn chế cá voi đơn lẻ và nguy cơ bị đòn tấn công Sybil vô hiệu hóa. |
| $\beta_{\text{budget}}$ | **Hệ số co giãn ngân sách tấn công** (`budget_scale`) | Loại B (Tái mô phỏng) | Hệ số nhân vô thứ nguyên | $1,0\times$ (Ngân sách gốc $\{0, 2, 4, 8, 16, 32\}$) | $\{0.5\times, 1.0\times, 1.5\times, 2.0\times\}$ | Phân tích tác động của ràng buộc thanh khoản: Phân biệt tác động làm tăng số cơ hội khả thi/kích hoạt với tác động làm thay đổi năng lực phòng thủ của cơ chế. |
| $(k, \text{cap})$ | **Ma trận tương tác số ví và ngưỡng trần** | Loại B (Tái mô phỏng) | Tích Descartes | $(4, 100.000)$ | Ma trận $4 \times 4$ gồm 16 tổ hợp $(k \in \{1, 2, 4, 8\}, \text{cap} \in \{25k, 50k, 100k, 200k\})$ | Tìm kiếm biên giới phòng thủ nơi Capping vừa kiềm tỏa được cá voi, vừa không bị xuyên thủng bởi số ví phụ hữu hạn. |
| $\tau_{\text{rem}}$ | **Tỷ lệ thời gian khóa Vote-Escrow còn lại** (`lock_remaining_fraction`) | Loại B (Mô phỏng VE) | Phân số thời gian ($[0, 1]$) | Phân phối ngẫu nhiên $\{0.25, 0.5, 1.0\}$ | Cố định lần lượt $\{0.25, 0.5, 1.0\}$ trên 200 thế giới VE | Đo lường mức độ suy giảm quyền lực phòng thủ khi thời gian khóa của các ví hợp lệ tiến gần về ngày đáo hạn. |

---

## 2. NGUYÊN TẮC BẢO TOÀN VÀ ĐIỀU KIỆN BIÊN BẮT BUỘC

1. **Bảo toàn quyền biểu quyết nguồn (VP Conservation):**
   Trong mọi thử nghiệm chia ví ($k \in \{1, 2, 4, 8\}$), tổng quyền biểu quyết được phân bổ giữa các ví phải khớp tuyệt đối với số dư ban đầu:
   $$\sum_{j=1}^k \text{VP}_j = \text{VP}_{\text{source}}$$
   Mô hình không tự sinh thêm bất kỳ đơn vị token hay VP nào trong quá trình phân tách.

2. **Cách ly ngân sách (No Budget Duplication):**
   Ngân sách của kẻ tấn công được quản lý ở cấp độ chủ thể sở hữu thực tế (Principal `attacker`). Việc chia tách ví không làm nhân bản số dư thanh khoản. Toàn bộ các ví phụ đều chia sẻ chung một ngân sách lỏng duy nhất trên sổ cái tài nguyên `ResourceLedger`.

3. **Tính chính xác số học (Exact High-Precision Arithmetic):**
   - Trọng số Quadratic Voting được tính toán với độ chính xác cao bằng số thực Decimal 100 chữ số thập phân (`Decimal.sqrt()` với `ctx.prec = 100`), không làm tròn về số nguyên.
   - Các phép so sánh kết quả và chi phí tài chính thực hiện trên phân số hữu tỷ chính xác tuyệt đối `Fraction`.

4. **Tách biệt tiền tệ tổng hợp và USD thực tế:**
   Toàn bộ chi phí trong mô hình được tính bằng đơn vị tiền tệ tổng hợp `TEST_COIN` và đơn vị thỏa dụng cá nhân $\chi_i$, tuyệt đối không quy đổi sang USD hay tài sản thế giới thực khi chưa có dữ liệu quan sát thực chứng.
