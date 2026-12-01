# Hiệu chỉnh và kiểm định hành vi

V2 MH1–MH7 được giữ nguyên tại V2_MH_REFERENCE.csv; không tuyên bố sửa thành công M0 cũ bằng đổi nhiệm vụ. V3 giảm gánh nặng cấu trúc bằng quần thể ví quan sát và VP quá khứ, đồng thời kiểm tra dự báo ngoài thời gian trên kết quả chưa đưa vào đầu vào.

|   year | patterns_pass   |   selection_AB |   test_AB | verified_support   | eligible   | QC1_response_identified   |
|-------:|:----------------|---------------:|----------:|:-------------------|:-----------|:--------------------------|
|   2023 | False           |             55 |        14 | False              | False      | False                     |
|   2024 | False           |             14 |         0 | False              | False      | False                     |
|   2025 | False           |              0 |        55 | False              | False      | False                     |
|   2026 | False           |             55 |         9 | False              | False      | False                     |

Mỗi testyear dùng năm trước selection, train các proposal đã đóng trước selection. Bốn scale ×5 seed development, sau khóa tham số chạy50 seed test. Tổng80sequence hiệu chỉnh và200sequence validation. Đây là tái phân tích thời gian trên dữ liệu V1/V2 đã được xem, không holdout hoàn toàn độc lập. Không dùng kết quả test để chọn lại scale.

MH1/2/4 dùng KS của tổngVP/Nakamoto/sốví; MH3/5/6 dùng sai lệch tỷ lệ majoritywallet/pass/withdrawal. MH7 áp dụng lại cho type đủ30 proposal ởdevelopment và đích, thiếu hỗ trợ ghi không đạt/không xác định. Gate cần tất cả pattern và hỗ trợ A/B trong cả selection và test. TEMPORAL_VALIDATION_V3 lưu meanerror và CI MonteCarlo; không gộp tất cả thành một điểm rồi gọi pass.

Chưa có cấu hình đủ gate L3. Nhiều mẫu hình VP/tỷ lệ pass/pivotality sai lệch, đặc biệt năm2026 chỉ24 proposal đủ điều kiện nhị phân. Tăngseed không giải quyết thiếu proposal hoặc sai lệch cấu trúc. Mô hình chưa quan sát tất cả ví đủquyền, VP có thể thay đổi từ lần cuối, entry/exit ví chưa được dự báo đầy đủ. Riskset bị điều kiện hóa, không gọi là tỷ lệ tham gia toàn DAO.

Cải cách POI có42/58 quan sát và gate chưa đạt. Benchmark frozenmean, OLS và V2B/C trên cùng pre riskset được công bố, không chỉ công bố mô hình thuận lợi. Phương trình B/C được tái thực hiện cho exercise đóng băng; không phải so trực tiếp với kết quả V2 task khác. Hệ số phản ứng với T và alpha chưa có nhận diện thực nghiệm.

P5 chỉ là mô phỏng giả định; số lượt xác nhậnQC1 mới=0. Không dùng việc khớp tổngVP được đưa vào điều kiện scenario để chứng minh năng lực dự báoVP.
