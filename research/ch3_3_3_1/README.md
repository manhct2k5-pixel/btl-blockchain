# Tái lập mục 3.3.1

Chạy từ `D:\BTL_Blockchain` với Python 3.10 trở lên. Chỉ dùng thư viện chuẩn và các module Baseline có sẵn. Không cài gói, truy cập mạng hoặc gửi giao dịch.

```powershell
python ch3_3_3_1/run_analysis.py
python ch3_3_3_1/verify.py
python ch3_3_3_1/render_reports.py
```

Lệnh đầu xác minh dữ liệu và tính lại toàn bộ. Lệnh thứ hai chạy kiểm thử, kiểm tra chứng nhân và tái lập vào `replay/` với socket mạng bị chặn, đối chiếu SHA256 của bốn CSV. Lệnh cuối sinh lại sáu tài liệu Markdown từ kết quả và bản xác minh. Không sửa `PROTECTED_INPUTS.json` để bỏ qua lỗi nguồn thay đổi.

Có thể chạy riêng kiểm thử:

```powershell
python -m unittest discover -s ch3_3_3_1/tests -v
```

Tham số mặc định: `--exact-wallet-limit 28`, `--wallet-node-limit 10000`. Đây là giới hạn tìm kiếm xác định cho mỗi hướng. Thay tham số có thể cải thiện chứng minh S3 nhưng làm thay đổi CSV. `--output` chỉ chấp nhận thư mục bên trong thư mục nhiệm vụ.

## Đọc kết quả

`CH3_3_3_1_VP_MARGIN_RESULTS.csv` có 8.556 dòng, khóa ghép `snapshot_id,scenario`. Mỗi đề xuất có ba dòng; 3.069 dòng thuộc mẫu chính B binding. Các dòng còn lại giữ lý do NOT_EVALUATED. Trường `vp_margin` là tối thiểu, infimum hoặc cận trên theo `bound_kind` và `status`; không đọc riêng cột này. Đơn vị là VP. `witness_vp` và outcome phản thực tế là chứng nhân, không nhất thiết tối ưu. Giá trị rỗng không phải 0.

`lower_bound_vp`, `upper_bound_vp`, `is_proven_optimum`, `is_exact_infimum` phân biệt chứng minh. Các chỉ số lựa chọn trong CSV bắt đầu từ 1. `original_raw_leaders_json` và `witness_raw_leaders_json` ghi tập chỉ số dẫn đầu, tách khỏi winner Governance và trạng thái chính thức. `selected_vp_values_json` chứa trọng số đã chọn; digest của vote ID giúp kiểm toán nhưng không công bố danh sách địa chỉ.

`DIRECTION_INTERVALS.csv` lưu mọi hướng liên tục và miền đích. `WALLET_DIRECTION_CERTIFICATES.csv` lưu cận và chứng nhận từng hướng ví. `GROUP_METRICS.csv` tổng hợp theo loại, thời kỳ và họ quy tắc, tách phân vị theo trạng thái. `SUMMARY.json` là số liệu máy đọc. Phân vị dùng nội suy tuyến tính theo chỉ số (n−1)p.

Mô hình, giới hạn và bằng chứng thuật toán ở `CH3_3_3_1_VP_MARGIN_MODEL.md` và `CH3_3_3_1_REVIEW.md`. Kết quả chỉ tối ưu một nguồn và một đích; S2 là miền nguồn cung nới lỏng. Tất cả kết quả phụ thuộc quy tắc ứng viên, chưa chứng minh deployment production.
