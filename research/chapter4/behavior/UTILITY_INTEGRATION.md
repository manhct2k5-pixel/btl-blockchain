# Kết nối hàm lợi ích

Kế thừa công thức trạng thái của Chương 3. Phiên bản cơ sở sử dụng dạng:

$$
U_i(a)=\sum_z\mu_i(z\mid a,\mathcal I_i(t))v_i(z)
-C_i^{resource}(a)-D_i(a)-\sum_c\lambda_i^c f_i^c(a).
$$

Các profile cung cấp mu cho từng hành động, tổng chính xác bằng một. v có thể âm, mang đơn vị chi_i; resource_cost_utility và risk_loss_utility không âm, cùng đơn vị chi_i. Tiền f theo từng đồng c, lambda có đơn vị chi_i/đồng. Trong phiên bản này C và D là hằng theo trạng thái cho một hành động. Đây là trường hợp riêng của kỳ vọng tổng quát, không viết lại mô hình kinh tế.

resource_cost_utility không chứa lại khoản phí đã đưa vào cash_outflow. Tổng hai phần mới là chi phí nguồn lực của hành động theo quy ước Chương 3; không cộng cùng phí hai lần.

transfers_policy=NONE_BASELINE quy định T_in=T_out=0 do không có chuyển giao chiến lược trong tập hành động. Không nhận thêm khoản hối lộ hoặc trả thưởng vào cấu hình. Tiền ở cash_outflow là phí/chi tiêu nguồn lực không thu hồi ngay của hành động cơ sở, không phải T_out giữa các tác tử.

## Hai cách diễn giải

DECLARED_EXPRESSIVE_STATES_NO_EXECUTION_CLAIM định giá việc thể hiện lựa chọn hoặc tiếp tục chưa tham gia. Niềm tin có thể là một phân phối tập trung hoàn toàn vào trạng thái được khai báo. Nó không cần một xác suất thực thi proposal chưa được quan sát.

DECLARED_SUBJECTIVE_OUTCOME_BELIEFS cho phép đưa các trạng thái quản trị chủ quan vào v và mu. Nếu lợi ích chỉ có khi thực thi, trạng thái và phân phối phải diễn tả đúng sự kiện đó. Mô-đun không tự nhân độ khớp Baseline, không suy mu từ official outcome và không ước lượng xác suất tác động quyết định của VP.

## Thiếu khác 0

Mọi giá trị v, mu, C, D, epsilon và cash_outflow phải được khai báo. cash_outflow={} là tuyên bố cấu trúc không có khoản tiền mới, nên ngân sách có thể chưa biết mà hành động đó vẫn đánh giá được trong thế giới giả định. Thiếu trường không được hiểu là {} hay 0.

Nếu cần chi tiền, từng đồng phải có số dư đã khai báo và hệ số đổi utility dương. Không biết ngân sách khác với ngân sách bằng 0. Ngân sách đã biết nhưng thiếu làm hành động không khả thi; ngân sách chưa biết làm kịch bản chưa sẵn sàng.

Không nhận VP làm đơn vị tiền hoặc utility. Không cộng trực tiếp utility cá nhân để quyết định ưu tiên ngân sách. Bộ kiểm dùng số liệu tiền minh họa, không báo giá tấn công USD tại Decentraland.

## Chân trời và chi phí chìm

Utility so sánh tại cùng lượt, cùng trạng thái cơ sở và cùng thước đo. Phí đã trả ở lượt trước không bị trừ lại trong KEEP; cash_outflow của WAIT/KEEP buộc rỗng trong phạm vi này. resource_cost_utility nếu khai báo là chi phí đánh giá cho hành động hiện tại, không phải ghi lại toàn bộ chi phí quá khứ.

Chưa có vay, thu hồi tài sản, ký quỹ, thu nhập tương lai hoặc vốn đỉnh đa thời điểm. Giao diện tài khoản/chuyển đổi cho phép phát triển tiếp nhưng các quy tắc lịch tiền tổng quát vẫn phải tuân Chương 3 khi bổ sung. Không dùng kỳ vọng lợi ích để tự tài trợ một khoản chi hiện tại.

## Kiểm tra đại số

Ví dụ thuần kiểm thử: v(good)=8, v(bad)=−4; mu=(1/4,3/4); C=1, D=2; phí một đơn vị tiền và lambda=2. Utility bằng −6. Số này chỉ kiểm đơn vị và kỳ vọng, không mô tả ví thật. Các phép utility dùng hữu tỷ, các số dư dùng Decimal; kết quả làm tròn hiển thị không quyết định lựa chọn.
