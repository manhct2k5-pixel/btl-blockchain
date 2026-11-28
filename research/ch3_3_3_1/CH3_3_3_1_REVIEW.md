# Rà soát khoa học và tái lập

## Kiểm tra đã hoàn tất

27 kiểm thử đạt, không lỗi và không thất bại. Xem `TEST_LOG.txt`. Các fixture kiểm tra trực tiếp điểm bằng ngưỡng, hòa, đầu mút mở, số thập phân, chênh lệch lớn, abstain, invalid, nhãn lặp và phiên bản thiếu. Bộ liệt kê lưới nhỏ so sánh miền nghiệm với gọi Governance trực tiếp; bộ liệt kê toàn bộ tập con đối chiếu cả thuật toán chia đôi và nhánh có cận. Giới hạn nút bằng 0 kiểm tra thuật toán không nhận cận trên thành tối ưu.

Kiểm tra chứng nhân riêng đọc lại CSV và đánh giá 2,233 dòng bằng Governance, đối chiếu tổng phản thực tế, tổng trọng số ví, số ví và điều kiện đầu mút. Đây là kiểm tra chứng nhân độc lập với phép tìm điểm tối ưu, dùng chung lõi Governance đã kiểm chứng; không phải một implementation Governance độc lập hoàn toàn.

Chạy lại toàn bộ bằng mạng bị vô hiệu hóa cho 4 CSV giống từng byte. 1,206 tệp có trước nhiệm vụ giữ nguyên SHA256. Kiểm tra provenance xác minh raw và normalized theo hồ sơ nguồn. `VERIFICATION.json`, `PROTECTED_INPUTS.json`, `OUTPUT_MANIFEST.json` và `REPLAY_LOG.txt` ghi bằng chứng. Hàm runner cũng kiểm tra khóa duy nhất, liên kết metadata, phiếu, validation và catalog; tái dựng cả A/B và outcome gốc trước khi tối ưu.

## Đánh giá chứng minh

Tính đầy đủ của S1/S2 đến từ phân hoạch tại tất cả điểm đổi dấu của các so sánh affine trong họ Governance được hỗ trợ, không đến từ việc chương trình chạy thành công. Các khoảng mở và điểm biên được xét riêng. S3 chỉ báo tối ưu khi có chứng minh trong miền một nguồn, một đích. Cận trên hữu hạn không có tỷ lệ xấp xỉ được chứng minh; không gọi 273 trường hợp đó là nghiệm tối ưu hoặc gán độ chính xác phần trăm.

## Giới hạn còn lại

Mọi kết quả phụ thuộc phiên bản Governance ứng viên. Deployment production chưa được xác minh cho toàn bộ mẫu; 49 đề xuất có khoảng trống chứng cứ DEFAULT và 10 có cờ lớp ngân sách chưa xác minh. DEFAULT được giữ như giả định ứng viên có gắn cờ, không được nâng thành sự thật triển khai. Không áp dụng các quy tắc này cho 1.011 đề xuất gần đây chưa có phiên bản lịch sử phù hợp. Không suy ra khả năng thay đổi quyết định quản trị thủ công hoặc thực thi từ tally phản thực tế.

Chưa tối ưu phối hợp nhiều nguồn hoặc nhiều đích; nhãn bất khả thi không áp dụng cho mọi hình thức thao túng. S2 chưa biết nguồn cung và tính không chia được của VP ngoài mẫu tham gia. S1 là phép nới lỏng quyền kiểm soát phiếu. S3 chứng minh tổ hợp trọng số có thể đảo tally, không chứng minh sự đồng ý, nhân thân hay khả năng mua chuộc của chủ ví. Chứng nhận không công bố danh sách địa chỉ mục tiêu.

Việc tái lập byte không tự chứng minh đúng quy tắc triển khai. Bảy sai khác, 49 DEFAULT và cờ ngân sách phải được giữ khi diễn giải. Giá trị tối thiểu hoặc infimum chỉ có hiệu lực đối với mục tiêu cụ thể đã chọn. Không dùng FINISHED như đồng nghĩa REJECTED.

## Mức sẵn sàng

Mục 3.3.1 đủ để báo cáo phân tích phản thực tế có điều kiện trên dữ liệu lịch sử. Có thể dùng các kết quả làm đầu vào xây dựng câu hỏi cho 3.3.2, nhưng chưa đủ căn cứ khẳng định điểm tới hạn của hệ thống hiện tại. Cần xác minh phiên bản triển khai hiện tại, scoring, tập ví đủ điều kiện, quyền huy động và dữ liệu kinh tế đúng thời điểm. Nhiệm vụ này không thực hiện 3.3.2, ABM hoặc Monte Carlo.
