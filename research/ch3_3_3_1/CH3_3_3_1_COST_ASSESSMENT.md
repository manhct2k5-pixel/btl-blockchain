# Đánh giá chi phí kinh tế

Không có trường hợp nào đủ chứng cứ để báo chi phí USD. Cột `money_cost_usd` để trống và cột trạng thái ghi `INSUFFICIENT_ECONOMIC_DATA`; giá trị thiếu không được thay bằng 0.

| Điều kiện bắt buộc | Kết luận trong hồ sơ |
| --- | --- |
| Đúng tài sản hoặc quyền tạo VP của từng đề xuất | Có tổng scoring từng phiếu, chưa có ánh xạ đầy đủ quyền có thể huy động sang VP phản thực tế |
| Kênh huy động khả thi đúng thời điểm | Chưa quan sát hợp đồng mua quyền, vay xuyên snapshot hoặc thỏa thuận chuyển phiếu đủ chứng cứ |
| Giá và đơn vị phù hợp | Giá MANA nếu có không đại diện giá một đơn vị VP hỗn hợp hoặc giá quyền biểu quyết |
| Thanh khoản | Thiếu độ sâu thị trường lịch sử cho từng tài sản và lượng cần huy động |
| Chi phí và giá trị thu hồi | Thiếu giá thoát vị thế, tổn thất, phí vay, thời hạn giữ, chi phí cơ hội và khoản hối lộ |
| Snapshot và scoring | Chỉ chuyển phiếu hợp lệ hoặc đưa VP đã có quyền tại snapshot vào mới phù hợp giả định; chưa đủ chứng cứ cho mọi kênh thực tế |

Với phương thức huy động k và cấu hình a, đặt V_jk(a) là VP hợp lệ có thể tạo ra tại đúng snapshot. Một bài toán chi phí có thể viết C*_jk=inf_a C_jk(a), với điều kiện phản thực tế đạt outcome mục tiêu và dòng tiền nằm trong ngân sách. Nếu tập phương án rỗng thì k không khả thi; nếu chưa biết tập phương án thì chi phí chưa xác định.

Kế thừa phân biệt ở 3.1.2, chi phí ròng có thể gồm khoản thanh toán tài sản, chuyển giao cho người bỏ phiếu, phí giao dịch, phí sử dụng vốn và chi phí cơ hội, trừ giá trị thu hồi phù hợp. Phải loại phần chồng lặp giữa các khoản. Vốn phải ứng trước là một ràng buộc dòng tiền riêng: tài sản có thể thu hồi sau này vẫn có thể đòi hỏi ngân sách ban đầu lớn. Không trừ thu hồi dự kiến khỏi yêu cầu tiền mặt tại mọi thời điểm.

Đối với chuyển ví, hàm tổng khoản chuyển giao phụ thuộc việc chấp nhận và cam kết của từng ví, chưa thể suy từ w_i. Đối với bổ sung phiếu, cần xác minh tập ví chưa tham gia và quyền VP tại snapshot trước khi định giá huy động. Đối với mua tài sản, phải xác minh thời điểm sở hữu tạo điểm, ảnh hưởng giá theo khối lượng và khả năng thu hồi.

Không nhân toàn bộ VP với giá MANA. Không dùng sổ lệnh năm 2026 để ước lượng thanh khoản năm 2021–2023. Theo giới hạn đã thiết lập ở 3.2.2, khoản vay chỉ tạo số dư tạm thời sau snapshot không tự làm tăng điểm tại snapshot cố định. Không coi flash loan là nguồn VP miễn phí; kênh vay xuyên snapshot nếu có cần chứng minh riêng.

Vì thiếu các đầu vào trên, nghiên cứu giữ hàm chi phí ký hiệu và kết quả VP. Không tạo giá tiền giả định, khoảng tiền thiếu căn cứ hoặc kết luận rằng ngưỡng VP nhỏ đồng nghĩa tấn công rẻ.
