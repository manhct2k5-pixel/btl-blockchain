# 3.3.1. Tính toán chi phí cận biên để lật ngược kết quả biểu quyết thực tế

Trong mục này, chi phí cận biên trước hết được đo bằng lượng quyền biểu quyết cần thay đổi, ký hiệu VP. Đại lượng này mô tả độ nhạy của kết quả kiểm phiếu trước một thay đổi giả định. Việc chuyển sang chi phí tiền tệ cần thêm bằng chứng về phương thức huy động quyền biểu quyết. Vì vậy, nghiên cứu tiến hành tính ngưỡng VP trước, sau đó đánh giá riêng khả năng định giá kinh tế.

Đọc lại 2,852 đề xuất và 177,729 phiếu; tái dựng mức B gồm 1,667 đề xuất. Mẫu chính có 1,023 đề xuất binding, 1,016 khớp và 7 không khớp trạng thái chính thức. Giữ cả bảy sai khác. Mức C có 1,006 trường hợp trong mẫu này và không được dùng để chọn mẫu chính. Có 1,018 đề xuất có giá trị VP hữu hạn ở ít nhất một kịch bản; năm đề xuất không có phương án đạt mục tiêu trong cả ba miền đã định nghĩa.

Đối với mỗi đề xuất, nghiên cứu giữ nguyên lựa chọn gốc, ngưỡng và phiên bản Governance ứng viên. Mục tiêu là chuyển ACCEPTED thành REJECTED hoặc ngược lại. Với năm trường hợp FINISHED, mục tiêu được quy định riêng là REJECTED. Trạng thái chính thức được giữ để đối chiếu, không dùng để điều chỉnh lượng VP tìm được. Sự thay đổi lựa chọn dẫn đầu, outcome tính từ phiếu và quyết định quản trị cuối cùng là ba kết quả khác nhau.

Ba kịch bản được xét. Kịch bản thứ nhất chuyển một lượng VP có thể chia từ một lựa chọn sang một lựa chọn khác và giữ tổng VP. Kịch bản thứ hai đưa thêm VP đã đủ điều kiện tại snapshot nhưng chưa bỏ phiếu vào một lựa chọn. Kịch bản thứ ba chuyển toàn bộ VP của từng ví đã tham gia, với các ví được chọn cùng xuất phát từ một lựa chọn và chuyển đến một đích. Nghiên cứu chưa tối ưu các dòng chuyển phối hợp từ nhiều lựa chọn.

Với tập phương án F đạt outcome mục tiêu, ngưỡng được định nghĩa là m=inf{x:x∈F}. Nếu m thuộc F, đó là lượng nhỏ nhất đạt được. Nếu m không thuộc F, nghiên cứu chỉ báo cận dưới và ghi riêng một phương án đạt mục tiêu. Cách phân biệt này cần thiết khi quy tắc yêu cầu bất đẳng thức nghiêm ngặt; cộng một VP hoặc một số rất nhỏ tùy ý sẽ tạo độ chính xác giả.

| Kịch bản | Tối thiểu đạt được, đã chứng minh | Infimum không đạt | Cận trên khả thi | Không khả thi trong mô hình |
| --- | --- | --- | --- | --- |
| S1: chuyển VP liên tục | 307 | 301 | 0 | 415 |
| S2: thêm VP đủ điều kiện | 850 | 167 | 0 | 6 |
| S3: chuyển ví nguyên vẹn | 335 | 0 | 273 | 415 |

Kịch bản chuyển VP liên tục cho phép xác định đầy đủ miền nghiệm trong phạm vi giả định, với 307 mức tối thiểu đạt được và 301 cận dưới không đạt. Có 415 đề xuất không thể đạt mục tiêu bằng một lần chuyển giữa một cặp lựa chọn trong miền này. Kết quả không xác nhận người sở hữu sẵn sàng chuyển phiếu.

Kịch bản bổ sung VP cho 850 mức tối thiểu và 167 cận dưới không đạt; sáu trường hợp không có nghiệm. Các mức này là nhu cầu VP toán học. Do chưa quan sát đầy đủ những người đủ điều kiện nhưng chưa tham gia, nghiên cứu chưa xác nhận nguồn cung có thể đáp ứng. Đây cũng không phải VP mới sinh ra từ việc mua hoặc vay tài sản sau snapshot.

Trên 607 đề xuất có ngưỡng hữu hạn ở cả S1 và S2, trung vị tỷ số ngưỡng S2/S1 là 2.000000; 189 trường hợp lớn hơn 2. Đây là tỷ số các tối thiểu hoặc infimum, không phải tỷ số chi phí tiền tệ.

Chuyển theo ví nguyên vẹn cho 335 nghiệm tối ưu đã chứng minh và 273 phương án đạt mục tiêu nhưng mới xác định được cận trên. Có 415 trường hợp không khả thi trong miền này. Tính không chia được làm kết quả khác phép chuyển VP liên tục. Trung vị của nhóm nghiệm ví đã chứng minh là 860731.8018731931 VP; trung vị của nhóm chỉ có cận trên không được dùng như trung vị chi phí tối ưu. Các bảng theo loại và thời kỳ được trình bày trong tài liệu tổng hợp, với phân vị tách riêng theo trạng thái nghiệm.

Ngưỡng thông qua và cách xử lý hòa là thành phần thiết yếu của kết quả. Chuyển phiếu không tăng tổng VP trong khi bổ sung phiếu có thể tăng lượng VP đáp ứng điều kiện. Vì thế, một công thức chỉ dựa trên chênh lệch giữa hai lựa chọn không mô tả đầy đủ các phiên bản Governance. Phân tích giữa loại đề xuất và thời kỳ là mô tả, chưa chứng minh tác động nhân quả của ngưỡng hoặc loại đề xuất.

Không có đề xuất nào đủ căn cứ quy đổi thành chi phí USD. Tổng VP không ánh xạ thống nhất sang một tài sản có thể mua, còn dữ liệu về kênh huy động, thanh khoản lịch sử, chi phí vốn và giá trị thu hồi chưa đầy đủ. Theo mô hình chi phí đã xây dựng, cần tối ưu chi phí của phương thức huy động cụ thể dưới ràng buộc snapshot và ngân sách. Nghiên cứu giữ biểu thức chi phí ký hiệu, không nhân VP với giá MANA hoặc dùng thanh khoản năm 2026 để định giá giao dịch lịch sử.

Mọi kết quả phụ thuộc phiên bản Governance ứng viên. Deployment production chưa được xác minh cho toàn bộ mẫu; 49 đề xuất có khoảng trống chứng cứ DEFAULT và 10 có cờ lớp ngân sách chưa xác minh. DEFAULT được giữ như giả định ứng viên có gắn cờ, không được nâng thành sự thật triển khai. Không áp dụng các quy tắc này cho 1.011 đề xuất gần đây chưa có phiên bản lịch sử phù hợp. Không suy ra khả năng thay đổi quyết định quản trị thủ công hoặc thực thi từ tally phản thực tế.

Các phép tính kiểm tra độ nhạy của outcome trong dữ liệu lịch sử. Ngưỡng VP thấp không phải bằng chứng thao túng đã xảy ra, và phương án đảo tally không chứng minh có thể đảo quyết định thực thi. Những giới hạn này xác định phạm vi sử dụng của kết quả khi nghiên cứu cơ chế phòng thủ ở các phần tiếp theo.
