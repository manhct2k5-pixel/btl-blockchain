# Thiết kế thực nghiệm

Hai chế độ: Historical Replay tất định trên phiếuB; Conditional ABM sinh lại tham gia/lựa chọn trong quần thể ví/VP điều kiện, phản ứng QC1 là giả định. Không trộn hai loại kết quả.

Mứcalpha:1,1/2,1/3,1/4,1/5,1/10. Concentration=hhi và participation=sốví thực tế chia tại phân vị 1/3,2/3;9ô có dữ liệu thực, không chuyển VP để tạo ô. SCENARIO_EMPIRICAL_CELLS lưu proposal/cell, correlation được xuất ởhìnhheatmap. Lưu ý đây là phân tầng mức tham gia đầu vào lịch sử, không là mức can thiệp ngẫu nhiên vào turnout. Kết quả các ô không nhận diện tác động nhân quả của thay đổi tập trung.

Thiết kế ban đầu2700 lượtô=6 alpha×9ô×50 seed cho mỗi cấu hình phản ứng. Có7 cấu hình phản ứng, gồm0và3 mức×2chiều. Pilot10 seed độc lập; mục tiêu halfwidthMC ghép cặp .02 cho chênhlệch tỷ lệ pass/pivotal. Pilot yêu cầu514 seed, cắt ở500theo protocol; đã chạy500 seed cuối. Không báo đạt precision nếu chạm cap mà chưa đạt target.

189000 lượtô cuối và3780 lượtô pilot. Mỗi lượtô tổng hợp nhiều proposal của cùng cell; không coi là số proposal DAO độc lập. Các filedata/scenario_*.csv.gz, EXPERIMENT_RUNS_V3 và EXPERIMENT_SUMMARY_V3 giữ mọi lượt, không chỉ cấu hình thắng. Cùngseed tạo cùng draws/trật tự trước khi áp cơ chế.

Không có normal-label quan sát. Tỷ lệ pass toàn mẫu được ghi proxy. H2 normal và dođó H3 chính sách chưa kiểm định được. Tất cả lượt là hypothetical, không confirmatory do gate chưa đạt.
