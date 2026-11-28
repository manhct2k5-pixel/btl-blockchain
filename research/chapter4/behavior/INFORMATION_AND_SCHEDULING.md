# Thông tin và lịch quyết định

## Giao diện kiểm soát

decide chỉ nhận một decision_view, không nhận world, raw metadata, archive hoặc retained votes. View lấy thông tin cơ bản từ agent_view của 4.1.1, rồi thêm quyền/VP, utility, epsilon, tiền và chính sách đã khai báo trong lớp kịch bản.

View gồm lựa chọn của proposal, cửa sổ, thời gian hiện tại, choice riêng hiện hành, số dư chung trước lô, tham số cá nhân và belief profile đang nhận biết. Không có danh sách người sẽ tham gia, scores cuối, official outcome, kết quả thực thi, Gini/HHI hoặc lịch phiếu thật. Chỉ profile hiện hành được cung cấp, không phải các profile tín hiệu tương lai.

VP và quyền kịch bản chỉ dùng trong scope thời gian đã kiểm. Dữ liệu retained trong A không được dùng làm đầu vào hành vi B. 6.004 địa chỉ hồi cứu chưa là quần thể dự báo; kịch bản phải liệt kê context và giai đoạn riêng.

## Tín hiệu chung tối thiểu

Signal có signal_id, snapshot_id, published_at, received_at, priority, tag, source_id và basis=SCENARIO_ASSUMPTION. Tag không chứa một bảng điểm hay outcome đã biết. Mỗi context trong scope phải có profile phản ứng cho tag đó.

Để dùng ở giây t phải có published_at<=received_at<t. Nhận đúng giây quyết định chưa đủ; tác tử nhìn trạng thái trước lô. Nhận mới có thể tạo lượt review ở giây kế tiếp nếu bật chính sách.

Signal là giả định ngoại sinh, không tuyên bố lịch công khai lịch sử đã xác minh. Nếu cần phản ứng với tally tương lai, phải bổ sung cơ chế phát/nhận có độ trễ đúng, không đọc trực tiếp world.totals hoặc dùng final labels.

## Nhiều tín hiệu

Profile hiện hành theo tín hiệu đã nhận mới nhất, rồi priority khai báo. Hai tag xung đột cùng thời điểm và cùng priority bị từ chối, không để thứ tự CSV chọn ngầm. Tín hiệu cùng tag không tạo hai lần chi phí ở cùng giây.

Không có học tham số tự động. Thông tin mới chỉ chọn một belief profile được khai báo trước; không suy sở thích từ phiếu đã thấy và không điều chỉnh xác suất theo nhãn cuối.

## Lịch xử lý

1. Tạo hợp decision_times và các lượt review hợp lệ; loại trùng theo context–giây.
2. Đặt đồng hồ, kiểm môi trường đang mở trong scope.
3. Chụp view cho mọi context của giây đó, trước mọi cập nhật phiếu và tiền.
4. Gọi hàm quyết định thuần từ những view đã chụp.
5. Kiểm tổng chi theo principal và đồng tiền; xử lý xung đột bằng chính sách công bố.
6. Commit cả lô, lưu hành động đề nghị/thực hiện và nguyên nhân; kiểm bất biến.
7. Sau hạn đóng của tập scope, tính outcome bằng govern của Baseline; execution vẫn chưa biết.

Sắp mã ví để xuất trace ổn định không tạo ưu thế thông tin. Thay cấu trúc dòng context không đổi kết quả. Không có tác tử nhìn hành động của tác tử khác trong cùng giây. Khi hành động đã commit ở giây trước, actor có thể biết choice riêng và số dư tài khoản chung mới; không mặc định biết toàn bộ các phiếu khác.

## Mức bảo đảm

Đây là hợp đồng kiến trúc và kiểm thử, không phải sandbox bảo mật chống người viết Python truy cập thuộc tính nội bộ. API khởi tạo không đổi; adapter quản lý đồng hồ của mode B và chỉ cập nhật phiếu giả định trong scope. advance_before của mode A vẫn giữ nguyên ngữ nghĩa replay.
