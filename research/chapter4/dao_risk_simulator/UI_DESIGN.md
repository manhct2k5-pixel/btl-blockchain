# Thiết kế giao diện

Giao diện là bàn làm việc nghiên cứu bằng Streamlit, sử dụng sáu khu vực trên thanh điều hướng bên trái: Tổng quan, Dữ liệu DAO, Cấu hình & thực thi, So sánh cơ chế, Độ nhạy, Tái lập & xuất. Khu vực cấu hình và thực thi được đặt liền nhau để người sử dụng đọc trực tiếp giả định trước khi chạy.

Nền giấy sáng, chữ xanh đậm và điểm nhấn xanh lục tạo phân cấp ổn định khi trình chiếu. Nhãn màu hổ phách phân biệt kết quả tổng hợp Cấp A. Bảng và biểu đồ dùng đơn vị của từng cơ chế; không ghép điểm VE, VP và điểm căn bậc hai thành một thang chung. Giao diện dùng font cục bộ và không tải ảnh, font hay dữ liệu bên ngoài. Các nhãn, trợ giúp và cảnh báo đều bằng tiếng Việt.

Trang cấu hình tách nguồn lực với quyền thông tin. Grant SPLIT và quy tắc BLOCKED cần checkbox khai báo ngoại sinh riêng. Chọn chuỗi informed không tự cấp grant. Phần lịch sự kiện và chi phí utility có thể mở khi cần; JSON thực thi luôn có thể xem trước. Thay cấu hình xóa kết quả cũ thay vì giữ cache không phù hợp. Chỉ nút chạy mới thực thi mô hình.

Trang dữ liệu hiển thị các cờ lịch sử và phiên bản quy tắc trong bảng, có tìm kiếm và lọc trạng thái. Chi tiết tách lịch sử/phiếu quan sát, Baseline tính lại và phản thực tế. Không gọi địa chỉ quan sát là người hoặc attacker.

Trang kết quả có bảng tổng hợp, bảng world, biểu đồ hai nhánh outcome và phần mở rộng cho nguồn lực, phản ứng, quyết định và manifest. Trạng thái không khả thi, chưa đủ đặc tả, từ chối và đã thực hiện được phân biệt. Null được hiển thị là Không xác định; không đổi thành 0%.

Type A và Type B có nhãn và thao tác riêng. Type A tính hỗn hợp từ dữ liệu kiểm toán đã có; Type B thực thi một lưới giới hạn, không nội suy. Điểm giao 2,9056% luôn kèm giới hạn bootstrap. VE dùng nhóm dữ liệu khóa riêng.

Các nút tải cấu hình, world CSV, tổng hợp CSV, manifest, báo cáo và biểu đồ chỉ xuất dữ liệu từ service. Nạp JSON tạo cấu hình đang hoạt động riêng và cho phép chạy trực tiếp, không bị các giá trị mặc định của form ghi đè. Khi thiếu cấu hình hoặc kết quả, giao diện hiển thị lời giải thích; lỗi mô hình không có đầu ra thay thế giả. Bố cục Streamlit native và CSS media query hỗ trợ màn hình hẹp; bảng rộng có cuộn ngang.
