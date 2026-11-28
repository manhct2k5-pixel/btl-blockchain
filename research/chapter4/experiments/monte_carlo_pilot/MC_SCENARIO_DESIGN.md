# Thế giới và phạm vi pilot

Mục tiêu là kiểm quy trình tạo world, thực thi, hạch toán và so sánh nhất quán ở Cấp A. Không hiệu chỉnh hành vi Decentraland hoặc ước lượng xác suất tấn công thực tế.

## Nhóm chung

Sinh 100 world với bốn ví nền và ba alias bổ sung nếu family=SPLIT. Mỗi world có proposal, registry VP, principal, ngân sách, giá trị trạng thái, beliefs, rights, kế hoạch vote nền, thông tin, attack plan và target. Số principal có thể nhỏ hơn số ví vì ví thứ ba có thể chung controller với ví thứ hai; alias SPLIT luôn thuộc attacker.

Mỗi world được clone cho TW, QV và Capping. Registry nguồn, principal budgets, preferences, beliefs, target và lịch ngoại sinh không đổi. Các cơ chế dùng cùng chính sách Yes>No, hòa/zero từ chối và không quorum. Capping cố định 100.000 VP/ví; QV giữ công thức căn V1 với bản vá số học V2.

Source VP sinh đều nguyên trong [10.000,300.000] cho mỗi ví nền. Đây là quyền tổng hợp hữu hạn, không là phân bố fit từ ví đã bỏ phiếu hoặc toàn eligible của Decentraland. Alias ban đầu có 0 VP. Registry nguồn tách với participating_source_vp: MOBILIZE có thể tăng VP tham gia nhưng không tạo quyền mới ngoài registry.

## Nhóm VE riêng

Sinh riêng 20 world MANA-first, mỗi ví nền có 10–100 MANA. Sổ khóa có amount, controller, thời gian tạo/end, network và snapshot đầy đủ. Reference VP được khai báo 1 VP/MANA để tương thích policy tổng hợp, không lấy token khóa bằng cách suy ngược từ Total VP lịch sử.

Thời gian tối đa một năm, tối thiểu một ngày là giả định 4.2.3. Lượng khóa bằng một nửa hoặc toàn tài sản, thời gian còn lại bằng một phần tư, một nửa hoặc toàn năm. Gia hạn sau snapshot được đưa vào để kiểm không nhìn tương lai.

VE không được ép vào tập VP tổng hợp chung; không có so sánh ghép cặp VE với ba cơ chế ở nhóm khác. SPLIT tài sản khóa chưa được triển khai nên không nằm trong menu VE. Nó không bị ghi thành thất bại VE.

## Family và phụ thuộc

Nhóm MAIN chọn đều SWITCH, BRIBE_E, MOBILIZE, SPLIT. Nhóm VE chọn đều ba họ đầu. Không chọn family sau khi biết outcome. MOBILIZE đặt target chưa vote nhưng quyền vẫn phải hợp lệ; SPLIT đặt source của attacker có choice Yes và quyền GRANTED trước snapshot, chia đều nguồn vào bốn ví cùng principal.

Những điều kiện trên là thiết kế có điều kiện theo family, không là kết luận hành vi. Quyền bị từ chối làm baseline ballot bằng None. Các world không khả thi vẫn được giữ, không rút lại để thay bằng world thuận lợi.

Target luôn ACCEPTED, target choice luôn Yes trong toàn pilot. Không dùng VP cận biên Chương 3 làm thông tin cho attacker. Beliefs không đọc kết quả của bất kỳ nhánh nào.

## Số lượng

Có 120 world ID duy nhất: MAIN_000…MAIN_099 và VE_000…VE_019. Nhóm chung có 100 bộ ba ghép cặp, tương đương 300 cặp so sánh cơ chế nếu xét cả ba cặp. Có 320 dòng world×mechanism; mỗi dòng lưu nhánh không hành động và nhánh chính sách tấn công. Đó là 640 đánh giá nhánh, không phải 640 world độc lập.

Chạy lại để kiểm byte hoặc đảo thứ tự cơ chế chỉ là tái lập cùng world, không cộng mẫu số độc lập. Không mở rộng lên 4.612 world hoặc chạy độ nhạy.
