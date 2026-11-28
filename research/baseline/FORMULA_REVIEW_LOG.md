# Nhật ký kiểm tra bản chuyển nghĩa quy tắc

Quy tắc được đối chiếu với mã TypeScript lưu cục bộ, không điều chỉnh theo nhãn Governance để làm tăng độ khớp.

Kiểm thử vi sai trên các ca biên của toàn bộ 20 phiên bản phát hiện 9 khác biệt ở ba commit trước 23/05/2021. Mã nguồn lúc đó ghi VP vào khóa chỉ số số học nhưng nhánh Boolean lại đọc khóa nhãn yes/no hoặc accept/reject. Bản chuyển nghĩa ban đầu đã dùng khóa nhãn nên vô tình sửa hành vi này. Baseline được đổi thành hai family early_index_bug_empty và early_index_bug để tái hiện nguyên trạng mã cũ, không sửa dữ liệu.

Không đề xuất nào trong mẫu đánh giá B dùng ba commit này: các lần đóng biểu quyết trong mẫu dùng phiên bản muộn hơn. Vì vậy chỉnh sửa trên được quyết định bởi source parity ở ca biên, không bởi kết quả khớp dữ liệu thực. Sau chỉnh sửa, kiểm tra vi sai 380/380 ca và 1.667/1.667 đề xuất B phải đạt; số thực tế ở SOURCE_PARITY.json và SYNTHETIC_PARITY.json.

Hai proposal lịch sử trùng nhãn đã được xử lý theo đúng phép ánh xạ của nguồn, thay vì loại khỏi hàm Governance chỉ vì trùng nhãn. Snapshot luôn cộng theo choice index riêng biệt. Trường DEFAULT_CHOICES thiếu định nghĩa trong gói offline vẫn được đánh dấu là giả định phụ thuộc, không được coi là đã giải quyết nhờ parity.
