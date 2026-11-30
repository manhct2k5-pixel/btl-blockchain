# Hiệu chỉnh đa mẫu hình

Thiết kế: Pattern-Oriented Modeling và Simulated Method of Moments trên lưới hữu hạn được khóa trước chạy (`configs/PREREGISTRATION_V2.json`, `PRECISION_AMENDMENT.json`, `CANDIDATE_GRIDS.json` và `MODEL_SOURCE_LOCK.json`). Mất mát là trung bình bình phương sai lệch MH1–MH6 chuẩn hóa bởi giới hạn cũ .2/.05, cộng chẩn đoán theo type đủ n cho MH7. Không chỉ fit tỷ lệ thông qua.

Grid M0-A gồm ba cửa sổ; B gồm 2 prior ×5 hệ số odds; C gồm 2 prior ×3 odds ×2 recency ×2 adaptation. Chạy 10 seed lựa chọn mỗi cấu hình. Các hệ số odds nhân lên log-odds của xác suất khác nhau theo ví/nhóm, không thay bằng một xác suất chung. Private payoff, danh tính chủ và chi phí tiền chưa được ước lượng.

Tất cả cấu hình đạt mọi giới hạn selection được giữ để test. Nếu không có, ứng viên mất mát thấp nhất chỉ được test để đánh giá thất bại; grid và các cấu hình phát triển vẫn được giữ, không gắn nhãn “ensemble khả thi”. Calibration_Parameters và data/model_runs/*/*/RESULT.json chứa toàn bộ tham số và score, không chỉ cấu hình thắng.

Đã chạy 1,480 lượt selection, 160 lượt pilot độ chính xác và 13,133 lượt đánh giá cuối; đây là lượt dự báo cả chuỗi proposal của một fold, không tương đương 24 kỳ/lượt của V1. Pilot 10 seed khác final; n_final=max(50,ceil(10×(halfwidth_normalized/.1)²)). Target tương ứng .02 KS và .005 sai lệch tỷ lệ; hướng hiệu ứng không dùng để chọn n. Biên chấp nhận mô hình không đổi.

Nếu nhiều mẫu hình xung đột, không gộp mức mất mát tốt thành pass: mọi MH riêng và type đủ dữ liệu phải đạt. Tham số không nhận diện được bằng dữ liệu biểu quyết được tách sang bounds/sensitivity thay vì gán giá trị thực chứng giả.

