# Rà soát kết quả và điều kiện chuyển tiếp

## Phạm vi đã hoàn thành

Vote-Escrow được triển khai dưới dạng MANA-only, quyền tuyến tính theo thời gian còn lại và đóng băng tại snapshot. Có ledger hành động khóa tường minh, kiểm tài sản/controller và bảo toàn principal. Tmax một năm và min một ngày là giả định riêng. Không dùng Total VP lịch sử làm token khóa.

Capping dùng một trần tuyệt đối 100.000 VP theo ví sau Total VP, không phân bổ phần dư. Cấu hình được đóng băng trước lần tính outcome đầu; không thử nhiều trần, không chọn từ nhãn Governance hoặc chính phân bố proposal.

Đã kế thừa WeightPolicy, OutcomePolicy, BallotBox, môi trường và engine cũ. Policy quyết định chung giữ ngữ nghĩa QV nhưng kiểm đúng đơn vị từng trọng số. Không sửa Governance lịch sử hay giả ngưỡng cũ tương thích.

943 proposal chung cho Token-Weighted, QV và Capping. Toàn 1.023 proposal có dòng, 80 giữ chưa đánh giá. Capping đổi 40 outcome so Token-Weighted chung chính sách, 23 so QV chung chính sách, 176 so lịch sử khác chính sách. Các số đếm không đo phòng thủ.

VE chỉ có 12 fixture tổng hợp, không có VE lịch sử đủ dữ liệu. Không trộn hai bảng để tạo mẫu thực nghiệm tổng hợp lớn hơn. Đối chứng tài sản tổng hợp là cùng initial MANA, không phải nguồn quyền hỗn hợp lịch sử.

## Kiểm toán và giới hạn kỹ thuật

Đã chạy 287 bài, 52 mới và 235 cũ, gồm cả Chương 3. Hai lần tính đầy đủ ngoại tuyến, mười kết quả tái lập và 1.491 tệp cũ không đổi. Không sửa test cũ. Chi tiết ở TEST_RESULTS.md.

Một vấn đề cũ được phát hiện khi chạy chung bộ kiểm: root_display của QV dùng cache không phân biệt kiểu, có thể trả kết quả cho float bằng khóa Decimal đã có. Tệp QV được giữ nguyên theo phạm vi nhiệm vụ. Verifier tách tiến trình cho từng bộ và test mới xác nhận cửa commit công khai vẫn từ chối float khi cache đã nóng. Đây là giới hạn helper nội bộ chưa được sửa, cần giữ trong hồ sơ khi tích hợp API mới.

Các khoảng hữu tỷ/chứng nhận cũ quyết định QV, hữu tỷ chính xác quyết định Capping/VE. Điểm hiển thị có thể là thập phân gần đúng. Không dùng Gini/HHI hay tổng làm tròn để xác định outcome.

## Những điều chưa được chứng minh

| Vấn đề | Trạng thái |
| --- | --- |
| Decentraland từng triển khai VE/Capping | Không khẳng định |
| Khóa tài sản lịch sử phù hợp | Chưa có bằng chứng trong hồ sơ cung cấp |
| Quyền production/scoring/deployment | Chưa chứng nhận |
| Danh tính và cùng chủ thật | Chưa xác minh, không suy từ địa chỉ |
| Chống chia ví theo cap | Không; có phản ví dụ nguồn VP cố định |
| VE tuyến tính chống phối hợp | Không suy ra từ tính bất biến khi chia cùng thời hạn |
| Delegation VE | Tắt rõ ràng, không mô phỏng được mạng quyền khóa thực |
| Capping sau delegation | Dùng Total VP đã đối soát; không tái dựng độc lập toàn mạng production |
| Chủ thể tự chọn khóa/tái phân bổ | Chưa có; chỉ scripted actions khả thi |
| Chi phí cơ hội, phí, lãi và thu hồi | Chưa hiệu chỉnh; không báo USD |
| Hiệu năng phòng thủ/xác suất tấn công | Chưa đánh giá |

## Có thể đưa vào mô phỏng tấn công tiếp theo chưa?

Mã có thể được dùng như các mô-đun cơ chế trong kịch bản giả định được đặc tả tiếp. Chưa đủ căn cứ chạy mô phỏng tấn công đã hiệu chỉnh hoặc tuyên bố đại diện Decentraland. Chỉ kiểm kỹ thuật cơ chế không thay thế việc xác định tác tử tấn công, mục tiêu, ngân sách và điều kiện thành công.

Trước Monte Carlo cần chốt: nguồn VP có thể huy động hợp lệ; principal dùng chung nhiều ví; eligible nonvoters; menu mua/thuê/hối lộ được cho phép; giá và độ sâu thanh khoản theo thời điểm; phí, chi phí cơ hội, hạn mức vay và thu hồi; giá trị outcome theo tác tử; epsilon/risk; niềm tin và thông tin phụ thuộc cơ chế; hành động chọn lượng/thời hạn khóa; delegation/identity policy; quan hệ kết quả với thực thi; phân phối tham số và cách hiệu chỉnh/tách mẫu. Các đại lượng thiếu phải là giả định có nhãn, không là quan sát.

RQ2 nhận giao diện chi phí và quyền để nghiên cứu động cơ về sau. RQ3 nhận trạng thái thời gian đã kiểm, chưa có động lực tấn công quy mô lớn. RQ4 nhận đối chứng cơ học chung, chưa có thước đo rủi ro thao túng hoặc xếp hạng phòng thủ.

Không triển khai chiến lược tấn công, flash loan, Monte Carlo, độ nhạy hoặc DAO Risk Simulator trong 4.2.3.
