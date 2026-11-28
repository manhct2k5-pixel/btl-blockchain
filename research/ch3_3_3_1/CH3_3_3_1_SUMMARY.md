# Tổng hợp thực nghiệm mục 3.3.1

Đọc lại 2,852 đề xuất và 177,729 phiếu; tái dựng mức B gồm 1,667 đề xuất. Mẫu chính có 1,023 đề xuất binding, 1,016 khớp và 7 không khớp trạng thái chính thức. Giữ cả bảy sai khác. Mức C có 1,006 trường hợp trong mẫu này và không được dùng để chọn mẫu chính. Có 1,018 đề xuất có giá trị VP hữu hạn ở ít nhất một kịch bản; năm đề xuất không có phương án đạt mục tiêu trong cả ba miền đã định nghĩa.

## Trạng thái nghiệm

| Kịch bản | Tối thiểu đạt được, đã chứng minh | Infimum không đạt | Cận trên khả thi | Không khả thi trong mô hình |
| --- | --- | --- | --- | --- |
| S1: chuyển VP liên tục | 307 | 301 | 0 | 415 |
| S2: thêm VP đủ điều kiện | 850 | 167 | 0 | 6 |
| S3: chuyển ví nguyên vẹn | 335 | 0 | 273 | 415 |

S1 có 608 chứng nhân, S2 có 1.017 ngưỡng toán học kèm chứng nhân và S3 có 608 phương án ví đạt outcome. S3 gồm 335 tối ưu đã chứng minh và 273 phương án chỉ cho cận trên. Số lượng trong bảng là theo từng kịch bản, không cộng thành số đề xuất độc lập. Không khả thi luôn có nghĩa trong miền một nguồn, một đích hoặc một đích bổ sung đã định nghĩa.

## Phân bố VP

| Kịch bản | Trạng thái | n | Q25 VP | Trung vị VP | Q75 VP |
| --- | --- | --- | --- | --- | --- |
| S1: chuyển VP liên tục | EXACT_MINIMUM | 307 | 499271.7217262031766655 | 850012.00067308738859275 | 1837905.6699660326633077395 |
| S1: chuyển VP liên tục | INFIMUM_ONLY | 301 | 178043.2869248614916939 | 620911.97843371369118735 | 1486942.20069347101402772 |
| S2: thêm VP đủ điều kiện | EXACT_MINIMUM | 850 | 500000 | 1211308.37859082779801758 | 3796507.416838965350691425 |
| S2: thêm VP đủ điều kiện | INFIMUM_ONLY | 167 | 769794.038560650033144162 | 1704317.753924629021962354 | 3142881.9198280306333519245 |
| S3: chuyển ví nguyên vẹn | EXACT_MINIMUM | 335 | 336304.81592999875973255 | 860731.8018731931 | 2026000 |
| S3: chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 273 | 451949.1874987199829538 | 993168.0851766401676335 | 1895615.95482663771806777 |

Các phân vị lấy nội suy tuyến tính trên thứ tự mẫu. Tệp CSV giữ số thập phân đầy đủ. Không trộn cận trên của tìm kiếm ví với phân bố nghiệm tối ưu. Các dòng INFIMUM_ONLY mô tả phân bố đầu mút không đạt, không phải lượng VP nhỏ nhất có thể thực hiện.

Trên 607 đề xuất có ngưỡng hữu hạn ở cả S1 và S2, trung vị tỷ số ngưỡng S2/S1 là 2.000000; 189 trường hợp lớn hơn 2. Đây là tỷ số các tối thiểu hoặc infimum, không phải tỷ số chi phí tiền tệ.

## Khác biệt theo loại và thời kỳ

| Nhóm | Giá trị | Kịch bản | n | Tối thiểu | Infimum | Cận trên | Không khả thi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| proposal_type | ban_name | S1: chuyển VP liên tục | 62 | 15 | 23 | 0 | 24 |
| proposal_type | ban_name | S2: thêm VP đủ điều kiện | 62 | 34 | 28 | 0 | 0 |
| proposal_type | ban_name | S3: chuyển ví nguyên vẹn | 62 | 31 | 0 | 7 | 24 |
| proposal_type | catalyst | S1: chuyển VP liên tục | 2 | 1 | 0 | 0 | 1 |
| proposal_type | catalyst | S2: thêm VP đủ điều kiện | 2 | 2 | 0 | 0 | 0 |
| proposal_type | catalyst | S3: chuyển ví nguyên vẹn | 2 | 1 | 0 | 0 | 1 |
| proposal_type | governance | S1: chuyển VP liên tục | 44 | 5 | 30 | 0 | 9 |
| proposal_type | governance | S2: thêm VP đủ điều kiện | 44 | 39 | 5 | 0 | 0 |
| proposal_type | governance | S3: chuyển ví nguyên vẹn | 44 | 13 | 0 | 22 | 9 |
| proposal_type | grant | S1: chuyển VP liên tục | 451 | 119 | 127 | 0 | 205 |
| proposal_type | grant | S2: thêm VP đủ điều kiện | 451 | 372 | 75 | 0 | 4 |
| proposal_type | grant | S3: chuyển ví nguyên vẹn | 451 | 109 | 0 | 137 | 205 |
| proposal_type | linked_wearables | S1: chuyển VP liên tục | 73 | 3 | 21 | 0 | 49 |
| proposal_type | linked_wearables | S2: thêm VP đủ điều kiện | 73 | 70 | 1 | 0 | 2 |
| proposal_type | linked_wearables | S3: chuyển ví nguyên vẹn | 73 | 12 | 0 | 12 | 49 |
| proposal_type | poi | S1: chuyển VP liên tục | 391 | 164 | 100 | 0 | 127 |
| proposal_type | poi | S2: thêm VP đủ điều kiện | 391 | 333 | 58 | 0 | 0 |
| proposal_type | poi | S3: chuyển ví nguyên vẹn | 391 | 169 | 0 | 95 | 127 |
| phase | development | S1: chuyển VP liên tục | 257 | 72 | 57 | 0 | 128 |
| phase | development | S2: thêm VP đủ điều kiện | 257 | 232 | 25 | 0 | 0 |
| phase | development | S3: chuyển ví nguyên vẹn | 257 | 95 | 0 | 34 | 128 |
| phase | final_historical | S1: chuyển VP liên tục | 114 | 35 | 58 | 0 | 21 |
| phase | final_historical | S2: thêm VP đủ điều kiện | 114 | 68 | 40 | 0 | 6 |
| phase | final_historical | S3: chuyển ví nguyên vẹn | 114 | 43 | 0 | 50 | 21 |
| phase | validation | S1: chuyển VP liên tục | 652 | 200 | 186 | 0 | 266 |
| phase | validation | S2: thêm VP đủ điều kiện | 652 | 550 | 102 | 0 | 0 |
| phase | validation | S3: chuyển ví nguyên vẹn | 652 | 197 | 0 | 189 | 266 |

`GROUP_METRICS.csv` cung cấp thêm phân vị tách theo trạng thái và họ quy tắc. So sánh giữa loại và thời kỳ chỉ có tính mô tả: thành phần mẫu, ngưỡng và phiên bản khác nhau, chưa nhận diện tác động nhân quả của loại đề xuất.

Chuyển VP giữ tổng và chỉ thay đổi phân bố, còn bổ sung VP tăng tổng. Vì Governance còn kiểm tra ngưỡng và quy tắc hòa, không thể dùng duy nhất một nửa chênh lệch hai lựa chọn cho mọi đề xuất. Các nhánh có điều kiện nghiêm ngặt tạo 301 infimum ở S1 và 167 ở S2. Việc có nhiều đề xuất khả thi hơn ở S2 phản ánh miền nới lỏng nguồn cung chưa quan sát, không xác nhận khả năng huy động thực tế.

Trong 415 trường hợp không khả thi ở S1, 410 có tổng VP tham gia nhỏ hơn ngưỡng. Khi giữ tổng, không lựa chọn nào có thể đạt ngưỡng đó. Đây là một chứng nhận giới hạn theo tổng trong các quy tắc tương ứng, không khái quát cho mọi họ Governance. Năm trường hợp còn lại cần xét đúng miền lựa chọn và phiên bản, không quy toàn bộ bất khả thi cho thiếu tổng VP. Không có đề xuất mẫu chính có VP của winner ban đầu bằng đúng ngưỡng; hành vi tại dấu bằng được kiểm chứng bằng fixture thay vì suy từ mẫu thực nghiệm.

## Phạm vi loại trừ và sai khác

| Lý do chưa tính | Số đề xuất |
| --- | --- |
| NO_HISTORICAL_RULE | 1011 |
| B_NONBINDING_TARGET_NOT_PREDEFINED | 644 |
| NOT_CLOSED_BY_ARCHIVED_CAPTURE | 20 |
| NO_ARCHIVED_GOVERNANCE | 152 |
| A_NOT_FINAL_OR_INCOMPLETE | 2 |

Tổng loại khỏi mẫu chính là 1,829; vẫn có ba dòng NOT_EVALUATED cho mỗi đề xuất để bảo toàn dấu vết lựa chọn mẫu.

| Snapshot ID | Loại | Outcome tính lại | Trạng thái chính thức |
| --- | --- | --- | --- |
| 0x0a581f2f7ea548cc89c88b4fee8c592ef1612532085d898eb8f1a82d20e02c46 | grant | FINISHED | enacted |
| 0x27e63750163862670336fd6d39478c16a9cb93f4c5d5d56f140dbbb5cca7522d | grant | FINISHED | rejected |
| 0x84e766eda6d1848e29ac6fda1929b7275446143b63c04684e307eeb6a84dd132 | grant | FINISHED | rejected |
| 0xc6247d22f266f76ea7842117fb2fe6b5c027a1582bc211710908141a5ffc51b5 | grant | FINISHED | rejected |
| 0xdd438bbd8e2a9c22974f6f680ba29b6ced48f742b9ea8d91210dac34b7d0f49c | linked_wearables | FINISHED | enacted |
| QmPSxiVjBuhQq1dgjRwGEeTDhTjgzR4nHtL8BTd5W3TuXa | grant | ACCEPTED | rejected |
| QmfEL7SCah8uB2x16gdvbTBraCk7X1vYHPCuf2KDkkptWV | grant | ACCEPTED | rejected |

Hai trường hợp tính ACCEPTED nhưng chính thức rejected vẫn được tối ưu tới REJECTED theo chính sách đã định nghĩa. Việc mục tiêu trùng trạng thái đã ghi nhận không được coi là đã thực hiện đảo trạng thái chính thức. Năm trường hợp FINISHED được giữ riêng.

Mọi kết quả phụ thuộc phiên bản Governance ứng viên. Deployment production chưa được xác minh cho toàn bộ mẫu; 49 đề xuất có khoảng trống chứng cứ DEFAULT và 10 có cờ lớp ngân sách chưa xác minh. DEFAULT được giữ như giả định ứng viên có gắn cờ, không được nâng thành sự thật triển khai. Không áp dụng các quy tắc này cho 1.011 đề xuất gần đây chưa có phiên bản lịch sử phù hợp. Không suy ra khả năng thay đổi quyết định quản trị thủ công hoặc thực thi từ tally phản thực tế.

| DEFAULT thiếu chứng cứ | Kịch bản | n | Tối thiểu | Infimum | Cận trên | Không khả thi |
| --- | --- | --- | --- | --- | --- | --- |
| False | S1: chuyển VP liên tục | 974 | 293 | 278 | 0 | 403 |
| False | S2: thêm VP đủ điều kiện | 974 | 825 | 149 | 0 | 0 |
| False | S3: chuyển ví nguyên vẹn | 974 | 328 | 0 | 243 | 403 |
| True | S1: chuyển VP liên tục | 49 | 14 | 23 | 0 | 12 |
| True | S2: thêm VP đủ điều kiện | 49 | 25 | 18 | 0 | 6 |
| True | S3: chuyển ví nguyên vẹn | 49 | 7 | 0 | 30 | 12 |

Nhóm không có cờ thiếu DEFAULT vẫn chưa được chứng minh deployment production. Phân tách này chỉ thể hiện một chiều bất định nguồn.

Không có chi phí tiền tệ được xác định. Chưa có chứng cứ kết quả VP nhỏ là dấu hiệu đã xảy ra thao túng.
