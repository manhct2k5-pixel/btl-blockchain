# Miền alpha và mức kết luận

Định nghĩa R=1-pivotalQC1/pivotalM0, L=normal pass M0-normal pass QC1. F={alpha:R>=.20,L<=.05 ở mọi theta đãđịnh}. Hàm mục tiêu tối đa hóa min_theta R, ràng buộc L; nếu tương đương ưu tiên loss nhỏ hơn rồi alpha lớn hơn.

**Historical proxy, mẫuB gộp.** Dùngpass toàn mẫu thay normal pass chỉ trong phân tíchđạidiện. Phân hoạch tất cả nghiệm tới hạn chính xác cho thấy không có khoảngpooled đạt cảR>=.2vàL<=.05. Đây là no_feasible_alpha cho hai proxy trên census133 proposal, không là chứng minh không có chính sách khả thi choDAO.

**Theo loại.** POI có miềnproxy dướiđây; đầu trái đóng, đầu phải mở. Có64 proposal, baselinepivotal4; khoảngnày còn3pivotal,56pass, R=.25,L=1/64. Mẫu quá nhỏ cho kếtluận xác nhận độ bền; chưa kiểm định normalH2. Draft/governance không có miềnproxy cùng tiêu chí trong mẫuB; Grant chưa có mẫuB tươngứng.

| type   | left                                               | right                                             |   left_decimal |   right_decimal |   n |    R |        L |
|:-------|:---------------------------------------------------|:--------------------------------------------------|---------------:|----------------:|----:|-----:|---------:|
| poi    | 499999803332077951815877/1000000000000000000000000 | 492804445929814071547437/500000000000000000000000 |            0.5 |        0.985609 |  64 | 0.25 | 0.015625 |

**Conditional ABM.** ROBUST_SCENARIO_REGIONS lấy minR/maxL trên7response×9ô; chỉ khả thi trên lưới6 alpha nếu mọiôR định nghĩa. Ôcóbaseline0 không được chia0 hoặc gọi đạtH1. H2 vẫnproxy, gate hành vi thấtbại, không nângthành kết quả xác nhận.

**Validated policy.** insufficient_evidence. Chưa có mô hình đạt toàn gate và phản ứng QC1 đã xác minh; chưa cónormal-label; cấp A=0. Không thay kếtluận này thành no_feasible_alpha vì dữ liệu cần thiết chưa có. Không xuất mộtalpha tối ưu cho DAO. Pareto_frontier lưu điểm/miền không bị trội trên cùng mẫu, không so nhữngtype khác mẫu như cùng một chính sách.
