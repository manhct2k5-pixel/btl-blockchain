# THIẾT KẾ NGHIÊN CỨU PHÂN TÍCH ĐỘ NHẠY (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Đánh giá mức độ ổn định, phạm vi hiệu lực và độ nhạy cảm của các kết luận so sánh cơ chế phòng thủ (Mục 4.3) trước sự biến thiên của các giả định cấu trúc, tham số hành vi và điều kiện môi trường.

---

## 1. BỐI CẢNH VÀ ĐỘNG CƠ PHƯƠNG PHÁP LUẬN

Tại Mục 4.3 (Monte Carlo Cấp A), mô hình mô phỏng dựa trên tác tử (ABM) đã thực thi trên 1.000 thế giới đối chiếu MAIN (so sánh Token-Weighted, Quadratic Voting, Capping) và 200 thế giới Vote-Escrow riêng biệt. Kết quả ban đầu cho thấy Quadratic Voting và Capping ghi nhận số ca bị thao túng thành công cao gấp đôi so với Token-Weighted (35 và 36 ca so với 17 ca trên 709 thế giới đủ điều kiện).

Tuy nhiên, đợt kiểm toán độc lập V2 (`chapter4/experiments/monte_carlo_main_audit_v2/`) đã chỉ rõ rằng:
1. Toàn bộ 19 ca chênh lệch vượt trội của QV và Capping đến từ duy nhất họ tấn công phân tách ví Sybil (SPLIT).
2. Trong 452 thế giới thuộc các họ tấn công không phân tách ví (SWITCH, BRIBE_E, MOBILIZE), năng lực phòng thủ của ba cơ chế là tương đương tuyệt đối: TW đạt 17 ca, QV đạt 16 ca, Capping đạt 17 ca.
3. Kịch bản SPLIT trong mô hình vận hành dưới tiền đề tác tử là **Informed Proposer** (người đề xuất có chủ đích từ trước), có khả năng biết trước nội dung đề xuất và phân bổ tài sản trước snapshot.

Do đó, Mục 4.4 được thiết kế nhằm trả lời câu hỏi cốt lõi: **Các kết luận so sánh giữa các cơ chế quản trị có tính ổn định đến mức nào khi ta thay đổi tỷ trọng kịch bản, điều kiện tiếp cận thông tin, số lượng ví phụ, mức trần biểu quyết và ngân sách tấn công?**

---

## 2. TÁM CÂU HỎI NGHIÊN CỨU TRỌNG TÂM CỦA MỤC 4.4

Phân tích độ nhạy được định hướng để giải quyết thấu đáo 8 câu hỏi khoa học:

1. **Độ nhạy theo thành phần kịch bản:** Thứ tự an toàn tương đối giữa Token-Weighted, Quadratic Voting và Capping biến đổi như thế nào khi tỷ trọng các cơ hội phân tách ví Sybil ($p$) dịch chuyển trong toàn miền $[0, 1]$?
2. **Điểm chuyển thứ tự (Crossover Point):** Tồn tại hay không một ngưỡng tỷ trọng $p^*$ mà tại đó Quadratic Voting chuyển từ cơ chế phòng thủ tốt hơn Token-Weighted sang cơ chế dễ bị tổn thương hơn? Khoảng bất định của ngưỡng này là bao nhiêu?
3. **Độ nhạy theo điều kiện thông tin:** Nếu loại bỏ giả định Informed Proposer (tác tử là cử tri thông thường không biết trước đề xuất), năng lực phòng thủ của QV và Capping thay đổi ra sao?
4. **Độ nhạy theo số lượng ví phụ:** Khi một lượng VP cố định được chia thành $k \in \{1, 2, 4, 8\}$ ví, đòn bẩy quyền lực của tác tử tăng trưởng như thế nào dưới luật căn bậc hai (QV) và luật trần (Capping)?
5. **Độ nhạy theo mức trần Capping:** Khi ngưỡng trần thay đổi từ $25.000$ đến $200.000$ VP, tỷ lệ kiềm tỏa cá voi trung thực và khả năng chia ví vượt trần biến đổi ra sao?
6. **Độ nhạy theo ngân sách tấn công:** Khi ngân sách được co giãn từ $0.5\times$ đến $2.0\times$, tỷ lệ đủ điều kiện (eligibility), tỷ lệ kích hoạt (attempt) và tỷ lệ thành công thay đổi như thế nào giữa các họ chiến lược?
7. **Tác động tương tác:** Mức độ tương tác giữa số lượng ví phụ ($k$) và ngưỡng trần Capping diễn ra như thế nào? Có ngưỡng trần nào vô hiệu hóa được hành vi chia ví không?
8. **Phân tích Vote-Escrow riêng biệt:** Độ dài thời gian khóa còn lại và tỷ lệ tài sản bị khóa tác động thế nào đến sức mạnh phòng thủ của cơ chế Vote-Escrow?

---

## 3. PHÂN ĐỊNH HAI PHƯƠNG THỨC PHÂN TÍCH ĐỘ NHẠY

Để bảo đảm tính trung thực học thuật, nghiên cứu phân định tuyệt đối giữa hai phương thức tiếp cận:

```
                            ┌──────────────────────────────────────────────┐
                            │    PHÂN TÍCH ĐỘ NHẠY MÔ HÌNH ABM (MỤC 4.4)   │
                            └──────────────────────┬───────────────────────┘
                                                   │
                ┌──────────────────────────────────┴──────────────────────────────────┐
                ▼                                                                     ▼
┌──────────────────────────────────────────────┐       ┌──────────────────────────────────────────────┐
│  LOẠI A: ĐỘ NHẠY DO TÁI TRỌNG SỐ KỊCH BẢN    │       │  LOẠI B: ĐỘ NHẠY DO MÔ PHỎNG LẠI THAM SỐ     │
├──────────────────────────────────────────────┤       ├──────────────────────────────────────────────┤
│ • Dựa trên dữ liệu gốc 709 thế giới MC 4.3   │       │ • Chạy lại mô hình với tham số đầu vào mới   │
│ • Giữ nguyên hành vi bên trong từng họ       │       │ • Thay đổi tập hành động khả thi và thỏa dụng│
│ • Quét tỷ trọng p từ 0 đến 1                 │       │ • Khảo sát: Thông tin, Số ví, Trần, Ngân sách│
│ • Bootstrap ghép cặp theo world_id           │       │ • Bảo toàn nguyên vẹn dữ liệu MC 4.3 cũ      │
│ • KHÔNG gọi là một đợt mô phỏng hành vi mới  │       │ • Master seed mới: 4302028                   │
└──────────────────────────────────────────────┘       └──────────────────────────────────────────────┘
```

### Phương thức Loại A: Tái trọng số có điều kiện (Conditional Reweighting)
- **Bản chất:** Giữ nguyên các tỷ lệ thành công có điều kiện đã quan sát được trong Mục 4.3:
  - Phân nhóm SPLIT ($n = 257$): $R_{\text{TW}} = 0/257 = 0\%$, $R_{\text{QV}} = 19/257 = 7,39\%$, $R_{\text{CAP}} = 19/257 = 7,39\%$.
  - Phân nhóm Không SPLIT ($n = 452$): $R_{\text{TW}} = 17/452 = 3,76\%$, $R_{\text{QV}} = 16/452 = 3,54\%$, $R_{\text{CAP}} = 17/452 = 3,76\%$.
- **Hàm tái trọng số:** Với $p$ là tỷ trọng cơ hội thuộc họ SPLIT trong tổng thể cơ hội đủ điều kiện:
  $$R_m(p) = p \cdot R_{m,\text{SPLIT}} + (1 - p) \cdot R_{m,\text{OTHER}}$$
- **Phân tích bất định:** Sử dụng phương pháp Bootstrap ghép cặp theo đơn vị world (10.000 lần lặp) để thiết lập khoảng tin cậy 95% cho $R_m(p)$ và chênh lệch ghép cặp $\Delta_{m_1 - m_2}(p)$.

### Phương thức Loại B: Tái mô phỏng tham số và hành vi (Parametric Re-simulation)
- **Bản chất:** Cấu hình lại các biến ngoại sinh của mô hình ABM, kích hoạt lại bộ suy luận quyết định của tác tử, cập nhật sổ cái tài nguyên và tính toán lại kết quả biểu quyết.
- **Phạm vi khảo sát:**
  - *Môi trường thông tin:* Informed Proposer vs. Uninformed Voter vs. Blocked SPLIT.
  - *Số ví phụ:* $k \in \{1, 2, 4, 8\}$.
  - *Ngưỡng trần Capping:* $\text{cap} \in \{25.000, 50.000, 100.000, 200.000\}$ VP.
  - *Ngân sách tấn công:* Hệ số co giãn $\in \{0.5\times, 1.0\times, 1.5\times, 2.0\times\}$.
  - *Tương tác chéo:* Ma trận $4 \times 4$ giữa số ví phụ và ngưỡng trần.
  - *Vote-Escrow độc lập:* Tỷ lệ thời gian khóa còn lại $\in \{0.25, 0.5, 1.0\}$.

---

## 4. MA TRẬN KHẢO SÁT VÀ NGUYÊN TẮC THIẾT KẾ THÍ NGHIỆM

| Nhóm tham số | Miền giá trị khảo sát | Quy mô thực nghiệm | Chỉ tiêu đo lường chính |
|---|---|---|---|
| **Tỷ trọng SPLIT ($p$)** | $p \in [0, 1]$ (Lưới 101 điểm + 9 mốc chuẩn) | Phân tích Loại A trên 709 thế giới gốc | $R_m(p)$, $\Delta_{\text{QV-TW}}$, $\Delta_{\text{CAP-TW}}$, Điểm cắt $p^*$ |
| **Quyền thông tin SPLIT** | `INFORMED_PROPOSER`, `UNINFORMED_VOTER`, `BLOCKED` | 257 thế giới SPLIT $\times$ 3 cơ chế | Tỷ lệ khả thi, tỷ lệ kích hoạt, tỷ lệ đảo kết quả |
| **Số lượng ví phụ ($k$)** | $k \in \{1, 2, 4, 8\}$ | 257 thế giới SPLIT $\times$ 3 cơ chế | Tổng trọng số biểu quyết, tỷ lệ lật ngược kết quả |
| **Ngưỡng trần Capping** | $\text{cap} \in \{25k, 50k, 100k, 200k\}$ VP | 1.000 thế giới MAIN | Số ca kiềm chế cá voi, Gini, HHI, số ca bị chia ví |
| **Ngân sách tấn công** | Tỷ lệ co giãn $\{0.5\times, 1.0\times, 1.5\times, 2.0\times\}$ | 1.000 thế giới MAIN $\times$ 3 cơ chế | Tỷ lệ đủ điều kiện, tỷ lệ kích hoạt theo từng họ |
| **Tương tác $k \times \text{cap}$** | Ma trận $4 \times 4$ (16 cấu hình) | 257 thế giới SPLIT $\times$ 16 cấu hình | Tỷ lệ xuyên thủng trần Capping theo số ví |
| **Khóa Vote-Escrow** | Thời gian khóa còn lại $\{0.25, 0.5, 1.0\}$ | 200 thế giới VE độc lập | Trọng số thời gian hữu hiệu, tỷ lệ thành công VE |

---

## 5. CAM KẾT PHƯƠNG PHÁP LUẬN VÀ GIỚI HẠN DIỄN GIẢI

1. **Bảo toàn tính toàn vẹn dữ liệu cũ:** Tuyệt đối không sửa đổi, xóa bỏ hoặc ghi đè bất kỳ tệp tin nào thuộc `chapter4/experiments/monte_carlo_main/` hay `chapter4/experiments/monte_carlo_pilot/`.
2. **Cách ly hoàn toàn ngoài mạng (Offline Isolation):** Mọi mã nguồn chạy trong môi trường ngắt kết nối mạng với kiểm tra cấm socket.
3. **Bảo tồn tài nguyên:** Việc chia nhỏ ví trong mọi trường hợp phải bảo toàn chính xác tổng VP nguồn ($\sum \text{VP}_{\text{wallet}} = \text{VP}_{\text{source}}$).
4. **Không suy diễn ngoài mô hình:** Kết quả phân tích độ nhạy phản ánh các đặc tính toán học và động lực học hành vi bên trong mô hình mô phỏng giả định, không đồng nhất với xác suất hay tần suất thao túng thực tế quan sát được trên chuỗi khối của Decentraland DAO.
