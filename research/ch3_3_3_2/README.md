# Tái lập mục 3.3.2

Chạy từ D:\BTL_Blockchain với Python 3.10 trở lên, chỉ dùng thư viện chuẩn và module đọc/tally/Governance có sẵn. Không sửa các thư mục trước, không chạy collector, không có giao dịch blockchain, ABM hoặc Monte Carlo.

```powershell
python ch3_3_3_2/analysis.py
python ch3_3_3_2/verify.py
python ch3_3_3_2/render_reports.py
```

`analysis.py` kiểm tra checksum nguồn, cấu trúc và liên kết, tái dựng đúng phiếu B binding, tính chỉ tiêu mới và tổng hợp. `verify.py` chạy kiểm thử, đối chiếu số phiếu đơn bằng gọi Governance trực tiếp rồi replay với mạng bị chặn vào replay/. `render_reports.py` sinh các tài liệu Markdown từ kết quả và VERIFICATION. Xem RUN_LOG.txt, VERIFY_LOG.txt và TEST_LOG.txt cho lần bàn giao này. Có thể chạy riêng `python -m unittest discover -s ch3_3_3_2/tests -v`.

## Tệp dữ liệu

| Tệp | Khóa và ý nghĩa |
| --- | --- |
| CH3_3_3_2_RESULTS.csv | snapshot_id duy nhất; 2.852 đề xuất, 1.023 ANALYZED, 1.829 NOT_EVALUATED và lý do; một dòng/đề xuất |
| GROUP_METRICS.csv | group,value,scenario,status; cỡ mẫu, phân vị VP và tỷ số tách theo trạng thái, không gộp cận trên thành tối ưu |
| CONCENTRATION_ASSOCIATIONS.csv | group,value,scenario,status,feature; Spearman mô tả, không p-value |
| CAPACITY_CURVES.csv | scenario,default_gap_group,capacity_share_exact; số đạt bên dưới, tại và bên trên điểm biên |
| THRESHOLD_PROXIMITY.csv | snapshot_id; hạng theo trị tuyệt đối khoảng cách có dấu, không phân loại rủi ro |
| S1_OTHER_OBSTRUCTIONS.csv | snapshot_id; năm trường hợp S1 vướng ngoài thiếu tổng VP |

Các tiền tố s1/s2/s3 kế thừa đúng scenario và trạng thái 3.3.1. `vp_margin`, `lower_bound_vp`, `upper_bound_vp` có đơn vị VP; `over_total`, `over_threshold`, Gini/HHI/top-k và khoảng cách chuẩn hóa không có đơn vị. `signed_winner_threshold_gap_vp=T−W`. Tỷ số xuất 40 chữ số có nghĩa; phân loại và điểm biên dùng hữu tỷ chính xác. CSV không có công thức bảng tính động. Ô trống là thiếu, không áp dụng hoặc không xác định theo cột trạng thái, không phải 0.

`s3_witness_wallet_count` chỉ là số ví của chứng nhân đã có, không tối ưu số ví. `minimum_wallet_count_if_proven_one=1` chỉ khi kiểm tra độc lập có phiếu đơn đạt mục tiêu. Không có danh sách địa chỉ mới được xuất. Các trọng số nguồn được đọc trong bộ nhớ từ dữ liệu có sẵn.

Một đề xuất V=0 làm chuẩn hóa theo tổng và tập trung không xác định. Đường năng lực ghi `denominator_proposals`, `denominator_normalizable` và `normalization_undefined`; không dùng mẫu số tổng để ngầm coi trường hợp thiếu là không nhạy. Với S2 một ngưỡng hữu hạn trong trường hợp V=0 vẫn tồn tại ở đơn vị VP nhưng không có tỷ số m/V.

## Bằng chứng và giới hạn

PROTECTED_INPUTS khóa 1,236 tệp có trước nhiệm vụ. INPUT_AUDIT lưu cấu trúc và hash tệp đã rà soát. OUTPUT_MANIFEST khóa các CSV; VERIFICATION ghi kiểm thử, đối chiếu trực tiếp và replay. CURRENT_EVIDENCE lưu URL và giới hạn của việc đọc nguồn công khai; chương trình phân tích/replay không truy cập web.

Tất cả kết quả về outcome phụ thuộc quy tắc ứng viên; giữ bảy mismatch, 49 DEFAULT và deployment chưa xác minh. Chưa đánh giá outcome cho cohort gần đây. Không coi tỷ số là xác suất, tổng ví đã vote là eligible universe hoặc VP là USD. Hướng dẫn diễn giải trong CRITICAL_THRESHOLD_MODEL, GROUP_ANALYSIS và CURRENT_SCOPE.
