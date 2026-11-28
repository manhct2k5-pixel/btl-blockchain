# Quy tắc quyết định

## Tập hành động và phương án cơ sở

Nếu chưa có phiếu, cơ sở là WAIT và lựa chọn thay thế là VOTE:k. Nếu đang chọn k0, cơ sở là KEEP:k0, các lựa chọn khác là REPLACE:k với k khác k0. Không thêm VOTE:k0 như một phiếu mới. Không có thao tác rút phiếu hoặc thao tác chiến lược chưa đặc tả.

WAIT khác choice Abstain. Mọi k phải thuộc danh sách gốc, có profile utility riêng theo vị trí và ngữ nghĩa khai báo. Quy tắc so sánh có thể dùng chung, nhưng giá trị và niềm tin không tự dùng chung cho mọi đề xuất.

## Khả thi

Một phiếu mới phải đúng cửa sổ proposal và valid_from/valid_until; có quyền kịch bản GRANTED được chính sách cho phép; VP dương theo chính sách đã chốt; đúng chain/block; và không vượt ngân sách đã biết của từng đồng nếu có tiền phải chi. Thay phiếu còn cần can_replace=true.

DENIED, không đủ tiền đã biết hoặc bị cấm thay là INVALID. Quyền/budget thiết yếu chưa biết là UNKNOWN, không phải 0 hay INVALID. Chuẩn bị kịch bản từ chối trường hợp UNKNOWN trước chạy. Hàm decide cũng không tự chọn cơ sở khi gặp đầu vào thiết yếu chưa giải quyết.

Giữ phiếu không là một lần bỏ mới và không trả lại phí cũ. Cửa sổ hiệu lực ở đây là quyền thực hiện hành động, không tự thu hồi VP của phiếu đã hợp lệ trong kịch bản.

## Utility và quy tắc chọn

Từ các tham số đã cung cấp, tính \(U_i(a)\), sau đó:

$$
\Delta U_i(a;a_0)=U_i(a)-U_i(a_0).
$$

Tác tử chọn một hành động có utility lớn nhất trong tập cân nhắc hợp lệ chỉ khi cải thiện tốt nhất lớn hơn epsilon_i. Nếu không vượt, giữ a0. Tại Delta U=epsilon_i vẫn giữ cơ sở. Nếu nhiều phương án cùng cao nhất vượt ngưỡng, chọn chỉ số metadata nhỏ nhất. Khi cơ sở hòa với mức tốt nhất, không đổi.

Các phép so sánh utility dùng Fraction chính xác, không epsilon số học. Epsilon_i của hành vi là tham số giả định khác với dung sai đối chiếu nguồn. Không trừ epsilon thêm vào C.

Đây là tối ưu trong tập cân nhắc và dưới niềm tin đã khai báo, không tự chứng minh Nash hoặc tính đúng của dự báo chủ quan. Với epsilon dương, tác tử có thể giữ hành động chưa tối ưu tuyệt đối theo chuẩn Nash chính xác.

## Thời điểm

decision_times là đầu vào công bố trước, không lấy timestamp phiếu thật để dự báo phiếu đó. Lịch ngoài cửa sổ hoặc trùng thời điểm của cùng context bị từ chối.

Nếu review_on_signal=true, nhận nhãn thông tin lúc r sẽ tạo lượt đánh giá ở r+1 giây nếu còn trong cửa sổ. Nếu đã có lượt đó thì chỉ quyết định một lần. Nếu không bật, chỉ đánh giá vào lịch đã khai báo. Không mặc định mọi tín hiệu đều thay lựa chọn.

## Cập nhật phiếu

VOTE thêm VP một lần và tăng số phiếu một. REPLACE trừ VP khỏi choice cũ, cộng cùng VP vào choice mới và giữ số phiếu. Components chỉ mô tả nguồn, không được cộng thêm. KEEP/WAIT không sửa tally.

Trọng số snapshot không tự thay khi nhận tín hiệu. Nếu lớp khởi tạo đã có VP khác cấu hình, từ chối thay vì sửa ngầm. Bộ này chưa mô hình hóa việc mua quyền, vay, thay scoring hoặc ủy quyền mới.

## Tài khoản và lô đồng thời

Từng quyết định dùng số dư trước lô. Nếu nhiều ví cùng principal đều chọn hành động cần tiền nhưng tổng vượt một đồng khả dụng, hủy toàn bộ hành động cần tiền của principal đó trong lô; các bên giữ cơ sở. Không dùng thứ tự CSV hoặc xếp hạng utility giữa người khác đơn vị để ưu tiên.

Đây là chính sách xử lý xung đột có công bố, không chứng minh tối ưu phân bổ ngân sách. Trường proposed_action khác committed_action được lưu rõ. Nếu đủ tiền, trừ chi phí đúng một lần; tiền đã chi không tự được tạo lại ở lượt sau.
