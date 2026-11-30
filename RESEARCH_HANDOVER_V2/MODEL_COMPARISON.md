# So sánh V1 và ba mô hình ứng viên

M0-A lấy mẫu nguyên proposal quá khứ, giữ quan hệ giữa VP, lựa chọn, số ví, type và threshold; điều kiện theo metadata type/threshold và cửa sổ quá khứ. Đây là đối chứng thống kê, không phải ABM hành vi. M0-B dùng nhóm VP/tần suất, xác suất beta-binomial có điều kiện, lựa chọn Yes/No/Abstain và VP quan sát gần nhất. M0-C thêm recency, khác biệt lựa chọn cá nhân và phản hồi tham gia mô phỏng chỉ sau khi kỳ trước đóng. Không áp nhãn harmful/normal lên lịch sử.

Tập rủi ro B/C chỉ gồm ví từng xuất hiện trong 365 ngày trước, không phải toàn bộ ví đủ quyền. Không sử dụng ví mới tương lai để tăng độ khớp. Threshold là metadata lưu trong bộ V1; ngoài registry B không được coi là đã chứng nhận thời điểm áp dụng. Tất cả mô hình dùng cùng cohort đích và cùng đơn vị VP tuyệt đối.

| model   | metric   |   mean_error |   worst_error |   folds_passed |   folds |   defined_folds |
|:--------|:---------|-------------:|--------------:|---------------:|--------:|----------------:|
| M0-A    | MH1      |    0.288449  |      0.388377 |              1 |       4 |               4 |
| M0-A    | MH2      |    0.255201  |      0.366429 |              1 |       4 |               4 |
| M0-A    | MH3      |    0.131138  |      0.178615 |              0 |       4 |               4 |
| M0-A    | MH4      |    0.341032  |      0.410675 |              0 |       4 |               4 |
| M0-A    | MH5      |    0.111157  |      0.248174 |              0 |       4 |               4 |
| M0-A    | MH6      |    0.0681738 |      0.168599 |              2 |       4 |               4 |
| M0-A    | MH7      |    5.54892   |      8.56013  |              0 |       4 |               3 |
| M0-B    | MH1      |    0.215031  |      0.354561 |              2 |       4 |               4 |
| M0-B    | MH2      |    0.221807  |      0.320628 |              1 |       4 |               4 |
| M0-B    | MH3      |    0.153213  |      0.320628 |              1 |       4 |               4 |
| M0-B    | MH4      |    0.473094  |      0.724765 |              0 |       4 |               4 |
| M0-B    | MH5      |    0.0762423 |      0.126845 |              2 |       4 |               4 |
| M0-B    | MH6      |    0.0535356 |      0.138785 |              3 |       4 |               4 |
| M0-B    | MH7      |    5.42948   |      7.69103  |              0 |       4 |               3 |
| M0-C    | MH1      |    0.200321  |      0.364903 |              2 |       4 |               4 |
| M0-C    | MH2      |    0.207069  |      0.290145 |              1 |       4 |               4 |
| M0-C    | MH3      |    0.140329  |      0.289888 |              1 |       4 |               4 |
| M0-C    | MH4      |    0.434765  |      0.770739 |              1 |       4 |               4 |
| M0-C    | MH5      |    0.0944314 |      0.157541 |              1 |       4 |               4 |
| M0-C    | MH6      |    0.0583539 |      0.142514 |              3 |       4 |               4 |
| M0-C    | MH7      |    5.08396   |      6.48315  |              0 |       4 |               3 |
| V1      | MH1      |    0.657331  |      0.997722 |              0 |       4 |               4 |
| V1      | MH2      |    0.356681  |      0.519121 |              0 |       4 |               4 |
| V1      | MH3      |    0.0944601 |      0.161754 |              1 |       4 |               4 |
| V1      | MH4      |    0.841184  |      0.993201 |              0 |       4 |               4 |
| V1      | MH5      |    0.153438  |      0.220967 |              0 |       4 |               4 |
| V1      | MH6      |    0.311867  |      0.468206 |              0 |       4 |               4 |
| V1      | MH7      |    8.34386   |     10.6258   |              0 |       4 |               3 |

| fold   |   M0-A |   M0-B |   M0-C |   V1 |
|:-------|-------:|-------:|-------:|-----:|
| F1     |      0 |      0 |      0 |    0 |
| F2     |      0 |      0 |      0 |    0 |
| F3     |      0 |      0 |      0 |    0 |
| F4     |      0 |      0 |      0 |    0 |

True trong bảng fold đòi toàn bộ bảy mẫu hình ở ứng viên được chọn theo development; không đồng nghĩa có scope quy tắc đã xác minh hoặc holdout mới. Gate cuối còn kiểm Verified_Scope_Gate. Không chọn mô hình vì QC1 cho kết quả thuận lợi; M0-C không được ưu tiên chỉ vì phức tạp hơn.

