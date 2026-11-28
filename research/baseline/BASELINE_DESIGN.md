# Thiết kế Baseline Decentraland DAO

Phạm vi: kiểm phiếu xác định và kiểm chứng quy tắc ứng viên; chuẩn bị đầu vào ABM. Không có chiến lược tấn công, phòng thủ, utility hoặc Monte Carlo. Chạy offline, chỉ ghi trong `baseline/`; không gọi lại mã enrichment.

## Các mức và mẫu số được chốt trước khi chạy

- **A:** cộng phiếu độc lập theo `(Snapshot ID, choice index)`, kể cả lựa chọn trùng nhãn. So sánh số phiếu, từng option và tổng với Snapshot; loại khỏi mức final nếu còn pending hoặc cửa sổ thời gian phiếu chưa hợp lệ. A kiểm phiếu từ VP quan sát, chưa tái tính số dư tại block; kiểm tra timestamp block được báo riêng và là điều kiện của B. Tính cả bộ lịch sử và `recent/`, giữ cohort riêng.
- **B:** A + metadata Governance lưu trong bản năm 2023, cấu hình choices/ngưỡng có nguồn, rule ứng viên được chọn theo ngày đóng, block hợp lệ, thời điểm đóng nằm trước lần lưu dữ liệu năm 2023 và có nhãn terminal để đối chiếu. **Không** yêu cầu outcome khớp, không loại trường hợp thao tác thủ công hoặc phụ thuộc ngân sách. Đây là mẫu số chính cho độ khớp Governance.
- **C:** đúng mẫu binding lịch sử do enrichment đánh dấu (dự kiến 1.006 ID). Giữ nhãn nguồn đã chọn theo kết quả; chỉ dùng mô tả/phân tích sâu, không lấy tỷ lệ khớp C làm độ chính xác tổng thể. Tính lại mọi kết quả C độc lập.

`scores_json`, nhãn chính thức và các kết quả tính trước đây không được truyền vào hàm kiểm phiếu hay hàm Governance. Scores chỉ vào bước so sánh tham chiếu; nhãn chỉ vào bước đánh giá. Rule không được chọn dựa trên kết quả khớp.

## Quy tắc và giới hạn bằng chứng

Chuyển nghĩa các phiên bản TypeScript đã lưu sang Python; không nhập lại hàm enrichment. Catalog ghi commit, checksum, phiên bản ngưỡng, cách xử lý invalid/abstain, tie, ánh xạ nhãn và nguồn của từng thành phần. Tái hiện việc trùng nhãn theo mã: bản cũ cộng các index vào cùng nhãn; bản dùng getVotingResults lấy score của index xuất hiện đầu. Không gộp nhãn ở tầng Snapshot A.

Các hàm tháng 3/2023 nhập `DEFAULT_CHOICES`, nhưng gói offline không chứa file định nghĩa hằng này. Bộ ứng viên trước đây dùng `[yes,no,abstain]`; Baseline giữ rõ giả định phụ thuộc đó, không coi là định nghĩa mã đã được xác minh. Báo cáo thêm mẫu B không phụ thuộc phiên bản thiếu định nghĩa hằng. Không sửa/xóa dữ liệu để lấp khoảng trống này. Hằng invalid có định nghĩa trong types.ts đã lưu; đồng nhất định nghĩa giữa các phiên bản vẫn là giới hạn lịch sử.

Phiên bản mã gần nhất không muộn hơn thời điểm đóng là **ứng viên**, không phải chứng cứ deployment. Python sẽ được đối chiếu với thực thi hàm TypeScript gốc trong môi trường Node offline, với stub thay I/O và cùng giả định hằng được công bố; parity không xác nhận production hoặc chứng minh hằng bị thiếu.

Các phép cộng dùng Decimal (độ chính xác 60 chữ số); so sánh tham chiếu dùng `abs(a-b) <= 1e-6 + 1e-9*abs(b)`. So sánh thắng/thua và ngưỡng không dùng dung sai để biến hòa thành thắng. Total VP của phiếu đã gồm ủy quyền; component chỉ để đối soát, không cộng thêm lên VP.

## Phân chia thời gian cố định

Theo **thời điểm đóng** UTC, chốt trước chạy kết quả:

1. Giai đoạn xây dựng: đóng trước 01/01/2022.
2. Giai đoạn kiểm tra: năm 2022.
3. Đánh giá cuối lịch sử: từ 01/01/2023, với đề xuất đã đóng trong ảnh lưu cũ.
4. Bộ recent: kiểm chứng tally ngoài phạm vi rule lịch sử đã lưu; không tự gán rule năm 2023 cho 2026.

Đây là phân chia kiểm chứng hồi cứu của luật xác định. Dữ liệu từng được khảo sát trong các bước trước, nên không gọi tập cuối là tập hoàn toàn chưa từng xem. Không fit tham số vào nhãn của các giai đoạn kiểm tra/cuối. Ước lượng mô tả cho đầu vào hành vi sau này chỉ dùng giai đoạn xây dựng, kèm mẫu số và phạm vi quan sát.

## Phân loại sai lệch

Tách lỗi dữ liệu, lỗi chuyển nghĩa công thức (phát hiện bằng kiểm thử/parity), thiếu quy tắc/phụ thuộc, dấu vết quyết định quản trị ngoài tally và trường hợp chưa đủ bằng chứng. Trường passed_by/rejected_by hiện tại là bằng chứng ghi nhận, chưa tự chứng minh nguyên nhân hay thời gian điều chỉnh lịch sử. Ngân sách và giao dịch thực thi không được dùng để sửa outcome biểu quyết.

## Đầu vào tác tử

Ví là mã quan sát, không phải người. VP gắn từng đề xuất/snapshot. Danh sách người đã bỏ phiếu và đặc trưng cuối kỳ là dữ liệu replay/mô tả, không phải thông tin mà tác tử biết trước. Không tạo ví không tham gia hoặc turnout toàn DAO. Lịch sử trước phiếu dùng timestamp nhỏ hơn nghiêm ngặt, loại mọi phiếu cùng giây; chỉ là lịch sử bản phiếu còn được lưu, chưa có mọi phiên bản bị thay thế.
