# Kiểm định thời gian lồng nhau

F1 train trước 2022, selection 2022, test 2023; F2 trước 2023/2023/2024; F3 trước 2024/2024/2025; F4 trước 2025/2025/2026 đến cutoff V1. Train chỉ có proposal đã đóng. Feature tại mỗi start chỉ có dữ liệu end<start, kể cả các proposal khác mở chồng nhau. Hyperparameter khóa trước test; trạng thái quan sát quá khứ có thể cập nhật khi thực sự đã đóng, nên đây là dự báo one-step prequential, không phải phát triển tự do không quan sát suốt năm.

Kết quả thời gian là tái phân tích dữ liệu đã được xem ở V1, không phải holdout xác nhận hoàn toàn mới. Không nâng mức bằng chứng chỉ vì thay tên tập dữ liệu.

MH1/MH2/MH4 dùng KS trên VP tuyệt đối/Nakamoto/số ví; MH3/MH5/MH6 dùng sai lệch tỷ lệ. MH7 là kiểm tra lại sáu giới hạn trong các type có ≥30 quan sát ở development và đích; thiếu hỗ trợ ghi không xác định/không đạt. CI t 95% trên sai lệch từng seed đo bất định mô phỏng, chưa bao gồm toàn bộ bất định mẫu thực tế. Không coi 50/1000 lần tái sinh cùng proposal là thêm dữ liệu DAO độc lập.

| fold   |   M0-A |   M0-B |   M0-C |   V1 |
|:-------|-------:|-------:|-------:|-----:|
| F1     |      0 |      0 |      0 |    0 |
| F2     |      0 |      0 |      0 |    0 |
| F3     |      0 |      0 |      0 |    0 |
| F4     |      0 |      0 |      0 |    0 |

Để chạy QC1 xác nhận còn cần mô hình hành vi, selection và test cùng đạt, cộng đủ dữ liệu verified theo thời gian/type. Verified_Scope_Gate hiện cho 0 cấu hình đủ điều kiện. Những fold 2026 có ít proposal không thể được cứu bằng tăng số seed; số quan sát lịch sử vẫn cố định. Không được gọi test đã xem ở V1 là hoàn toàn độc lập.

