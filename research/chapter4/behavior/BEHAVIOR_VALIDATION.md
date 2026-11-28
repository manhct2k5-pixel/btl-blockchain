# Kiểm chứng luật hành vi

## Phạm vi

Đã chạy 49 kiểm thử hành vi và 33 kiểm thử hồi quy khởi tạo, không lỗi/thất bại. Không sửa module/API, dữ liệu hoặc báo cáo cũ. Xem VERIFICATION.json và hai TEST_LOG/INITIALIZATION_REGRESSION_LOG.

Có ba mức phải phân biệt: kiểm logic toán học và điều kiện; kiểm tích hợp với engine/khởi tạo; kiểm phù hợp thực nghiệm. Hai mức đầu đã thực hiện trong phạm vi bên dưới. Mức thực nghiệm về động cơ ví thật chưa thực hiện.

## Fixture tổng hợp

Chỉ có bốn tác tử tổng hợp, hai proposal và năm context. Tất cả quyền, VP, utility, epsilon, lịch và tín hiệu là khai báo kiểm thử. Không lấy choice thực để tạo sở thích.

| Kết quả fixture | Giá trị |
| --- | ---: |
| Lượt quyết định | 9 |
| Bỏ phiếu lần đầu | 3 |
| Thay phiếu | 1 |
| Giữ phiếu | 2 |
| Chờ/không tham gia | 3 |

Proposal SYNTHETIC_BINARY có vector cuối [10,3], hai phiếu và ngưỡng 10. SYNTHETIC_MULTI có ba lựa chọn for/against/invalid, vector [6,0,0], một phiếu và ngưỡng 5. Cả hai cho ACCEPTED theo đúng rule ứng viên lấy từ catalog. Đây là kết quả kiểm phần mềm, không phải hai proposal Decentraland hoặc đánh giá token-weighted voting ở 4.2.1.

## Những trường hợp được kiểm

Lợi ích dương/âm; hòa giữa lựa chọn; Delta U đúng epsilon; quyền bị từ chối hoặc thiếu; VP 0; chính sách không cho dùng quyền giả định; thiếu budget so với budget không đủ; nhận tín hiệu và không nhận sớm; thay phiếu được phép/bị cấm; ba choices; threshold equality; nhiều ví dùng chung tiền; input order; thiếu cấu hình, sai network/block và dấu đơn vị.

Một kiểm hand calculation cho utility bằng −6 từ phân phối và chi phí đã khai báo. Trace được kiểm không chứa nhãn cuối hoặc retained oracle để chọn hành động. Thay scores/nhãn hành chính không đổi lựa chọn cơ sở. VP khi thay được trừ trước/cộng sau và số phiếu giữ nguyên.

## Đồng thời và tài khoản

Khi hai ví cùng principal cùng muốn chi vượt tiền trước lô, cả hai hành động cần tiền bị hủy theo chính sách. Khi đủ tiền, chi đúng tổng thực hiện, không nhân ngân sách. Các view của một giây đều chụp trước commit; đảo thứ tự contexts không đổi kết quả.

Ngân sách thiếu giữ null khi hành động không cần tiền theo khai báo. Nếu cần tiền mà thiếu đồng hoặc không có số dư, readiness từ chối. Không lấy VP làm tiền.

## Tái lập và toàn vẹn

Chạy lại fixture với socket bị chặn cho 8 tệp giống byte. 1350 tệp trước nhiệm vụ giữ nguyên hash. Seed 19 được lưu; không sử dụng RNG, không Monte Carlo. INPUT_AUDIT ghi hồ sơ đã đọc.

## Những giới hạn chưa được kiểm chứng thực nghiệm

Chưa biết sở thích, ngân sách, quyền mới, niềm tin hoặc phản ứng thật. Chính sách tín hiệu, lịch, epsilon và điều kiện VP dương đều là giả định. Chưa có mạng xã hội, phản ứng nội sinh theo tally, tín dụng hoặc giao dịch chiến lược. Không báo accuracy, causal effect hoặc xác suất tấn công.

Có thể chuyển sang thiết kế 4.2.1 có điều kiện sau khi chốt cohort, rule, quyền và cấu hình; chưa thực hiện thí nghiệm so sánh của mục đó. Trước mô phỏng tấn công còn cần payoff, nguồn lực, kênh huy động, cam kết, thông tin, phản ứng và định nghĩa thành công riêng.
