# QC2 — kết quả thực nghiệm

Nguồn số: `summary.csv`, `seed_results.csv`, `proposal_results.csv`, `manifest.json` trong cùng thư mục.
Mạng và phản ứng là **giả định tổng hợp** dựa trên các tỷ trọng người dùng cung cấp; không phải phục hồi lịch sử ủy quyền.

## Chọn mức trần

Theo tiêu chí giữ ít nhất 95% VP tham gia baseline và giảm tỷ trọng ví lớn nhất, mức trần được chọn trong kịch bản cơ sở là **50%**. Top1 = 6.20%; tham gia = 82.12% tổng nguồn. Đây là lựa chọn có điều kiện trong mô hình, không phải ngưỡng tối ưu thực tế.

Tiêu chí 95% là quy tắc quyết định công khai, không tối ưu hóa theo nhãn kết quả thực tế. Bảng sau dùng pro_rata, phản ứng cơ sở, QC1/Sybil tắt. ± là độ lệch chuẩn giữa seed; CI 95% chi tiết nằm trong CSV.

| Trần | Top1 | Nakamoto | VP tham gia / nguồn | Đạt ngưỡng | VP mất / nguồn |
|---|---|---|---|---|---|
| 100% | 11.87% ± 0.55% | 37.39 ± 2.71 | 84.80% | 100.00% | 0.00% |
| 50% | 6.20% ± 0.11% | 51.68 ± 2.43 | 82.12% | 100.00% | 3.34% |
| 33% | 4.28% ± 0.08% | 66.86 ± 2.20 | 79.20% | 100.00% | 7.00% |
| 25% | 3.33% ± 0.07% | 73.78 ± 2.16 | 77.83% | 100.00% | 8.73% |
| 20% | 2.71% ± 0.07% | 78.02 ± 2.10 | 76.97% | 100.00% | 9.81% |

Trong lưới này, mọi cấu hình đều có tỷ lệ đạt ngưỡng 100%. QC1 không đổi kết quả thông qua khi các đề xuất đều dư ngưỡng; cần thêm các world gần ngưỡng để đánh giá đánh đổi của QC1. Không dùng kết quả này để kết luận QC1 có hay không có hiệu quả thực tế.

## Diễn giải và giới hạn

- QC2 chỉ giới hạn VP nhận ủy quyền; VP tự có của người nhận không bị cắt. Phần trả lại vẫn thuộc người ủy quyền.
- VP không tham gia là mất khỏi cuộc bỏ phiếu, không bị đốt khỏi sổ nguồn. `lost_vp_share` chỉ đo mất do xử lý phần bị trả; không cộng phần vắng mặt vốn có ở baseline.
- `returned_loss_rate` dùng VP bị trả làm mẫu số; baseline không có VP trả nên để trống, không gán 0. `explicit_abstain_vp`, `no_capacity_vp`, `self_declined_vp`, `redelegated_uncast_vp` tách bốn nguyên nhân.
- Nakamoto là số ví nhỏ nhất nắm **hơn 50%** VP đang tham gia; không phải hơn 50% tổng nguồn. Chỉ số theo chủ thể được xuất riêng để kiểm tra Sybil.
- QC1 được thêm mới: mỗi ví đóng góp tối đa `qc1_cap × threshold` vào ngưỡng Yes. Đa số Yes > No vẫn dùng VP đầy đủ. Đây là định nghĩa thí nghiệm được khai báo.
- Giá trị cap=100% hoặc `enabled=false` đi thẳng vào baseline, không áp trần và không lấy thêm số ngẫu nhiên.
- CI 95% dùng phân phối t trên trung bình từng seed; các đề xuất trong cùng seed không được coi là mẫu độc lập. Các cấu hình dùng cùng world/stream để ghép cặp.
- Chi phí tấn công tiền tối thiểu chưa xác định. Lõi cũ hạch toán một kế hoạch khai báo, không cung cấp bộ tối ưu tiền tối thiểu cho mạng QC2. Các ô này được để trống; không thay bằng VP hay 0.
- Số người ủy quyền, cạnh, thời điểm, xác suất tham gia và sở thích là giả định. Các tỷ trọng 57,4%, 104 người nhận, 57% top5, 18,2% top1 do người dùng cung cấp; 90,1% là kịch bản stress tùy chọn, không trộn mặc định vào mọi proposal.
- Sybil chia nguồn vào k ví cùng chủ thể, bảo toàn VP, lựa chọn và khả năng tham gia. Việc thực hiện vật lý, chi phí và khả năng mở ví chưa được xác minh.
- Mô hình áp cơ chế trước khi chốt phiếu. Không sửa quyền của snapshot lịch sử đã đóng.
- Nguồn mã đúng lúc chạy toàn bộ 30 seed được giữ trong `../source_at_run/`, chỉ mục hash `../RUN_SOURCE.json`. Bản mã hiện hành có kiểm tra bổ sung đầu vào; kiểm tra tương đương và tái lập nằm trong `../VALIDATION.json`.

## Hình

- `a_metrics_by_cap.png` / `.svg`: chỉ số theo trần (đường phản ứng, CI 95%).
- `b_concentration_participation.png` / `.svg`: đánh đổi tập trung và tham gia.
- `c_reaction_sensitivity.png` / `.svg`: độ nhạy theo phản ứng và chính sách trả.
