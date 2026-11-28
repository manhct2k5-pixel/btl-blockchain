# 3.3.2. Điểm tới hạn của hệ thống Decentraland hiện tại

Phạm vi bằng chứng của mục này là phân tích các điều kiện tới hạn trên mẫu lịch sử 2021–2023 và đánh giá khả năng suy rộng tới hệ thống hiện tại. Điểm tới hạn được hiểu là biên mà tại đó thay đổi quyền biểu quyết trong một kịch bản xác định làm outcome chuyển trạng thái. Mỗi đề xuất có quy tắc, ngưỡng và phân bổ phiếu khác nhau nên nghiên cứu không đặt một ngưỡng cố định cho toàn Decentraland.

Tập chính gồm 1,023 đề xuất B binding lịch sử, với 63,662 phiếu và 6,004 ví phân biệt xuất hiện trong mẫu. Mỗi chỉ tiêu tập trung được tính lại theo từng đề xuất từ đúng phiếu của B; không lấy đặc trưng mẫu C. Có một đề xuất tổng VP bằng 0 nên Gini, HHI, tỷ trọng và m/V không xác định. Bảy sai khác với trạng thái chính thức và 49 trường hợp thiếu chứng cứ DEFAULT được giữ nguyên.

Để so sánh giữa đề xuất, nghiên cứu dùng tỷ số giữa ngưỡng VP và tổng VP đã tham gia, ký hiệu m/V. Chỉ tiêu phản ánh quy mô thay đổi so với số quyền đã được sử dụng. Nó không phải tỷ lệ tham gia của toàn bộ người đủ điều kiện và không phải xác suất tấn công thành công. Khoảng cách giữa VP của winner và ngưỡng thông qua được giữ có dấu; Gini, HHI và tỷ trọng các ví lớn mô tả tập trung trong người đã bỏ phiếu. Trường hợp tổng VP bằng 0 được để không xác định.

Điều kiện tới hạn thứ nhất là khả năng thay đổi phân bổ phiếu đang có. Có 608 đề xuất có ngưỡng S1 hữu hạn, trong đó 307 đạt được lượng nhỏ nhất và 301 chỉ có cận dưới không đạt. Trung vị m/V của hai nhóm lần lượt khoảng 0,4999 và 0,3028. Hai nhóm được giữ riêng vì quy tắc hòa hoặc bất đẳng thức nghiêm ngặt có thể khiến đúng điểm biên chưa đủ đổi outcome.

Điều kiện thứ hai là ràng buộc của tổng VP với ngưỡng. Trong 415 đề xuất không khả thi dưới S1, có 410 trường hợp tổng VP nhỏ hơn ngưỡng thông qua. Với tổng không đổi, chuyển lựa chọn không thể tạo đủ VP đạt ngưỡng. Cả 410 trường hợp đều có ngưỡng S2 hữu hạn, cho thấy giới hạn của phân bổ lại không phải bất khả xâm phạm trước miền hành động khác. Tuy vậy, nguồn cung VP hợp lệ chưa sử dụng vẫn chưa được xác minh. Năm trường hợp còn lại phụ thuộc nhánh lựa chọn yes/no của quy tắc DEFAULT ứng viên; do thiếu chứng cứ triển khai, kết luận cho nhóm này cần được giữ có điều kiện.

Điều kiện thứ ba liên quan tới việc đưa thêm quyền biểu quyết hợp lệ vào cuộc bỏ phiếu. Có 1.017 đề xuất có ngưỡng S2 hữu hạn. Tuy nhiên, dữ liệu chưa có đầy đủ những ví đủ điều kiện nhưng chưa tham gia. Các ngưỡng này xác định nhu cầu toán học, chưa xác nhận có đủ nguồn cung có thể huy động. Quyền có sau snapshot không tự trở thành VP hợp lệ cho cuộc bỏ phiếu đó.

Điều kiện thứ tư là tính không chia được và ảnh hưởng của từng phiếu. S3 giữ nguyên 335 nghiệm tối ưu đã chứng minh, 273 phương án mới cho cận trên và 415 trường hợp không khả thi trong miền một nguồn, một đích. Trong 377 đề xuất, tồn tại ít nhất một ví mà việc chuyển toàn bộ phiếu tới một lựa chọn khác làm outcome đạt mục tiêu. Kết quả chứng minh sức ảnh hưởng có điều kiện của phiếu, không chứng minh quyền điều khiển, thỏa thuận hối lộ hay động cơ của chủ ví. Số ví trong một chứng nhân S3 cũng không tự là số ví tối thiểu.

| Nhóm | Giá trị | n | S1 hữu hạn | Tỷ phần S1 hữu hạn | Trung vị m/V tối thiểu | Trung vị m/V infimum | Có phiếu đơn đảo được |
| --- | --- | --- | --- | --- | --- | --- | --- |
| proposal_type | ban_name | 62 | 38 | 61.29% | 0.6094 | 0.4999 | 26 |
| proposal_type | catalyst | 2 | 1 | 50.00% | 0.5000 | không xác định | 1 |
| proposal_type | governance | 44 | 35 | 79.55% | 0.4993 | 0.2750 | 22 |
| proposal_type | grant | 451 | 246 | 54.55% | 0.4816 | 0.2968 | 147 |
| proposal_type | linked_wearables | 73 | 24 | 32.88% | 0.3605 | 0.1809 | 20 |
| proposal_type | poi | 391 | 264 | 67.52% | 0.5000 | 0.3229 | 161 |
| phase | development | 257 | 129 | 50.19% | 0.5000 | 0.3166 | 96 |
| phase | final_historical | 114 | 93 | 81.58% | 0.4955 | 0.3134 | 50 |
| phase | validation | 652 | 386 | 59.20% | 0.5000 | 0.2955 | 231 |

Độ nhạy khác nhau theo loại và thời kỳ. Trong giai đoạn development, 129/257 đề xuất có S1 hữu hạn; tỷ phần tương ứng ở validation là 386/652 và ở final_historical là 93/114. Thành phần đề xuất và phiên bản quy tắc thay đổi giữa các giai đoạn, nên khác biệt này chưa chứng minh hệ thống trở nên dễ bị tấn công hơn theo thời gian. Các phân vị riêng và cỡ mẫu theo loại nghiệm được lưu trong bảng phân tích nhóm.

Quan hệ giữa tập trung và ngưỡng cũng không đơn giản. Hệ số Spearman giữa HHI và m/V trong S1 khoảng 0,254 ở nhóm có tối thiểu và 0,118 ở nhóm infimum. Trong nhóm S3 đã chứng minh tối ưu, hệ số khoảng 0,741. Phiếu lớn vừa có thể quyết định outcome vừa làm lượng VP buộc phải chuyển nguyên vẹn lớn hơn. Những tương quan này chỉ mô tả mẫu quan sát, không có diễn giải nhân quả hoặc xác suất rủi ro; ví lặp lại và khác biệt về quy tắc vẫn là các giới hạn.

Nghiên cứu không ép các đề xuất thành ba mức rủi ro bằng các ngưỡng phần trăm tùy ý. Thay vào đó, đường bao năng lực biểu diễn số outcome có thể đổi theo lượng VP giả định, giữ riêng điểm biên đạt và không đạt. Mỗi điểm được lấy từ ngưỡng quan sát, không phải một chuẩn rủi ro chính thức. Với S2, đường bao vẫn phụ thuộc giả định chưa ràng buộc nguồn cung.

Các điều kiện trên nối với mô hình kinh tế của Chương 3 qua tính khả thi của hành động. Nhu cầu VP thấp có thể giảm lượng quyền cần huy động, nhưng không đảm bảo chi phí tiền thấp. Lợi ích kỳ vọng dương không đồng nghĩa có đủ ngân sách; đủ ngân sách cũng không đảm bảo tiếp cận được quyền hợp lệ tại snapshot. Outcome từ tally và quyết định thực thi phải tiếp tục tách biệt. Vì thiếu hàm huy động có chứng cứ, nghiên cứu không đặt một điểm tới hạn ngân sách bằng USD.

Đối với hệ thống năm 2026, tài liệu và mã công khai hỗ trợ nhận diện những lớp cần xác minh, nhưng chưa ánh xạ được phiên bản triển khai cho 1.011 đề xuất gần đây. Không dùng mã năm 2023 hoặc nội dung nhánh hiện nay thay cho toàn bộ lịch sử. Do đó, kết luận định lượng hiện chỉ áp dụng có điều kiện trên mẫu lịch sử, chưa xác định được điểm tới hạn của toàn bộ hệ thống hiện tại. Đánh giá nguồn và điều kiện mở rộng được trình bày trong tài liệu CURRENT_SCOPE.

Kết quả có thể chuyển sang Chương 4 dưới dạng phân bổ VP đã quan sát, nhóm đề xuất, ngưỡng ứng viên, miền hành động và các mốc kiểm tra outcome. Các tham số về lợi ích riêng, ngân sách, chấp nhận hối lộ, phối hợp và nguồn cung VP chưa tham gia vẫn cần dữ liệu hoặc giả định công khai. Các thống kê sau đóng chỉ dùng làm mục tiêu đối chiếu, không được coi là thông tin tác tử biết trước. Với các giới hạn được giữ rõ, Chương 3 đủ cơ sở hoàn thiện bản thảo phân tích lịch sử và đặc tả đầu vào cho thí nghiệm sau này.
