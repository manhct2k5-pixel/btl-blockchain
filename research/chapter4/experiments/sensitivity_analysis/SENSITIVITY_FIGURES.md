# DANH MỤC BIỂU ĐỒ VÀ NGUỒN DỮ LIỆU ĐỘ NHẠY (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Cung cấp danh mục biểu đồ trực quan hóa, thông số kỹ thuật, đơn vị đo lường và bảng dữ liệu nguồn định lượng.

---

## 1. DANH MỤC BIỂU ĐỒ TRỌNG TÂM

### Biểu đồ 4.4.1: Đường tỷ lệ thao túng thành công theo tỷ trọng SPLIT ($p$)
- **Loại biểu đồ:** Đồ thị đường (Line Chart) 3 cơ chế.
- **Trục hoành ($X$):** Tỷ trọng cơ hội thuộc họ SPLIT ($p \in [0, 1]$, đơn vị: phần trăm $\%$, bước nhảy 1%).
- **Trục tung ($Y$):** Tỷ lệ thao túng thành công trên tổng cơ hội đủ điều kiện ($R_m(p)$, đơn vị: phần trăm $\%$, từ $0\%$ đến $8\%$).
- **Mẫu số tham chiếu:** 709 thế giới đủ điều kiện thuộc tập dữ liệu Monte Carlo Mục 4.3 ($n_{\text{split}} = 257$, $n_{\text{other}} = 452$).
- **Nguồn dữ liệu:** `REWEIGHTING_CURVE.csv` và `REWEIGHTING_BENCHMARKS.csv`.
- **Ghi chú phương pháp:** Phân tích tái trọng số Loại A. Đường $R_{\text{TW}}(p)$ dốc xuống do TW miễn nhiễm trước SPLIT; các đường $R_{\text{QV}}(p)$ và $R_{\text{CAP}}(p)$ dốc lên do hai cơ chế này dễ bị tổn thương trước SPLIT. Điểm cắt giải tích giữa TW và QV xuất hiện tại $p^* \approx 2,91\%$.

### Biểu đồ 4.4.2: Chênh lệch ghép cặp và dải bất định Bootstrap 95%
- **Loại biểu đồ:** Đồ thị chênh lệch (Paired Difference Line) kèm dải băng tin cậy 95% (Shaded Ribbon).
- **Trục hoành ($X$):** Tỷ trọng $p \in [0, 1]$.
- **Trục tung ($Y$):** Chênh lệch tỷ lệ thành công ghép cặp ($\Delta_{\text{QV-TW}}$ và $\Delta_{\text{CAP-TW}}$, đơn vị: điểm phần trăm).
- **Mẫu số tham chiếu:** 709 thế giới, lấy mẫu Bootstrap ghép cặp 10.000 lần theo đơn vị `world_id`.
- **Nguồn dữ liệu:** `TYPE_A_REWEIGHTING_RESULTS.json`.
- **Ghi chú phương pháp:** Tại $p = 0\%$, dải tin cậy 95% của $\Delta_{\text{QV-TW}}$ chứa giá trị 0 ([-1,3%; +0,7%]), chứng minh hai cơ chế có năng lực phòng thủ tương đương khi không có hành vi chia ví.

### Biểu đồ 4.4.3: Động lực học thao túng theo số lượng ví phụ ($k$)
- **Loại biểu đồ:** Đồ thị cột nhóm (Grouped Bar Chart) theo 4 mốc $k \in \{1, 2, 4, 8\}$.
- **Trục hoành ($X$):** Số lượng ví phụ được chia nhỏ ($k$).
- **Trục tung ($Y$):** Số ca thao túng thành công ($k_{\text{succ}}$) trên 257 thế giới SPLIT.
- **Nguồn dữ liệu:** `ALIAS_COUNT_RESULTS.json`.
- **Ghi chú phương pháp:** Phân tích tái mô phỏng Loại B. Minh họa trực quan:
  - TW phẳng lì ở mức 0 ca ở mọi mức $k$.
  - QV tăng trưởng liên tục: 0 ca ($k=1$) $\to$ 10 ca ($k=2$) $\to$ 19 ca ($k=4$) $\to$ 29 ca ($k=8$).
  - Capping tăng vọt từ 0 ca ($k=1$) lên 18 ca ($k=2$), 19 ca ($k=4$) và bão hòa ở mức 19 ca ($k=8$).

### Biểu đồ 4.4.4: Tỷ lệ thao túng theo mức trần Capping (`cap_vp`)
- **Loại biểu đồ:** Đồ thị thanh phân rã (Stacked Bar Chart) theo 4 mức trần: $25k$, $50k$, $100k$, $200k$ VP.
- **Thành phần phân rã:** Số ca thành công họ SPLIT (màu cam) và Số ca thành công các họ khác (màu xanh).
- **Trục tung ($Y$):** Tổng số ca bị thao túng thành công trên 709 thế giới MAIN.
- **Nguồn dữ liệu:** `CAPPING_THRESHOLD_RESULTS.json`.
- **Ghi chú phương pháp:** Thể hiện rõ hiện tượng nghịch lý: Hạ trần xuống $25k$ làm tăng số ca thao túng lên 75 ca (do san phẳng cá voi trung thực), trong khi nâng trần lên $200k$ đưa số ca thao túng về sát Token-Weighted (22 ca).

### Biểu đồ 4.4.5: Bản đồ nhiệt tương tác số ví phụ và mức trần ($4 \times 4$ Heatmap)
- **Loại biểu đồ:** Bản đồ nhiệt (Heatmap Table).
- **Trục dọc ($Y$):** Số lượng ví phụ $k \in \{1, 2, 4, 8\}$.
- **Trục ngang ($X$):** Mức trần $\text{cap} \in \{25k, 50k, 100k, 200k\}$ VP.
- **Giá trị hiển thị:** Tỷ lệ thao túng thành công (%) trên 257 thế giới SPLIT.
- **Nguồn dữ liệu:** `INTERACTION_RESULTS.json`.

---

## 2. NGUYÊN TẮC TOÀN VẸN BIỂU ĐỒ

1. Toàn bộ các điểm dữ liệu hiển thị trên biểu đồ đều được xuất trực tiếp từ các file kết quả thực nghiệm tự động (`.json` và `.csv`), không can thiệp thủ công.
2. Tuyệt đối không vẽ các đường nội suy vượt ra ngoài miền khảo sát đã đăng ký trong hợp đồng.
3. Mọi chỉ số tỷ lệ đều công bố kèm mẫu số xác định ($n = 709$ hoặc $n = 257$).
