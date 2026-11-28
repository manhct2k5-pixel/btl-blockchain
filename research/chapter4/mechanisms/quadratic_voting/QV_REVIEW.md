# Rà soát khoa học và kỹ thuật

## Đã hoàn thành trong 4.2.2

1. Phân biệt QV cổ điển, căn trọng số ví và Snapshot QV, đọc tài liệu cùng mã nguồn đã chốt commit trước khi triển khai.
2. Chọn duy nhất biến thể căn VP, một choice, toàn tín dụng giả định theo ví và proposal. Không gọi là QV cổ điển đầy đủ.
3. Dùng WeightPolicy/OutcomePolicy cũ qua lớp bổ sung. Engine import đúng đường dẫn, không thay Governance bằng fallback.
4. Xây OutcomePolicy thử nghiệm riêng; từ chối threshold VP cũ. Bộ lọc ngữ nghĩa độc lập với scores/outcome.
5. Giữ đủ 1.023 dòng và 63.662 phiếu, đối soát tally raw toàn bộ; 943 đánh giá và 80 chưa đánh giá.
6. Báo riêng 169 thay đổi so lịch sử, 37 thay đổi trọng số dưới cùng chính sách, 142 thay đổi chính sách với VP tuyến tính. Không gộp hoặc diễn giải thành thành công phòng thủ.
7. Kiểm rủi ro chia ví với nguồn VP cố định, không nhận dạng chủ ví thực.
8. Giữ trace hành vi cũ; bộ phụ chỉ phục vụ đánh giá. Không tuyên bố phản ứng chiến lược.
9. 190 bài kiểm đạt, hai lượt toàn mẫu ngoại tuyến, chín tệp kết quả tái lập; 1.442 tệp cũ không đổi.

## Giới hạn còn lại

| Vấn đề | Trạng thái và tác động |
| --- | --- |
| Quy tắc mới không quorum | Giả định được công bố; không được quy mọi thay đổi cho hàm căn |
| Đơn vị và mốc 1 VP | Tường minh trong mã; không có quy đổi USD hay back-scaling |
| Tín dụng liên đề xuất | Chưa triển khai; mỗi ví/proposal có phạm vi độc lập |
| Cường độ tự chọn và phần dư | Chưa triển khai; dữ liệu chỉ hỗ trợ phép cố định choice |
| Họ quy tắc early/abstain | 80 đề xuất giữ chưa đánh giá; không suy kết quả chung cả B |
| Số học căn | Hiển thị gần đúng; outcome có chứng nhận, có trạng thái chưa giải tại giới hạn |
| Chủ thể thật và Sybil | Không biết đầy đủ; 6.004 ví không phải 6.004 người đã xác minh |
| Quyền snapshot, deployment | Nguồn lịch sử đã đối soát nhưng chưa chứng nhận runtime production |
| DEFAULT/ngân sách/nhãn chính thức | Giữ bất định cũ; không sửa Baseline |
| Niềm tin và phản ứng chiến lược | Chưa có mô hình phụ thuộc cơ chế đủ căn cứ |
| Eligible population và thực thi | Chưa biết; không tính turnout, thực chi hoặc causal effect |
| Tấn công và phòng thủ | Chưa đo xác suất thành công, chưa tối ưu, chưa chạy Monte Carlo |

Có thể chuyển sang đặc tả mục 4.2.3 theo cùng hợp đồng so sánh sau khi nhiệm vụ đó được giao. 4.2.2 không làm cho dữ liệu đủ để tuyên bố QV tối ưu hoặc tiến hành thí nghiệm tấn công đã hiệu chỉnh. Không triển khai Vote-Escrow, Capping hoặc độ nhạy trong thư mục này.
