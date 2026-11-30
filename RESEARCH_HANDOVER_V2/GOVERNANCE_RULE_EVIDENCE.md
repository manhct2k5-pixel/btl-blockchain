# Bằng chứng quy tắc quản trị

Tiêu chí A/B/C/D được lưu trong protocol trước replay. A cần bằng chứng thực thi production và cấu hình tại thời điểm tương ứng hoặc tham số hợp đồng tại block; commit, CI build và việc kết quả khớp không đủ. B cần mốc xác nhận triển khai chính thức, mã tương thích và threshold theo từng đề xuất; bản mirror API không được tính như nguồn độc lập thứ hai. C chỉ đủ một phần, D thiếu/mâu thuẫn.

Registry có **0 đề xuất A và 133 đề xuất B đủ QC1**. B được báo riêng, không thay thế A. Committee report #16 là bằng chứng rollout đã hoàn tất trước ngày báo cáo; ngày thông qua 20/12/2021 không được dùng như ngày áp dụng. Chủ đề POI 24018 phân biệt thông qua tháng 3/2025 và xác nhận triển khai tháng 4/2025. Phạm vi sử dụng mốc bảo thủ nằm trong GOVERNANCE_RULE_REGISTRY.csv; không lùi mốc để tăng mẫu.

|   year | type       |   proposals |
|-------:|:-----------|------------:|
|   2022 | draft      |          27 |
|   2022 | governance |          28 |
|   2023 | draft      |          10 |
|   2023 | governance |           4 |
|   2025 | poi        |          55 |
|   2026 | poi        |           9 |

Poll bị tách riêng: điều kiện thăng cấp có thể khác kết quả thắng phiếu, nên không áp máy móc M0 Yes>No cho mọi poll. B chỉ gồm choices nhị phân được hỗ trợ và threshold khớp registry, không lọc theo trạng thái khớp. Pure_Vote_Status_Separation tách manual, trạng thái hành chính, budget và thực thi; receipt thực thi chưa xác minh.

Git --all có commit ngày 25/11/2025 về Yes/No/Invalid, nhưng commit nằm trên nhánh chưa nhập master. Không được gọi đây là quy tắc production đã đổi hoặc khẳng định V1 bỏ sót lịch sử master. Branch_Provenance_Audit ghi ancestry và so sánh với bộ commit V1; ghi chú ban đầu được sửa minh bạch, không thay phân loại B. Các trạng thái deployment bị GitHub giới hạn tốc độ 403/429; quá trình truy vấn đã dừng, không suy cấu hình production từ release hoặc SHA. Log lỗi vẫn giữ.

Aragon 2020: đã thu 10 địa chỉ ứng dụng từ commit 5931210 ngày 27/11/2020; không dùng các địa chỉ như bằng chứng có đủ phiếu. PublicNode trả pruned-history/archive-token requirement, RPC khác chưa truy xuất được; legacy subgraph không phục hồi danh sách phiếu. Không gọi thiếu 2020 là không có hoạt động DAO.


## Khác biệt làm tròn ngưỡng trong mã nguồn

Helper production hiện dùng Math.round(VP thắng) trước so ngưỡng; QC1 đề bài dùng tổng hữu tỷ không làm tròn. Registry đã bổ sung mô tả chính xác, giữ nguyên phân loại và mốc thời gian; bản registry/lock ban đầu được lưu riêng. Bản sửa ngữ nghĩa không dựa vào khớp nhãn. Kiểm tra trực tiếp: 0 khác biệt outcome trên 133 đề xuất B và 0 khác biệt trên 246,762 dự báo POI đã kiểm tra. Counterfactual rút ví và các biên tiềm năng được ghi trong ROUNDING_AUDIT.json. Nghiệm critical/QC1 vẫn là cơ chế exact theo đề bài, không được gọi là breakpoint của mã production đã làm tròn trong mọi trường hợp.

