# 4.1.2. Luật hành vi của các tác tử

Mục này nối bộ khởi tạo với quy tắc ra quyết định biểu quyết cơ sở. Bốn nội dung được đặc tả là tham gia hay chờ, lựa chọn phương án, thời điểm quyết định và đánh giá lại khi nhận thông tin. Các quy tắc có thể thực thi và được kiểm trên dữ liệu tổng hợp nhỏ; kết quả chưa xác nhận động cơ của ví thật tại Decentraland.

### Lớp bằng chứng và lớp kịch bản

Khung khởi tạo có 6.004 ví từng xuất hiện nhưng chưa xác định toàn bộ quyền và sở thích trước từng cuộc bỏ phiếu. Vì vậy mô hình giữ nguyên lớp bằng chứng, đồng thời bổ sung lớp kịch bản khai báo theo ví, proposal và khoảng thời gian. Quyền được cho phép trong kịch bản không tự trở thành quyền thực tế đã xác minh. Thiếu VP, utility hoặc quyền thiết yếu làm kịch bản chưa sẵn sàng, không được tự thay bằng 0.

Mỗi kịch bản phải công bố quần thể và lịch đánh giá riêng. Bộ luật không tự dùng danh sách người từng tham gia làm quần thể eligible biết trước. Cũng không suy vai trò tấn công hoặc sở thích từ lượng VP và choice quan sát.

### Hành động và lợi ích tăng thêm

Tác tử chưa có phiếu so sánh chờ với việc bỏ phiếu cho một lựa chọn hợp lệ. Tác tử đã có phiếu so giữ hiện trạng với thay sang lựa chọn khác nếu được phép. Không tham gia khác chọn Abstain; không mặc định mọi proposal chỉ có Yes và No.

Kế thừa Chương 3, tác tử đánh giá:

$$
\Delta U_i(a;a_0)=U_i(a)-U_i(a_0).
$$

Trong đó a0 là chờ hoặc giữ phiếu hiện hành tại cùng thời điểm. Utility được tính từ giá trị trạng thái và niềm tin chủ quan đã khai báo, trừ chi phí và tổn thất theo đúng đơn vị. Bản cơ sở không có chuyển giao chiến lược; chi phí tiền nếu có được đổi sang đơn vị lợi ích riêng bằng hệ số công bố, không dùng VP như tiền.

Tác tử chỉ chọn một hành động tốt nhất trong tập khả thi nếu cải thiện vượt epsilon_i. Tại bằng ngưỡng, giữ cơ sở. Nếu nhiều lựa chọn cùng tốt nhất và đều vượt ngưỡng, dùng thứ tự choices trong metadata. Epsilon_i là ngưỡng cảm nhận, không bị trừ thêm như một khoản chi. Các giá trị bằng 0 trong fixture được khai báo là giả định kiểm thử, không được gọi là ước lượng thực nghiệm.

Một mô hình cơ sở có thể định giá giá trị biểu đạt của lựa chọn, nhờ đó không cần tự gán xác suất thực thi khi dữ liệu chưa đủ. Nếu dùng niềm tin về outcome hoặc thực thi, cấu hình phải định nghĩa trạng thái và phân phối tương ứng. Chương trình không lấy kết quả đã biết để tạo xác suất hay xác nhận chính lựa chọn đó.

### Khả thi và nguồn lực

Hành động phải đúng cửa sổ, choices, snapshot và quyền kịch bản; thay phiếu còn cần cho phép riêng. Bộ cơ sở yêu cầu VP dương cho hành động bỏ phiếu mới theo chính sách đã khai báo, không khẳng định đây là quy tắc cấm phiếu 0 VP của hệ thống thật. Khi quyền hoặc tiền còn thiếu, kịch bản phải giải quyết trước chạy.

Ngân sách được quản lý chung theo principal, không cấp lại theo ví hoặc proposal. Chi phí tiền được kiểm từng đồng. Nếu một hành động không có dòng tiền mới, cấu hình phải nói rõ; ngân sách chưa biết vẫn giữ trống. Khi nhiều ví cùng dùng một tài khoản và tổng chi đồng thời vượt tiền, toàn bộ hành động cần tiền của chủ thể đó trong lô được hủy theo chính sách công bố. Việc này tránh dùng thứ tự xử lý để tạo ưu tiên ngầm và không phải một nghiệm tối ưu phân bổ vốn.

### Thời gian và phản ứng thông tin

Tác tử quyết định ở các thời điểm đã khai báo, không sớm hơn start hoặc muộn hơn end. Tín hiệu chỉ được dùng sau thời điểm nhận. Các quyết định cùng giây cùng dựa trạng thái trước lô; sau khi tất cả chọn mới cập nhật phiếu và tiền.

Phản ứng tối thiểu là chuyển sang một belief profile đã khai báo khi nhận tín hiệu chung giả định. Nếu bật đánh giá lại, một lượt được tạo ở giây kế tiếp khi còn trong cửa sổ. Đây chưa là mô hình học hoặc mạng ảnh hưởng thực. Chưa có phản ứng nội sinh với tally công khai, nên không cho luật đọc toàn bộ bảng điểm trong môi trường.

Hàm quyết định chỉ nhận giao diện thông tin được kiểm soát. Không có lịch phiếu tương lai, danh sách người sẽ tham gia, nhãn Governance cuối hoặc kết quả thực thi trong giao diện đó. Lựa chọn đã quan sát không được dùng để suy sở thích rồi đánh giá dự báo trên cùng lựa chọn.

### Cập nhật và kiểm chứng

Một phiếu mới thêm Total VP đúng một lần. Khi thay phiếu, đóng góp cũ bị trừ trước khi thêm đóng góp mới; số phiếu không tăng và component delegation không cộng thêm. Outcome cuối được tính bằng lõi Governance ứng viên của Baseline, còn thực thi giữ trạng thái chưa biết.

Trên fixture bốn tác tử và hai proposal, hệ thống ghi 9 lượt quyết định, gồm ba bỏ phiếu lần đầu, một thay phiếu, hai giữ và ba chờ. Đây chỉ là kiểm phần mềm tổng hợp, không là dữ liệu hành vi thực hoặc kết quả so sánh ở 4.2. Có 49 kiểm thử hành vi và 33 kiểm thử hồi quy khởi tạo đạt. Chạy lại có cùng cấu hình và seed cho 8 tệp giống byte, không sử dụng Monte Carlo.

Khung hiện cho phép tác tử tự chọn và cập nhật phiếu trong thế giới giả định đã khai báo. Có thể tiếp tục thiết kế baseline ở 4.2.1, nhưng trước khi chạy cần chốt quần thể, quyền VP, utility, ngân sách, tín hiệu, lịch và quy tắc cơ chế phù hợp. Các giao diện hành vi chiến lược còn để trống; chưa mô phỏng tấn công, hối lộ, vay chớp nhoáng hoặc phòng thủ. Kiểm thử thành công chưa đủ để gọi mô hình hành vi được kiểm chứng thực nghiệm.
