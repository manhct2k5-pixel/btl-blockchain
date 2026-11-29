# Thảo luận và giới hạn

Nghiên cứu cho thấy cần phân biệt ba điều: kiểm đúng tổng VP, phát lại một phiên bản mã, và xác minh quy tắc đã được triển khai tại thời điểm bỏ phiếu. API sống có thể phản ánh sửa trạng thái sau bỏ phiếu, grant budget và manual intervention; commit lịch sử không đủ chứng minh production deployment. Formal E1 được để trống thay vì lấy mẫu khớp kết quả làm chuẩn.

M0 không đạt kiểm định ngoài mẫu. Các số về 20%/5 điểm phần trăm chỉ kiểm trong thế giới giả định, không ước lượng thực chứng động cơ hay chi phí tấn công. Chủ sở hữu thật không quan sát được, nguồn VP không chỉ có token chuyển tự do, budget và utility chưa hiệu chỉnh; chia ví giả định trước snapshot không chứng minh mọi tài sản/ủy quyền thật đều chia được. Tập năm 2020 và hệ thống Aragon cũ chưa thu hồi. Lịch sử toàn bộ lần thay phiếu chưa có.

Sai lệch cấu trúc: chặn hầu hết proposal làm dominance giảm giả tạo; cutoff whale làm mẫu số 0; không có feasible opportunity làm success thấp vô nghĩa; wallet HHI/Nakamoto đẹp hơn do aliases; raw majority vẫn có thể do whale quyết định; paired path thích nghi có thể khác fixed-ballot theorem. Bảng normal_pass/paralysis/attempts/opportunities và owner metrics giữ lại các hiện tượng này. Không loại lượt bất lợi.

Bootstrap percentile và Bonferroni ở nhiều tầng bảo thủ, 50 seed không bảo đảm quyết định ở mọi ô; pilot precision chỉ dự báo CI thường. Không gán inconclusive thành meets. Chưa có xác nhận độc lập trên lưới α dày, chưa dự báo theo từng type/regime, chưa so welfare/chi phí thật. Các thất bại kiểm định và hạng mục chưa hoàn tất được công khai trong completion status.

Hướng tiếp: lấy lịch sử deployment/config/budget và bằng chứng overrides; phục hồi Aragon 2020; xây dữ liệu quyền không tham gia ở snapshot; hiệu chỉnh hành vi trên train mới và kiểm định holdout độc lập; thực nghiệm cơ chế cấp chủ hoặc chứng nhận Sybil với giả định nhận diện rõ ràng. Không khuyến nghị áp dụng trần ví vào DAO thật chỉ từ mô phỏng này.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
