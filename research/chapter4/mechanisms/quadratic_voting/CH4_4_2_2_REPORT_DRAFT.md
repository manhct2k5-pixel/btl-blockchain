# 4.2.2. Quadratic Voting

Quadratic Voting liên hệ cường độ biểu quyết với chi phí tín dụng tăng theo bình phương. Tuy nhiên, việc lấy căn bậc hai của trọng số ví chỉ là một trường hợp giới hạn, chưa bao gồm quyết định phân bổ tín dụng hoặc ngân sách chung qua nhiều vấn đề. Mục này lựa chọn biến thể căn VP theo ví và một phương án duy nhất, ký hiệu WALLET_SQRT_SINGLE_CHOICE_V1. Lựa chọn này phù hợp với dữ liệu phiếu hiện có và cho phép kiểm chứng cơ học mà không tự suy diễn mức phân bổ chưa quan sát. Cơ sở nguồn và đối chiếu với QV cổ điển, nghiên cứu blockchain và mã Snapshot được trình bày trong [tài liệu lựa chọn](QV_THEORY_AND_SELECTION.md).

Với đề xuất j, gọi w_ij là VP cuối đã đối soát của ví i và c_ij là lựa chọn quan sát. Đặt mốc u=1 VP. Ngân sách tín dụng giả định B_ij=w_ij/u độc lập theo từng ví và đề xuất. Khi một phiếu được ghi nhận, toàn bộ tín dụng đó được quy thành cường độ cho một lựa chọn:

$$
v_{ij}=\sqrt{w_{ij}/u},\qquad
S_{jk}=\sum_i v_{ij}\mathbf{1}\{c_{ij}=k\}.
$$

VP bằng 0 tạo 0 điểm. Tổng VP nguồn vẫn được lưu riêng; điểm không phải USD và không làm giảm số dư tiền hay tự tạo quyền tại snapshot. Thành phần strategy và delegation không được cộng lần nữa vào Total VP. Giả định dùng hết tín dụng cho một lựa chọn cho phép giữ hành động cũ trong phép đối chứng nhưng không chứng minh tác tử đã tối ưu cường độ. Cơ chế này cũng không tái tạo đầy đủ Snapshot QV, vốn có bước bình phương tổng đóng góp theo lựa chọn và chuẩn hóa.

Do điểm đã thay đổi ý nghĩa, ngưỡng thắng VP lịch sử không được dùng lại. Nghiên cứu xây chính sách thử nghiệm riêng cho đề xuất Yes/No đủ điều kiện: chấp nhận khi S_Yes>S_No, từ chối khi hòa, không phiếu hoặc tổng điểm bằng 0. Chính sách không có quorum tuyệt đối; đây là giả định nghiên cứu, không phải quy tắc quản trị Decentraland đã được xác minh. Các họ quy tắc lịch sử đặc biệt hoặc có lựa chọn Abstain được giữ trạng thái chưa đánh giá. Tiêu chí áp dụng chỉ đọc metadata và họ quy tắc, được chốt trước khi xem kết quả. [Đặc tả cơ chế](QV_MECHANISM_DESIGN.md) nêu các kiểm thời gian, quyền, thay phiếu và đơn vị.

Để kiểm chứng, nghiên cứu giữ nguyên 1.023 đề xuất B binding, 63.662 phiếu cuối và 6.004 địa chỉ từng tham gia. Không dùng tập C đã được chọn theo kết quả làm mẫu đại diện độc lập. Tất cả đề xuất đều có dòng trong bảng đầu ra. Có 943 đề xuất đủ điều kiện; 80 đề xuất còn lại gồm 46 trường hợp Yes/No thuộc họ quy tắc đặc biệt và 34 trường hợp có thêm Abstain. Không có đề xuất lịch sử nào bị bỏ vì sai số số học hoặc kết quả không thuận lợi.

| Outcome ứng viên lịch sử | Outcome giả định căn VP | Số đề xuất |
| --- | --- | ---: |
| ACCEPTED | ACCEPTED | 372 |
| ACCEPTED | REJECTED | 6 |
| REJECTED | ACCEPTED | 163 |
| REJECTED | REJECTED | 402 |

Trong 943 đề xuất đánh giá được, 169 đề xuất đổi kết quả so với chính sách ứng viên lịch sử. Tuy nhiên, phép so sánh này thay cả trọng số và điều kiện thông qua. Vì vậy, nghiên cứu bổ sung đối chứng dùng VP tuyến tính theo cùng chính sách đa số mới. Khi chỉ đổi từ VP tuyến tính sang căn VP dưới chính sách chung, có 37 đề xuất đổi kết quả. Nếu chỉ đổi chính sách lịch sử sang đa số mới và giữ VP tuyến tính, có 142 đề xuất đổi kết quả. Những số đếm này có giao nhau, không cộng lại để phân rã 169. Chúng cũng không đo tỷ lệ ngăn chặn tấn công. [Bảng kết quả và phương pháp](QV_HISTORICAL_COUNTERFACTUAL.md) giữ riêng ba phép so sánh.

Phép căn làm giảm mức chênh lệch trọng số giữa các địa chỉ cố định. Trong 943 đề xuất đánh giá được, có 942 đề xuất có chỉ số tập trung xác định; Gini điểm căn thấp hơn ở 941 trường hợp và bằng nhau ở một trường hợp. Đề xuất có tổng VP bằng 0 để trống chỉ số. Gini và HHI được tính trên cùng tập ví có phiếu cuối, bao gồm VP 0, không phải toàn bộ người có quyền biểu quyết. Kết quả mô tả này chưa chứng minh công bằng hoặc an toàn. Nếu cùng chủ thể có thể chia W VP qua n ví bằng nhau trước snapshot, tổng điểm giả định tăng từ sqrt(W/u) lên sqrt(nW/u). Trong fixture, 100 VP tại một ví tạo 10 điểm và thua phía có 144 VP với 12 điểm; chia cùng 100 VP thành bốn ví, mỗi ví 25 VP, tạo 20 điểm và đổi kết quả. Đây là kiểm toán học với nguồn VP bảo toàn, không phải bằng chứng tấn công đã xảy ra.

Tích hợp hành vi chỉ được thực hiện ở mức bộ tính điểm phụ trên phiếu đã cam kết. Fixture giữ nguyên sở thích, ngân sách, quyền giả định, thông tin, lịch quyết định và seed của 4.1.2. Chín quyết định cùng một lần thay phiếu và mọi thông tin cấp cho tác tử khớp bản đối chứng. Cùng niềm tin cố định chưa tái hiện phản ứng chiến lược trước cơ chế mới. Phần này cung cấp giao diện phục vụ phân tích động cơ của RQ2 và chuẩn bị mô phỏng động lực của RQ3; chưa trả lời RQ4 bằng hiệu quả phòng thủ hoặc tỷ lệ giảm thao túng.

Đã thực hiện 190 bài kiểm thử, gồm 32 bài QV mới và 158 bài hồi quy. Các trường hợp căn, hòa và sát biên được kiểm bằng đáp số tay hoặc khoảng hữu tỷ chính xác. Điểm thập phân hiển thị không quyết định thắng thua; nếu chứng nhận số học chưa đủ, mô-đun trả trạng thái chưa đánh giá. Hai lần tính đầy đủ khi chặn mạng cho kết quả tái lập và toàn bộ 1.442 tệp cũ giữ nguyên checksum. Các kết quả này xác nhận triển khai đúng biến thể giới hạn trên nguồn đã chốt; chưa xác minh danh tính chủ ví, quyền production, thực thi quản trị hoặc hiệu quả chống thao túng.
