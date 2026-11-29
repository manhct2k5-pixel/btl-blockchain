# Kết luận điều hành

Thu được **2,856 đề xuất, 177,802 phiếu còn lưu và 8,695 địa chỉ ví**. Có 2,852 tally cuối đầy đủ, 1,782 đề xuất nhị phân có ngưỡng để đối chứng khám phá, **0 đề xuất đủ bằng chứng triển khai quy tắc lịch sử cho E1 chính thức**. Nguồn: `data/collection_manifest.json`, `tables/Data_Funnel.csv`.

M0 không đạt kiểm định ngoài mẫu; kết luận mô phỏng chỉ có điều kiện trong mô hình giả định.

Trong 90 ô α × tập trung × số ví, **12 ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **0 cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.

| hypothesis   |   fails |   inconclusive |   meets |
|:-------------|--------:|---------------:|--------:|
| H1           |      59 |              9 |      22 |
| H2           |      10 |              0 |      80 |
| H3           |       0 |              3 |      87 |

Mỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`.

Pilot 1,800 lượt; MAIN 4,500 lượt (50 seed × 90 ô), 24 kỳ/lượt; tám nhánh độ nhạy 36,000 lượt. Tổng 42,300 lượt thành công, 0 lượt lỗi mô phỏng; không tính phát lại lịch sử, 1.200 kỳ kiểm định M0, hay structural stress vào số này. Log: `logs/*_execution.json`.

QC1 chỉ hạn chế đóng góp vào ngưỡng, giữ nguyên đa số theo tổng VP. Với phiếu cố định, tập thông qua QC1 là tập con của M0. Chia ví đủ nhiều có thể phục hồi toàn bộ đóng góp của cùng chủ sở hữu; HHI theo ví giảm không chứng minh quyền lực chủ giảm.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
