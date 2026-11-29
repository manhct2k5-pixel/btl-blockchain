# Kết quả thực nghiệm

Pilot 1,800 lượt; MAIN 4,500 lượt (50 seed × 90 ô), 24 kỳ/lượt; tám nhánh độ nhạy 36,000 lượt. Tổng 42,300 lượt thành công, 0 lượt lỗi mô phỏng; không tính phát lại lịch sử, 1.200 kỳ kiểm định M0, hay structural stress vào số này. Log: `logs/*_execution.json`.

Historical exploratory có 10,692 dòng proposal×α. Số thay đổi so M0 theo α: 

| alpha   |   proposals |   changed |   pass_rate |
|:--------|------------:|----------:|------------:|
| 1       |        1782 |         0 |    0.479237 |
| 1/10    |        1782 |       556 |    0.167228 |
| 1/2     |        1782 |        95 |    0.425926 |
| 1/3     |        1782 |       161 |    0.388889 |
| 1/4     |        1782 |       226 |    0.352413 |
| 1/5     |        1782 |       282 |    0.320988 |

Các giá trị trên chỉ là phản thực giữ nguyên phiếu theo công thức M0/QC1, không phải xác nhận quy tắc triển khai. Kết quả tái dựng mã ứng viên so Governance: 2051/2695 nhãn khớp (76.10% nếu có mẫu); dùng tập trước-kết-quả, không loại các mismatch khỏi mẫu để tăng accuracy. Các nguyên nhân manual override/budget/deployment chưa phân giải hoàn toàn; không gán tất cả mismatch là lỗi tally.

Mọi tỷ lệ MAIN và khoảng tin cậy trong `tables/ABM_Results.csv`; kết quả từng seed ở `data/main_runs.csv`; từng kỳ trong data/main/*.csv.gz. Tập dữ liệu year/type/concentration có bảng riêng. Không có nhãn lịch sử “normal” để tính H2 thực chứng; normal/harmful chỉ là nhãn exogenous synthetic.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
