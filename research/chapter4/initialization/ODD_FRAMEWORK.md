# 4.1. Đặc tả mô hình ABM theo ODD: phạm vi khởi tạo

Áp dụng cấu trúc ODD cập nhật của Grimm và cộng sự (2020), DOI [10.18564/jasss.4259](https://www.jasss.org/23/2/7.html). Bảy mục dưới đây tổ chức đặc tả; nội dung triển khai hiện chỉ thuộc 4.1.1. Đây chưa phải ODD hoàn chỉnh của một ABM có luật hành vi.

## 1. Purpose and patterns

Mục đích là tạo trạng thái ban đầu có nguồn và ngăn nhầm dữ liệu hồi cứu với thông tin tác tử. Các mẫu đối chiếu hiện gồm cỡ mẫu B binding, tính duy nhất ví–đề xuất, bảo toàn tổng VP và tái dựng outcome ứng viên như Baseline. Chưa có mẫu hành vi nổi sinh, xác suất thao túng hoặc hiệu năng phòng thủ được tạo.

Replay lưu 6.004 ví, 1.023 đề xuất và 63.662 phiếu. Kiểm cuối tái dựng cả 1.023 tally/outcome ứng viên. Chế độ hành vi dùng cùng danh sách địa chỉ như quần thể kịch bản cố định, không tuyên bố đây là eligible universe hoặc số người sẽ tham gia biết trước.

## 2. Entities, state variables, and scales

Thực thể gồm Agent theo mã ví chuẩn hóa, ResourceAccount theo chủ thể kịch bản, ProposalEnvironment theo Snapshot ID và AgentProposalState theo khóa ví–đề xuất. Trọng số luôn theo đề xuất, không là VP cố định toàn đời của ví.

Môi trường giữ choices, cửa sổ UTC, strategy, snapshot từng mạng, threshold, rule ứng viên và cờ chứng cứ. VP là quyền biểu quyết; ngân sách theo đồng; utility chưa có giá trị. Không có không gian địa lý hoặc khoảng cách xã hội. Thời gian phân giải giây, xử lý theo lô các sự kiện đồng thời.

Mỗi chế độ mặc định có 6.004 ví, 1.023 môi trường và 6.004 tài khoản chưa biết số dư. Ban đầu chưa có phiếu hay trạng thái cặp đã vật chất hóa; trạng thái mặc định một cặp là chưa vote, VP/quyền chưa biết. Cách tạo khi cần tránh dựng toàn bộ tích các cặp và tránh gán lịch tham gia tương lai cho chế độ B.

## 3. Process overview and scheduling

Trình tự: kiểm nguồn, chọn B binding, dựng registry/tài khoản, dựng môi trường, đặt đồng hồ ở start sớm nhất, tạo trạng thái rỗng và xuất cấu hình.

Chỉ A có hàng đợi phiếu còn lưu cho bộ kiểm. Trước giây t chỉ chứa sự kiện created<t. Phiếu cùng giây được kiểm toàn lô rồi cập nhật, không cho thứ tự CSV tạo thông tin. Kiểm cuối sau end lớn nhất một giây, gồm phiếu đúng end.

Chưa có lịch quyết định, chọn choice, huy động, hối lộ hoặc phòng thủ. Các tiến trình đó thuộc 4.1.2/phần sau.

## 4. Design concepts

| Khái niệm | Áp dụng tại 4.1.1 |
| --- | --- |
| Basic principles | Kế thừa ví khác người, thông tin theo thời gian, khả thi ba trạng thái và VP khác tiền |
| Emergence | Chưa có kết quả nổi sinh; tally replay xác định từ đầu vào |
| Adaptation | Chưa triển khai, dự kiến 4.1.2 |
| Objectives | Giữ giao diện utility, chưa gán sở thích hoặc động cơ |
| Learning | Chưa triển khai |
| Prediction | Không dùng registry hồi cứu để dự báo tham gia |
| Sensing | agent_view không cung cấp archive, final outcome, future participants hoặc thống kê sau đóng |
| Interaction | Qua môi trường chung; không suy mạng xã hội hoặc phối hợp |
| Stochasticity | Không dùng RNG; lưu seed nhưng không lấy mẫu |
| Collectives | Không tự tạo liên minh; owner_map nếu khai báo là giả định |
| Observation | Bộ kiểm có archive riêng, không đồng nhất với thông tin tác tử |

## 5. Initialization

Đã triển khai trong model.py và initialize.py. A là registry hồi cứu và các sự kiện giữ lại. B là quần thể cố định giả định từ địa chỉ archive, không nhập mạng tham gia hoặc hàng đợi phiếu. vp_assignments có thể tạo trạng thái VP riêng nhưng luôn có nhãn giả định và chưa xác nhận quyền thực.

Ngân sách thiếu là null. Các Agent cùng principal_id dùng chung ResourceAccount để tránh nhân tiền theo ví. Không gán ví VP lớn làm bên tấn công. Cạnh delegation lịch sử và ảnh hưởng giữ rỗng, chưa xác minh.

## 6. Input data

Dữ liệu chính: metadata/votes_recovered, archive Governance, catalog và Baseline validation. Kết quả 3.3 đối chiếu khóa/phạm vi, không dùng outcome để chọn lại tập. Các bảng C chỉ kiểm phạm vi lịch sử, không cung cấp quần thể B.

Đầu vào B có owner_map, ngân sách theo principal và tùy chọn VP theo snapshot. Chưa ước lượng tham số hành vi, không dùng phân vị toàn mẫu để fit. Xem INPUT_DATA_CONTRACT và STATE_VARIABLES.

## 7. Submodels

| Mô-đun | Tình trạng |
| --- | --- |
| Mã ví, khóa, provenance và nguồn | Đã triển khai |
| Môi trường và snapshot references | Đã triển khai; block mạng phụ chưa biết vẫn null |
| Tài khoản và trạng thái mặc định | Đã triển khai |
| Replay phiếu giữ lại, kiểm Baseline | Đã triển khai để kiểm, không sinh quyết định |
| Kênh agent_view | Đã triển khai ở mức hợp đồng giao diện |
| Utility, Delta U, chọn hành động, học | Chưa triển khai, thuộc 4.1.2 |
| Mua/vay/hối lộ, phản ứng, phòng thủ | Chưa triển khai |

ODD cần cập nhật khi luật hành vi được xây dựng. Có đủ bảy mục tài liệu không có nghĩa toàn mô hình đã hoàn thành hoặc kiểm định.
