# Cải cách POI2025

Nguồn chính: https://forum.decentraland.org/t/24018.json . Raw response và SHA256 được lưu; POI_REFORM_POSTS.csv chứa ID, tác giả và thời điểm từng bài.

- Proposal thread:2025-03-12T01:58:37.364Z.
- Bot công bố PASSED:2025-03-26T01:58:01.818Z. Đây là thông báo trạng thái, không tự chứng minh thời điểm triển khai.
- Người duy trì chưa cam kết lịch hoàn thành:2025-03-31T16:30:26.199Z.
- Xác nhận triển khai trên Governance platform:2025-04-11T03:07:40.822Z.

Khoảng chuyển tiếp được chặn bởi hai mốc cuối, không gán thời điểm có hiệu lực chính xác bằng ngày thông báo. earliest_observed_500k trong logs/REFORM_GATE.json cho biết bản ghi metadata500k đầu tiên sau mốc dưới; dữ liệu trước2025 cũng có500k trong chế độ cũ, nên không lấy minimum toàn lịch sử để nhận diện cải cách2025. Metadata hiện tại có thể bị sửa hồi tố; không chứng minh thời điểm triển khai độc lập.

Trước:42 proposal trong365 ngày trước mốc dưới; sau:58trong365 ngày sau mốc trên, loại proposal giao cắt khoảng chuyển tiếp. Có7và8 tháng có quan sát. Không đủ12 tháng mỗi phía theo protocol để làm ITS. Mẫu trước còn có mứcT/thành phần thay đổi; không nhận diện tác động nhân quả.

PRE_POST_REFORM_DATA lưu số ví, tổngVP, HHI/Gini/Nakamoto/top1, pivotality, pass và thành phần ủy quyền đã ánh xạ. REFORM_MONTHLY và hình7 trình bày diễn biến. Nhóm đối chứng giữa các loại đề xuất chưa có cơ sở để giả định xu hướng song song; không tự dùng Grant làm control.

Mô hình đóng băng riskset, VP cuối và tham số trước cải cách; post chỉ đưa type,T,date vào dự báo. So sánh actualT và priorT dùng cùng seed. Hệ số phản ứng hành vi với T chưa nhận diện, đặt0 và ghi rõ. So với trung bình trước, OLS trước và phương trình B/C cũ trên cùng quần thể đóng băng. Không lấy cấu hình V2 thắng theo năm sau làm tham số pre-reform. BENCHMARK_COMPARISON và REFORM_BENCHMARK_TESTS công bố sai lệch cùng kiểm tra bootstrap tháng.

Gate cải cách chưa đạt. Cải cách T không trực tiếp xác nhận phản ứng với alpha hoặc QC1.
