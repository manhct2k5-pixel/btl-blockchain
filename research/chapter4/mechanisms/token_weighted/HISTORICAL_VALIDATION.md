# Kiểm chứng lịch sử: cơ chế cộng và phiếu cuối

## Mẫu và phương pháp

Dùng đúng B binding trước lọc outcome: 1.023 đề xuất, 63.662 phiếu và 6.004 ví từng xuất hiện. C gồm 1.006 đề xuất được chọn có điều kiện, không được dùng thay mẫu chính. 17 đề xuất ngoài C vẫn được giữ.

Metadata, phiếu, nguồn raw/normalized và tính đủ điều kiện B được kiểm qua loader cũ. Module mới tạo Ballot theo Total VP, choice index, snapshot và nguồn từng phiếu. Đọc các phiếu giữ lại như trạng thái final, không giả toàn bộ lịch thay phiếu đã được tái dựng.

BallotBox cộng độc lập rồi gọi đúng Governance ứng viên. Chỉ sau khi có kết quả mới đối chiếu Baseline/nhãn chính thức, không đưa official status vào công thức.

## Kết quả

| Kiểm | Kết quả | Mẫu số/ý nghĩa |
| --- | ---: | --- |
| Vector VP, số phiếu và outcome trùng Baseline | 1.023 | 1.023 B binding |
| Outcome khớp nhãn quản trị quan sát | 1.016 | 1.023, khoảng 99,32% |
| Outcome không khớp nhãn | 7 | Vẫn trong mẫu chính |
| Phụ thuộc DEFAULT thiếu chứng cứ | 49 | Giữ riêng trong DEFAULT_DEPENDENCY.csv |
| Cờ lớp ngân sách chưa xác minh | 10 | Không đổi outcome bằng lớp ngoài tally |
| Total VP=0 | 1 | Gini/HHI/tỷ trọng không xác định |
| Hòa dẫn đầu raw có VP dương | 0 | Không đồng nhất với mọi phép hòa nội bộ Governance |
| Winner đúng bằng threshold | 0 | Hành vi tại dấu bằng được kiểm bằng fixture |

Outcome tính lại gồm 412 ACCEPTED, 606 REJECTED và năm FINISHED, tổng 1.023. Không ép FINISHED thành không thông qua hoặc thực thi. Khớp Baseline không là xác nhận độc lập production.

## Bảy trường hợp còn khác nhãn

| Snapshot ID | Loại | Outcome tính lại | Nhãn quản trị | DEFAULT thiếu | Cờ ngân sách |
| --- | --- | --- | --- | --- | --- |
| 0x0a581f2f7ea548cc89c88b4fee8c592ef1612532085d898eb8f1a82d20e02c46 | grant | FINISHED | enacted | True | False |
| 0x27e63750163862670336fd6d39478c16a9cb93f4c5d5d56f140dbbb5cca7522d | grant | FINISHED | rejected | True | False |
| 0x84e766eda6d1848e29ac6fda1929b7275446143b63c04684e307eeb6a84dd132 | grant | FINISHED | rejected | True | False |
| 0xc6247d22f266f76ea7842117fb2fe6b5c027a1582bc211710908141a5ffc51b5 | grant | FINISHED | rejected | True | False |
| 0xdd438bbd8e2a9c22974f6f680ba29b6ced48f742b9ea8d91210dac34b7d0f49c | linked_wearables | FINISHED | enacted | True | False |
| QmPSxiVjBuhQq1dgjRwGEeTDhTjgzR4nHtL8BTd5W3TuXa | grant | ACCEPTED | rejected | False | False |
| QmfEL7SCah8uB2x16gdvbTBraCk7X1vYHPCuf2KDkkptWV | grant | ACCEPTED | rejected | False | False |

Các issue_codes nguồn và cờ điều chỉnh thủ công được giữ trong BASELINE_METRICS/HISTORICAL_MISMATCHES. Cờ cho biết giới hạn hoặc dấu vết, chưa chứng minh nguyên nhân nhân quả của từng sai khác. Không lấy mã nhánh hiện nay để sửa DEFAULT lịch sử.

## Phân tách chứng cứ DEFAULT

| Thiếu DEFAULT | Đề xuất | Khớp nhãn | Không khớp nhãn |
| --- | --- | --- | --- |
| False | 974 | 972 | 2 |
| True | 49 | 44 | 5 |

Tách nhóm để diễn giải bằng chứng, không thay mẫu chính nhằm tăng độ khớp. Bất kể DEFAULT, deployment/scoring runtime vẫn chưa được xác minh đầy đủ.

## Liên kết Chương 3

1.023 proposal khớp tổng VP và số ví của 3.3.2; Gini, HHI và top-k khớp trong sai số biểu diễn tỷ số. Với mỗi S1/S2/S3 của 3.3.1, kiểm lại tally gốc, số phiếu, threshold, commit và outcome trước khi chép trường margin/status/bound_kind.

Chỉ liên kết các kết quả cũ, không tối ưu lại, không tăng số nghiệm S3 và không chạy phân tích độ nhạy. Các trường cận trên/cận dưới giữ đúng tên.

## Điều không suy được

Lịch sử chỉ có retained records, nên replacement_count và replacement_outcome_change_batches để trống có trạng thái UNKNOWN, không gán bằng 0. Không tính eligible turnout hoặc tỷ lệ tấn công. Thống kê sau đóng chỉ cho đánh giá, không cung cấp trước cho tác tử.
