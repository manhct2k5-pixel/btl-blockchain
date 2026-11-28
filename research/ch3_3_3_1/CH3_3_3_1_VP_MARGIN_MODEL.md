# Mô hình VP cận biên cho mục 3.3.1

## Đối tượng và đại lượng

Đơn vị nghiên cứu là đề xuất trong mức B thuộc sáu loại binding do Baseline định nghĩa. Tập này được chọn trước khi đối chiếu outcome. Hàm Governance ứng viên được chọn theo mốc thời gian của từng đề xuất và nguồn mã lịch sử. Mức C chỉ là cờ đối chiếu, không phải điều kiện chọn mẫu.

Với đề xuất j, ký hiệu c là toàn bộ nhãn lựa chọn gốc, S là vector VP, N là số phiếu hợp lệ, T là ngưỡng và r là phiên bản ứng viên. Đặt G_r(c,S,N,T) là outcome do `baseline/engine.py::govern` trả về. Không thay nhãn lựa chọn hoặc tự loại abstain và invalid. Tổng VP từng phiếu đã bao gồm thành phần được scoring ghi nhận; không cộng ủy quyền thêm lần nữa. Ví không đồng nghĩa với một cá nhân độc lập.

Ba biến được giữ riêng: tập chỉ số có tổng VP lớn nhất trong lựa chọn gốc, outcome tính bởi Governance và trạng thái quản trị chính thức. Đổi tập dẫn đầu không đủ để kết luận đổi outcome. Đổi outcome cũng không chứng minh thay đổi quyết định thủ công, phân bổ ngân sách hoặc thực thi.

Chính sách mục tiêu cố định là ACCEPTED sang REJECTED, REJECTED sang ACCEPTED và FINISHED sang REJECTED. Năm trường hợp FINISHED được giữ nguyên đầu vào, không đổi thành bài toán Yes/No. FINISHED sang ACCEPTED là một câu hỏi khác, chưa được tối ưu trong bộ kết quả này. Không định nghĩa mục tiêu chung cho poll không binding nên loại khỏi mẫu chính, có ghi lý do.

## S1: chuyển VP liên tục giữa một cặp lựa chọn

Với mỗi s khác d, xét S'(x)=S-x e_s+x e_d và 0≤x≤S_s. Giữ nguyên N và tổng VP. Đặt F_sd={x:G_r(c,S'(x),N,T)=y*}. Ngưỡng báo cáo là m= min_(s≠d) inf F_sd trên các tập không rỗng. Nếu có một hướng đạt đúng m thì báo tối thiểu đạt được; nếu mọi hướng tốt nhất đều mở tại m thì chỉ báo infimum. Chứng nhân x>m được lưu riêng, không gọi là lượng nhỏ nhất.

S1 cho phép chia tùy ý VP trong một lựa chọn và không giả định người sở hữu thực tế đồng ý chuyển phiếu. Phạm vi tối ưu là một nguồn và một đích. Không tối ưu các dòng chuyển phối hợp từ nhiều nguồn, hoặc chia sang nhiều đích. Vì vậy nhãn không khả thi chỉ có hiệu lực trong miền đã định nghĩa.

## S2: bổ sung VP đã đủ điều kiện tại snapshot

Với mỗi đích d, xét S'(x)=S+x e_d, x≥0. Tại x=0 giữ N; tại x>0 dùng N+1 làm đại diện một phiếu bổ sung. Không suy ra đây là số người chưa bỏ phiếu. Các quy tắc ứng viên trong phạm vi chỉ sử dụng số phiếu theo các nhánh đã kiểm thử. Tối ưu inf{x:G_r(c,S'(x),N+1,T)=y*} khi x>0, xét riêng điểm x=0.

Miền toán học không áp trần nguồn cung vì chưa quan sát đầy đủ VP hợp lệ chưa sử dụng. Điều này là phép nới lỏng. Nếu nguồn cung khả dụng U_d được xác minh thì cần giao miền khả thi với [0,U_d] và giải lại. Không dùng tài sản được mua hoặc vay sau snapshot để tự sinh thêm VP. Ngưỡng hữu hạn không xác nhận có đủ nguồn lực để huy động.

## S3: chuyển nguyên vẹn các ví từ một lựa chọn

Với mỗi cặp s,d, lấy các phiếu hợp lệ có lựa chọn gốc s, trọng số w_i≥0. Chọn z_i∈{0,1}, x=Σw_i z_i, tối thiểu hóa x với x∈F_sd. Giữ N, chuyển toàn bộ VP của từng phiếu được chọn. Tối ưu toàn cục là nhỏ nhất trên mọi cặp trong mô hình một nguồn, một đích. Không tối ưu số ví, không chứng minh có thể mua chuộc hoặc kiểm soát các ví.

Infimum liên tục là cận dưới cho nghiệm ví trong cùng miền. Các trọng số hữu tỷ tạo một lưới số học chính xác: lấy bội chung mẫu số rồi ước chung tử số. Việc dịch một bước lưới tại đầu mút mở được suy từ chính dữ liệu, không mặc định cộng 1 VP. Các ví VP bằng 0 không cải thiện mục tiêu và được bỏ khỏi tìm kiếm tập con, nhưng vẫn thuộc N gốc.

Với tối đa 28 trọng số dương trong một nguồn, chia đôi và liệt kê tập con chính xác. Nguồn lớn hơn dùng tìm kiếm nhánh có cận, tối đa 10.000 nút mỗi hướng; nghiệm tham lam chỉ tạo chứng nhân và cận trên. Chỉ công nhận tối ưu khi duyệt đủ, đạt cận dưới lưới hoặc mọi hướng chưa hoàn tất đều có cận dưới không nhỏ hơn chứng nhân tốt nhất. Hết ngân sách tìm kiếm không đồng nghĩa bất khả thi. Tệp chứng nhận lưu phương pháp, số nút, cận dưới và trạng thái chứng minh của từng hướng.

## Điểm biên, số học và chứng minh thuật toán

Giữ nguyên cách chuẩn hóa nhãn và lỗi chỉ số của từng phiên bản lịch sử. Với một hướng, tổng chiếu cho từng nhãn là hàm affine theo x. Chia miền tại mọi nghiệm của so sánh hai tổng, tổng bằng 0, tổng bằng T và các đầu mút miền. Trên mỗi khoảng mở, dấu của mọi so sánh liên quan cố định, nên outcome của hàm Governance cố định. Đánh giá riêng tất cả điểm biên và một đại diện mỗi khoảng mở để thu đúng hợp các khoảng đích. Chọn đầu mút nhỏ nhất trên mọi hướng cho infimum toàn miền đã định nghĩa.

Điểm biên được tính bằng Fraction; chuyển sang Decimal với độ chính xác mở rộng trước khi gọi lõi Governance không chỉnh sửa. Các đầu mút thực tế có biểu diễn thập phân hữu hạn. Mã từ chối biểu diễn thập phân vô hạn thay vì làm tròn ngầm. Không dùng epsilon hoặc cộng 1 VP để tạo nghiệm tối thiểu. Giá trị đại diện khoảng mở chỉ để kiểm tra outcome và tạo chứng nhân, không phải phép xấp xỉ tối ưu.

Tên gọi chi phí cận biên trong mục này chỉ lượng VP thay đổi ít nhất hoặc infimum. Nó không phải đạo hàm và không mang đơn vị USD. Kết quả là phản thực tế trên tally, không chứng minh từng xảy ra thao túng.
