# DAO / LAB — UI 2.0

Giao diện Streamlit phục vụ người nghiên cứu: thiết lập giả định, thực thi mô hình, đọc đối chứng và xuất kết quả tái lập. Không thay đổi service, mô hình, dữ liệu hay kết quả nghiên cứu đã đóng gói.

## Thiết kế và luồng thao tác

- Thanh điều hướng xanh navy, nền ivory, panel trắng, hành động chính màu teal và nhãn bằng chứng màu amber. Typography hệ thống, không tải font hoặc ảnh ngoài.
- Tổng quan có ba đường vào rõ ràng: thiết lập, dữ liệu lịch sử và nhập cấu hình; ví dụ hướng dẫn chọn sẵn mẫu/seed/world nhưng không tự cấp grant hoặc thực thi.
- Cấu hình theo ba bước: thế giới nguồn, nguồn lực/điều kiện, kiểm tra và thực thi. Lịch sự kiện và utility ở phần nâng cao; JSON, grant và khóa snapshot có phần kiểm tra riêng.
- Khôi phục mẫu luôn khả dụng, kể cả sau đầu vào không hợp lệ. Giữ mẫu, seed và world; xóa kết quả cũ và gán tường minh mặc định cho nguồn lực, grant, quy tắc để widget đang hiển thị trên trình duyệt cũng đồng bộ sau rerun.
- Kết quả ưu tiên trạng thái, outcome nền/hành động và chi phí; biểu đồ theo lựa chọn xuất hiện trước bảng tỷ lệ. Chi tiết phản ứng, nguồn lực và manifest được mở khi cần.
- Dữ liệu lịch sử tìm theo tiêu đề hoặc Snapshot ID, chọn đề xuất bằng tên; tách quan sát, tính lại và phản thực tế. Các trường kiểm toán vẫn truy cập được.
- Nhập/xuất dùng nhãn theo nội dung và định dạng; cấu hình nguồn có thể tải lại để tái lập. Sáu định dạng tải xuống được giữ nguyên hợp đồng dữ liệu.
- Context strip hiển thị family, seed/world, nhóm nguồn quyền và trạng thái phiên. Trên màn hình hẹp strip chuyển sang hai cột; điều khiển dùng widget native có focus bàn phím.

## Ranh giới diễn giải

Grant SPLIT mặc định tắt, phải cấp tường minh. VE giữ nhóm MANA/lịch khóa riêng. QV được gọi đúng là căn bậc hai theo ví; capping theo ví không đồng nhất trần theo người. Tỷ lệ dùng mẫu số service cung cấp, giá trị chưa biết không thay bằng 0. Một world không được diễn giải thành rủi ro dân số; Type A/B và bất định của p* được giữ. Trạng thái kiểm chứng lấy từ fingerprint hiện tại, không tái sử dụng chứng nhận cũ cho giao diện mới.

## Khóa ổn định cho kiểm thử UI

`quick_config`, `quick_history`, `quick_import`, `quick_example`, `quick_demo`; `cfg_template`, `cfg_seed`, `cfg_replicate`, `cfg_grant`, `cfg_block`, `cfg_alias`, `cfg_information`, `cfg_mechanism`; `run_single`, `config_compare`, `reset_template`. Khóa ngân sách/trần theo mẫu và khóa tải xuống `download_<filename>` được giữ. Callback điều hướng thực sự đổi trang, callback khôi phục thực sự xóa đầu vào/kết quả liên quan.

## Kiểm tra trong triển khai

Biên dịch Python; 16 kiểm thử UI cũ; smoke bằng Streamlit AppTest cho ví dụ hướng dẫn, thực thi, khôi phục mẫu và điều hướng. Bộ kiểm chứng tổng thể, tính bất biến mô hình và bằng chứng trình duyệt do quy trình phát hành UI V2 thực hiện riêng.
