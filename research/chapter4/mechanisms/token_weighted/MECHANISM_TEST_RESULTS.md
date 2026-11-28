# Kiểm thử và kiểm chứng cơ chế

## Kết quả cuối

| Bộ kiểm | Số bài đạt |
| --- | ---: |
| Cơ chế mới | 31 |
| Khởi tạo 4.1.1, mã không đổi | 33 |
| Hành vi 4.1.2, mã không đổi | 49 |
| Baseline chuẩn bị dữ liệu, mã không đổi | 45 |

Không lỗi hoặc thất bại trong lần kiểm cuối. Log riêng: TEST_LOG, INITIALIZATION_REGRESSION_LOG, BEHAVIOR_REGRESSION_LOG và PREPARATION_BASELINE_REGRESSION_LOG. Việc từng gặp trùng tên runner được ghi ở MECHANISM_DESIGN; không che bằng sửa tests cũ.

## Các bất biến được kiểm độc lập

Tổng cuối bằng tổng mỗi phiếu hiện hành; component/delegation không cộng thêm; thập phân chính xác; proposal tách biệt; duplicate hoặc batch lỗi không để lại cập nhật; replacement giữ count và chuyển đúng VP; time/network/block và quyền/basis phải đúng; VP/component âm hoặc không hữu hạn bị từ chối.

Kiểm Yes/No, nhiều choices, abstain và invalid theo rule; threshold equality và tie; ACCEPTED khác execution; nhãn chính thức không điều chỉnh outcome. Policy không tương thích đơn vị bị từ chối khi dùng Governance/ngưỡng cũ.

Gini được đối chiếu công thức chênh lệch từng cặp trên fixture, HHI có kết quả tính tay; V=0 để không xác định. Kiểm tích hợp đối chiếu toàn bộ trace/views/tài khoản với hành vi nguyên bản, không chỉ so outcome.

## Kiểm bằng dữ liệu lịch sử

1.023/1.023 khớp tally/count/outcome của Baseline chuẩn bị; 1.016/1.023 khớp nhãn quản trị, bảy mismatch vẫn giữ. 63.662 phiếu được kiểm nguồn và tính lại, không thay rule để tăng số khớp.

## Tái lập

Chạy hai nhánh với socket mạng bị chặn cho 11 tệp kết quả giống từng byte. 1391 tệp có trước nhiệm vụ giữ nguyên hash. Engine import đúng file, có SHA trong SUMMARY.

## Giới hạn

Kiểm module, kiểm tích hợp và kiểm khớp lịch sử không đồng nghĩa kiểm định utility hoặc deployment production. Fixture nhỏ chưa là đánh giá hành vi thực; khớp 100% với cùng engine không phải hai cách triển khai Governance độc lập.

Không có tỷ lệ tấn công, Monte Carlo, cơ chế phòng thủ khác hoặc phân tích độ nhạy trong nhiệm vụ này.
