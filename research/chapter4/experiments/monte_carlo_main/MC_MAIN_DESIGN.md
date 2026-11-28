# THIẾT KẾ THÍ NGHIỆM MONTE CARLO CHÍNH THỨC CẤP A (MỤC 4.3)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ thí nghiệm:** Cấp A (`A_SYNTHETIC_ASSUMPTION`) – Mô phỏng kiểm chứng logic quy trình và tính toán phân tích trên phân phối giả định đã đóng băng.  
**Thư mục làm việc:** `chapter4/experiments/monte_carlo_main/`

---

## 1. MỤC TIÊU VÀ CÂU HỎI NGHIÊN CỨU

Thí nghiệm Monte Carlo chính thức Cấp A được thiết kế nhằm trả lời câu hỏi khoa học trọng tâm:

> **Trong các thế giới giả định được xác định trước, cơ chế biểu quyết có ảnh hưởng như thế nào đến khả năng một hành động thao túng làm thay đổi kết quả biểu quyết (outcome), chi phí thực hiện và mức độ tập trung quyền biểu quyết?**

Để đảm bảo tính khách quan và đo lường định lượng chính xác, câu hỏi trung tâm được cụ thể hóa thành 6 mục tiêu đo lường:

1. **Khả năng hành động được thực hiện (Attempt Probability):** Tỷ lệ tác tử tấn công quyết định kích hoạt hành động (`attempted == True`) trên tổng số cơ hội đủ điều kiện cấu trúc và ngân sách (`eligible == True`).
2. **Khả năng thay đổi kết quả (Outcome Flip / Policy Success):** Tỷ lệ hành động thao túng đảo ngược thành công kết quả từ `REJECTED` (nhánh đối chứng không tấn công) sang `ACCEPTED` (nhánh có tấn công đạt mục tiêu).
3. **Chi phí tài chính và chi phí lợi ích (Cost Structure):** Phân tích tách bạch chi phí tiền tệ chuyển giao ròng (`TEST_COIN`), phí giao dịch và các chi phí cơ hội, chi phí rủi ro, chi phí vốn đo bằng đơn vị hữu dụng (`CHI_i`) khi tấn công thành công, thất bại hoặc tự từ chối.
4. **Khác biệt ghép cặp giữa các cơ chế (Paired Comparative Differences):** So sánh đối đầu từng cặp (`TW` so với `QV`, `TW` so với `CAP`, `QV` so với `CAP`) trên cùng một thế giới mô phỏng (cùng ví, ngân sách, sở thích, niềm tin ngoại sinh) để triệt tiêu phương sai giữa các thế giới.
5. **Tác động lên mức độ tập trung quyền biểu quyết (Concentration Metrics):** Đánh giá hệ số Gini và chỉ số HHI ở cả cấp độ ví (`wallet`) và cấp độ chủ thể kiểm soát (`controller`) trước và sau khi hành động diễn ra.
6. **Thời gian biểu diễn theo đồng hồ mô phỏng (Simulated Temporal Dynamics):** Đo lường thời gian từ khi công bố (`published_at`), thời điểm ra quyết định (`decision_at`), thời điểm hành động có hiệu lực (`action_completed_at`) đến khi kết thúc bỏ phiếu (`final_evaluation`).

### Nguyên tắc khoa học bất di bất dịch:
- **Không coi tổng số proposal ACCEPTED là thước đo hiệu quả phòng thủ.** Một cơ chế có nhiều proposal được thông qua không đồng nghĩa với việc cơ chế đó chống thao túng tốt hơn.
- **Không mặc định cơ chế làm giảm Gini sẽ làm giảm xác suất thao túng.** Cơ chế phân tán quyền (như Quadratic Voting hay Capping) có thể tạo ra các lỗ hổng chiến lược mới (như phân chia ví Sybil SPLIT).
- **Không ngoại suy kết quả Cấp A thành xác suất thao túng ngoài đời thực của Decentraland DAO.** Tất cả kết luận đều phụ thuộc vào bộ giả định đã đóng băng.

---

## 2. THIẾT KẾ HAI NHÓM THÍ NGHIỆM ĐỘC LẬP

Để tôn trọng bản chất khác biệt của các cấu trúc tài sản và cơ chế bỏ phiếu, thí nghiệm được phân thành hai nhóm riêng biệt:

```
                            [ THÍ NGHIỆM CẤP A ]
                                     |
         +---------------------------+---------------------------+
         |                                                       |
   [ NHÓM MAIN ]                                           [ NHÓM VOTE-ESCROW ]
   1.000 Thế giới duy nhất                                 200 Thế giới duy nhất
   So sánh ghép cặp 3 chiều:                               Không ghép cặp với MAIN
   - Token-Weighted (TW)                                   - Vote-Escrow (veMANA)
   - Quadratic Voting (QV)                                 Tài sản gốc: MANA (10–100)
   - Capping (CAP, ngưỡng 100k VP)                         Lịch khóa: [1 ngày, 1 năm]
   Tài nguyên chung, ví chung, beliefs chung               Đơn vị: VP tính theo thời gian khóa
   Tổng cộng: 3.000 lượt mô phỏng                          Tổng cộng: 200 lượt mô phỏng
```

### 2.1. Nhóm MAIN (So sánh ghép cặp 3 cơ chế: TW, QV, Capping)
- **Quy mô:** $N = 1.000$ thế giới độc lập, sinh từ Master Seed `4302027` với các dòng ngẫu nhiên độc lập (`STREAMS`).
- **Cơ chế so sánh:**
  1. `TW` (Token-Weighted): Biểu quyết theo trọng số token tuyến tính chuẩn.
  2. `QV` (Quadratic Voting có chặn): Trọng số biểu quyết là căn bậc hai của số dư VP hợp lệ ($\lfloor\sqrt{VP}\rfloor$).
  3. `CAP` (Capping): Giới hạn trần quyền biểu quyết tối đa $C = 100.000$ VP cho mỗi địa chỉ ví.
- **Thiết kế ghép cặp hoàn hảo (Matched Triplet Design):**
  Trong từng thế giới $i \in \{1, \dots, 1000\}$, cả 3 cơ chế đều nhận cùng một cấu hình thế giới giống hệt nhau:
  - Cùng danh sách ví nền và ví alias (`wallets`).
  - Cùng số dư VP ban đầu (`source_vp`) và chủ thể kiểm soát thực tế (`principals`).
  - Cùng ngân sách tiền mặt (`budget` tính bằng `TEST_COIN`).
  - Cùng ma trận giá trị quản trị (`governance_values`), giá trị thành công (`attacker_benefit`), và ngưỡng nhạy cảm $\epsilon$.
  - Cùng các niềm tin ngoại sinh (`beliefs_keep`, `beliefs_act`).
  - Cùng thời điểm snapshot, thời điểm tạo proposal và thời gian bỏ phiếu.
  - Cùng mục tiêu tấn công (`target_outcome = ACCEPTED`, `target_choice = 1 (Yes)`).
- **Mục tiêu ghép cặp:** Cho phép tính toán hiệu số trực tiếp $d_i = y_{B,i} - y_{A,i}$ trên từng thế giới, loại bỏ hoàn toàn các yếu tố nhiễu do phân phối ngẫu nhiên giữa các thế giới gây ra.

### 2.2. Nhóm Vote-Escrow (VE)
- **Quy mô:** $N = 200$ thế giới độc lập riêng biệt.
- **Cơ chế:** `VE` (Vote-Escrow theo mô hình veMANA).
- **Đặc thù tài sản:** Tác tử nắm giữ số dư MANA lỏng (`mana_balance`) từ 10 đến 100 MANA. Quyền biểu quyết veMANA được sinh ra thông qua hợp đồng khóa có kỳ hạn từ 1 ngày (`min_seconds = 86400`) đến 1 năm (`max_seconds = 31536000`), với công thức tính quyền tại thời điểm snapshot:
  $$VP_{w}(t_{snap}) = \text{amount} \times \frac{\max(0, \text{end} - t_{snap})}{\text{max\_seconds}}$$
- **Cách ly phân tích:** Không ép nhóm VE vào cùng phân phối nguồn lực hoặc so sánh ghép cặp trực tiếp với nhóm MAIN. Nhóm VE được đánh giá độc lập với vai trò khảo sát cơ chế cam kết thời gian.

---

## 3. CÁC HỌ CHIẾN LƯỢC TẤN CÔNG (ATTACK FAMILIES)

Mô hình triển khai 4 phương thức tấn công có cơ chế rõ ràng:

1. **`SWITCH` (Đổi phiếu trực tiếp):** Attacker sở hữu ví, tự đổi lựa chọn biểu quyết từ không bỏ phiếu hoặc bỏ No sang Yes.
2. **`BRIBE_E` (Hối lộ ủy thác kèm bảo chứng):** Attacker đăng tải công khai lời mời hối lộ (`offer`), khóa tiền bảo chứng đỉnh (`peak_escrow`), các cử tri khác ra quyết định dựa trên hàm hữu dụng cá nhân so sánh với ngưỡng $\epsilon$. Tiền chỉ được chuyển giao sau khi kiểm chứng cử tri đã bỏ phiếu đúng cam kết, phần dư được hoàn lại (`refund`).
3. **`MOBILIZE` (Vận động cử tri thụ động):** Attacker chi trả chi phí tổ chức để kêu gọi các cử tri nắm giữ quyền biểu quyết hợp lệ nhưng chưa bỏ phiếu tham gia bỏ phiếu ủng hộ proposal.
4. **`SPLIT` (Chia nhỏ ví Sybil):** Attacker phân chia số dư token từ một ví lớn sang nhiều ví phụ (`aliases`) trước thời điểm snapshot nhằm lách trần Capping hoặc khai thác tính lồi của Quadratic Voting.
   - *Yêu cầu bảo toàn:* Tổng VP sau phân bổ phải bằng đúng VP nguồn ban đầu.
   - *Yêu cầu thời gian:* Toàn bộ giao dịch phân bổ phải hoàn tất có hiệu lực trước thời điểm snapshot.

*(Ghi chú: FLASH thuần túy chỉ giữ dưới dạng kiểm tra bất biến, không cấp quyền biểu quyết vì token trả lại trong cùng giao dịch. HELD_LOAN chưa kích hoạt do chưa có mô hình hợp đồng nợ và lịch hoàn trả).*

---

## 4. QUY TRÌNH THỰC THI VÀ BẢO ĐẢM TOÀN VẸN

1. **Không can thiệp ngẫu nhiên (RNG Isolation):** Mỗi đặc tính của thế giới được rút từ một dòng seed riêng biệt (`vp`, `preferences`, `budgets`, `information`, `attack`, `ownership`, `locks`), được dẫn xuất tất định từ Master Seed.
2. **Không rò rỉ thông tin tương lai:** Quyết định của attacker chỉ dựa trên kỳ vọng ngoại sinh tại thời điểm `decision_at`, hoàn toàn độc lập với kết quả của nhánh đối chứng `no_attack_outcome`.
3. **Bảo toàn bất biến:**
   - Bảo toàn tiền tệ: Không có tiền sinh ra từ hư không.
   - Bảo toàn quyền biểu quyết: Quyền biểu quyết nguồn không tự tăng lên qua cơ chế phân bổ.
4. **Độc lập thứ tự cơ chế (Order Invariance):** Kết quả chạy của một thế giới không thay đổi khi trật tự thực thi giữa các cơ chế (`TW -> QV -> CAP` hay `CAP -> QV -> TW`) bị đảo ngược.
