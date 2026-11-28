# Phạm vi kết luận về hệ thống hiện tại

## Kết luận

Đã xác định các điều kiện tới hạn có điều kiện trên 1.023 đề xuất B binding lịch sử 2021–2023. Chưa xác định điểm tới hạn của toàn bộ Decentraland năm 2026. Trong 1.011 đề xuất gần đây, hồ sơ Baseline chưa có ánh xạ phiên bản Governance lịch sử đủ điều kiện; không có đề xuất nào trong tập này được tính ngưỡng mới ở mục 3.3.2.

Ngày rà soát theo bối cảnh làm việc là 18/11/2026. Không đồng nhất ngày rà soát với ngày cập nhật hay hiệu lực của trang web. Các quan sát trực tuyến chỉ phục vụ đánh giá thiếu bằng chứng; chương trình tính toán không truy cập mạng, không chạy lại thu thập dữ liệu.

## Những gì nguồn công khai bổ sung được

README của [kho Governance chính thức](https://github.com/decentraland/governance) mô tả cấu hình ngưỡng qua biến môi trường. Nó không cung cấp lịch sử giá trị production tương ứng từng đề xuất. Vì vậy một giá trị ví dụ trong README không được dùng thay trường ngưỡng lịch sử.

Nguồn [outcome.ts trên nhánh master](https://raw.githubusercontent.com/decentraland/governance/master/src/entities/Proposal/outcome.ts) được đọc khi rà soát nhận diện cả DEFAULT_CHOICES và cặp yes/no. [utils.ts cùng nhánh](https://raw.githubusercontent.com/decentraland/governance/master/src/entities/Proposal/utils.ts) có khai báo DEFAULT_CHOICES. Đây là chứng cứ về nội dung nhánh được đọc, chưa phải deployment hoặc lịch sử dependency. Đặc biệt, nó không cho phép thay nhánh abstain_default ứng viên của năm trường hợp vướng khác trong 3.3.1 bằng mã nhánh hiện nay để tăng số nghiệm.

[Hướng dẫn điều kiện tham gia](https://docs.decentraland.org/dao/dao/what-do-you-need-to-participate) giải thích trọng số theo tài sản ở thời điểm tạo đề xuất. Nội dung khái quát này chưa cung cấp tập eligible nonvoters, toàn bộ tham số scoring hoặc phiên bản triển khai tại từng snapshot. [Hướng dẫn cơ chế DAO](https://docs.decentraland.org/dao/dao/how-does-the-dao-work) phân biệt bỏ phiếu và lớp thực thi. Không suy từ trang giới thiệu rằng toàn bộ lịch sử quyết định thủ công đã được xác minh.

URL và giới hạn từng quan sát được lưu trong CURRENT_EVIDENCE.json. Nhánh master là nguồn có thể thay đổi; chưa khóa được quan hệ deployment theo thời gian nên các file này không được dùng làm quy tắc số cho giai đoạn mới. Tài liệu trực tuyến hiện diện không tự chứng minh mọi giai đoạn đến năm 2026 dùng cùng mã.

## Điều kiện cần để tính riêng giai đoạn gần đây

| Bước cần xác minh | Chứng cứ cần có | Điều kiện cho phép tính |
| --- | --- | --- |
| Outcome và lựa chọn | Commit và dependency bất biến; lịch sử deployment theo khoảng thời gian | Ánh xạ được từng đề xuất, không chỉ chọn commit gần nhất |
| Ngưỡng | Cấu hình production hoặc ảnh đề xuất đúng thời điểm | T, labels và trạng thái không suy từ ví dụ hoặc API hiện tại thay lịch sử |
| Scoring và snapshot | Strategy version, params, network, block, state các nguồn và ủy quyền | Tái dựng VP hợp lệ và xử lý quyền ghi đè mà không đếm đôi |
| Phiếu cuối | Đủ dữ liệu, cập nhật hoặc thay phiếu, trạng thái final | Tái dựng tally và đối chiếu Snapshot trước khi dùng outcome chính thức |
| Lớp ngoài tally | Nhật ký điều chỉnh, ngân sách, quyết định và thực thi | Giữ outcome tính từ phiếu tách khỏi quyết định hành chính |
| Nguồn lực thực tế | Tập eligible không vote, quyền kiểm soát, kênh huy động và dữ liệu kinh tế | Chỉ khi đủ mới thu hẹp S2 hoặc định giá tiền |

Nếu có đủ năm lớp dữ liệu đầu cho một tập con, có thể lập cohort riêng, kiểm thử parity và điểm biên, sau đó lặp phép phân tích theo đúng quy tắc của tập con. Nguồn cung và chi phí tiền vẫn cần điều kiện riêng. Nhiệm vụ này chưa đạt điều kiện ánh xạ đó nên không tính mới cho 1.011 đề xuất.

## Cách diễn đạt trong báo cáo

Giữ nguyên tên mục theo đề cương của nhóm. Ngay dưới tên mục, nên ghi: “Phân tích các điều kiện tới hạn trên mẫu lịch sử 2021–2023 và đánh giá khả năng suy rộng tới hệ thống hiện tại.” Đây là đề xuất diễn đạt phạm vi bằng chứng, không tự thay đổi đề cương. Không công bố một ngưỡng VP hoặc ngân sách đại diện toàn Decentraland năm 2026.
