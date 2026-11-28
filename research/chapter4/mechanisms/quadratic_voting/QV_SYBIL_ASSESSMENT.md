# Chia ví và giới hạn danh tính

Ví, chủ thể kiểm soát, tác tử mô phỏng và nguồn quyền hợp lệ là các đối tượng khác nhau. 6.004 ví trong mẫu là các địa chỉ từng bỏ phiếu; chưa có bằng chứng cho 6.004 người độc lập.

Với a,b>0, (sqrt(a)+sqrt(b))²=a+b+2sqrt(ab)>a+b, nên sqrt(a)+sqrt(b)>sqrt(a+b). Với W chia đều n ví, tổng điểm sqrt(nW/u), lớn hơn sqrt(W/u) khi n>1. Nếu n không bị ràng buộc và mỗi phần VP được phép dương tùy nhỏ, điểm theo lý thuyết còn tăng không bị chặn. Đây là hạn chế thiết kế, chưa là mô tả khả năng chia quyền trong production.

Phép kiểm nhỏ cố định sau được thực thi trong test_split_fixed_vp_changes_outcome_hand_oracle và ghi SYBIL_FIXTURE.json:

| Trường hợp tổng hợp | VP chủ thể | Điểm chủ thể | VP đối lập | Điểm đối lập | Kết quả Yes |
| --- | ---: | ---: | ---: | ---: | --- |
| Một ví | 100 | 10 | 144 | 12 | REJECTED |
| Bốn ví, mỗi ví 25 VP | 100 | 20 | 144 | 12 | ACCEPTED |

Tổng VP toàn đề xuất vẫn 244; không cộng tiền hay delegation. Ví dụ phân phối VP nguồn trước snapshot như một giả định tổng hợp, không chia phiếu sau snapshot để tự tạo quyền. Tham gia, chi phí vận hành ví và điều kiện scoring thực tế không được mô hình hóa. Không tối ưu số ví hoặc chiến lược tấn công.

Một chủ thể điều khiển bốn ví chỉ là khai báo của fixture; không có gán chủ thật cho ví lịch sử. Không thêm cổng danh tính giả, không tuyên bố chống Sybil. Cơ chế căn VP có thể làm giảm tập trung điểm ở tập ví cố định nhưng khuyến khích tách địa chỉ khi thiếu giới hạn danh tính. Giảm Gini vì thế không đủ để kết luận an toàn hoặc công bằng hơn.
