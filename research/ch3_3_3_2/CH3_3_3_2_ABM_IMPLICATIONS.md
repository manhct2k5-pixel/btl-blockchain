# Đầu vào và yêu cầu kiểm chứng cho Chương 4

Mục này chỉ bàn giao đại lượng và yêu cầu thiết kế, không xây dựng hành vi ABM, chạy Monte Carlo hoặc thử cơ chế phòng thủ. Dữ liệu chính được mở rộng đúng về B binding: 63,662 phiếu, 6,004 ví từng tham gia trong 1,023 đề xuất. Đây không phải tổng thể đủ điều kiện hoặc danh tính tác tử độc lập.

## A. Đại lượng quan sát và tái dựng từ dữ liệu

| Đầu vào | Nguồn và đơn vị | Cách dùng hợp lệ | Giới hạn thông tin |
| --- | --- | --- | --- |
| Trọng số từng phiếu, lựa chọn, timestamp, snapshot | votes_recovered và metadata; VP, thời gian, chỉ số | Tái hiện mẫu tham gia có điều kiện; giữ cả số 0 và labels gốc | Không cho tác tử biết toàn bộ người sẽ vote trước khi họ xuất hiện |
| Loại và thời hạn đề xuất | metadata; phân loại và UTC | Phân tầng tình huống hoặc replay thời gian | Chỉ thuộc tính đã công bố ở thời điểm quyết định |
| Ngưỡng, phiên bản ứng viên | Baseline và kết quả 3.3.1; VP và commit | Mô phỏng có điều kiện trên quy tắc, giữ DEFAULT/deployment flag | Ứng viên không phải sự thật production đã xác minh |
| Phân bổ VP đã sử dụng, Gini, HHI, top-k | RESULTS; sau đóng, không đơn vị | Mục tiêu đối chiếu kết quả và kiểm cấu trúc mẫu | Không đưa thống kê sau đóng vào thông tin biết trước |
| Ngưỡng S1/S2 và trạng thái S3 | Kết quả 3.3.1; VP, loại cận | Mốc kiểm tính đúng thuật toán và miền khả thi | Không cho tác tử dùng đáp án hindsight như tín hiệu trước vote |
| Điều kiện tổng VP và phiếu đơn | RESULTS và bảng khoảng; boolean, số ví | Chọn tình huống kiểm tra ảnh hưởng cấu trúc | Quyền điều khiển ví, sự đồng ý và động cơ vẫn chưa biết |

Các ngưỡng tối ưu là đại lượng suy ra có điều kiện, không phải tham số sở thích quan sát. S3 có 273 cận trên chỉ dùng như chứng nhân hoặc khoảng, không làm nhãn nghiệm tối ưu huấn luyện. 410 trường hợp V<T là đối chứng cho tác động của việc giữ tổng, không đại diện toàn hệ thống an toàn.

## B. Đại lượng có thể ước lượng

Phân vị VP, phân bố số người tham gia và thời gian xuất hiện có thể ước lượng theo nhóm khi mô tả quần thể quan sát. Để hiệu chỉnh mô hình, giữ development đóng trước 01/01/2022, dùng validation năm 2022 và final_historical từ năm 2023 cho đối chiếu đã định trước. Tài liệu GROUP_ANALYSIS mô tả toàn bộ mẫu, nên phân vị toàn mẫu không phải bộ tham số fit không rò rỉ thông tin.

Ví lặp lại giữa đề xuất tạo phụ thuộc. Việc lấy mẫu phải giữ cấu trúc ví và đề xuất, hoặc nêu rõ đối chứng đã cố ý phá phụ thuộc. Không dùng kiểm định i.i.d. trên từng phiếu để tạo độ chắc chắn giả. Không suy eligible turnout từ tập ví đã tham gia.

## C. Đại lượng vẫn phải giả định hoặc bổ sung

Lợi ích riêng, sở thích, ngân sách và dòng tiền, chi phí cơ hội, mức chấp nhận hối lộ, cơ chế cam kết, khả năng phối hợp, cùng chủ giữa các ví, tập eligible nonvoters, quyền VP khả dụng, tín dụng, thanh khoản, giá trị thu hồi, niềm tin về phản ứng và xác suất thực thi đều chưa được nhận diện đầy đủ. Nếu đưa vào ABM, phải gắn nhãn giả định và công bố miền, đơn vị, nguồn cùng phân tích độ nhạy. Không chuyển m/V thành xác suất nhận hối lộ hoặc xác suất tấn công.

## Điều kiện phòng thủ cần được kiểm tra sau này

| Kết quả làm căn cứ | Yêu cầu thí nghiệm cần thiết ở Chương 4 |
| --- | --- |
| Đầu mút mở và quy tắc hòa | Đối chiếu đúng tại biên và hai phía, không cộng VP tùy ý |
| 410 trường hợp giữ tổng không đạt ngưỡng | Phân biệt tái phân bổ và bổ sung VP đã đủ điều kiện |
| S2 hữu hạn nhưng cung chưa rõ | Công bố hạn mức VP hợp lệ, không giả cung vô hạn như thực tế |
| 377 đề xuất có phiếu đơn đổi outcome | Kiểm ảnh hưởng tập trung dưới cùng nguồn lực và sở thích, không gán ví thật là kẻ tấn công |
| 335 tối ưu và 273 cận trên S3 | Đánh giá khoảng kết quả và sai số chứng minh riêng |
| Khác biệt loại, thời kỳ, DEFAULT | So sánh trong cùng cohort và quy tắc; tách bất định chứng cứ |

## Liên hệ câu hỏi nghiên cứu

RQ2: “Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?” Ngưỡng VP ràng buộc nhu cầu nguồn lực, nhưng utility và ngân sách vẫn cần đầu vào riêng. Lợi ích kỳ vọng dương không đảm bảo đủ vốn; đủ vốn không đảm bảo có quyền hợp lệ tại snapshot.

RQ3: “Hệ quả động lực học (dynamics) của các cuộc tấn công thao túng khi mô phỏng trên quy mô lớn là gì?” Các kết quả sau đóng chỉ cung cấp mốc đối chiếu tĩnh. Động lực cần lịch thông tin, quyết định và phản ứng theo thời gian; chưa được trả lời bằng thống kê hiện tại.

RQ4: “Hiệu năng của các cơ chế phòng thủ trong việc giảm thiểu rủi ro thao túng trên không gian ABM ra sao?” Các điều kiện tới hạn xác định tình huống cần kiểm tra. Khi so sánh cơ chế phải giữ cùng nguồn lực, mục tiêu, cohort và định nghĩa outcome. Chưa có kết quả hiệu năng phòng thủ trong mục này.
