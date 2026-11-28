# Sổ giả định đã khóa trước chạy

Mọi hàng dưới mang nhãn SYNTHETIC_ASSUMPTION. Nguồn đầy đủ, tham số, lý do và phụ thuộc nằm trong MC_EXPERIMENT_CONTRACT.json; DESIGN_FREEZE.json ghi thời điểm khóa và SHA256. Không có hàng nào là ước lượng thực nghiệm Decentraland.

| Tham số | Đơn vị | Phân phối/miền | Lý do kiểm quy trình |
| --- | --- | --- | --- |
| Family MAIN | Loại | Đều trên SWITCH, BRIBE_E, MOBILIZE, SPLIT | Bao phủ bốn đường |
| Family VE | Loại | Đều trên ba họ đầu | Không ép SPLIT VE chưa hỗ trợ |
| Source VP nền MAIN | VP | Đều nguyên 10.000–300.000 | Hữu hạn, có thể ràng buộc cap |
| Asset balance VE | MANA | Đều nguyên 10–100 | Nhóm tài sản riêng |
| Giá trị quản trị từng state | chi_i | Đều nguyên −6…6 | Sở thích khác nhau |
| Lợi ích target của attacker | chi_A | Đều trên 0,5,10,20,40 | Có thể có/từ chối động cơ |
| Epsilon | chi_i | Đều trên 0,1,2 | Kiểm biên quyết định |
| Ngân sách attacker | TEST_COIN | Đều trên 0,2,4,8,16,32 | Có thiếu và đủ vốn đỉnh |
| Ngân sách principal khác | TEST_COIN | Đều trên 0,1,3,8 | Kiểm vốn trả phí |
| Offer mỗi target | TEST_COIN | Đều trên 1,3,6 | Không tối ưu giá |
| Phí thiết lập/phí action | TEST_COIN | Mỗi loại đều trên 0,1 | Không ngầm phí thiếu bằng 0 |
| Resource/risk/opportunity/capital cost | chi_i | Mỗi loại đều trên 0,1 | Hạch toán các khoản khác nhau |
| Belief attacker KEEP | Xác suất Yes | Đều trên 0;0,25;0,5 | Kỳ vọng trước hành động |
| Belief attacker ACT | Xác suất Yes | Đều trên 0,5;0,75;1 | Có thể lạc quan nhưng không lấy outcome |
| Belief voter KEEP/ACT | Xác suất Yes | Mỗi loại đều trên 0;0,5;1 | Phản ứng theo utility, không tỷ lệ nhận hối lộ |
| Expected payment/liability | Tỷ phần | Đều trên 0;0,5;1 | Kỳ vọng của attacker, không thay collateral |
| Initial Yes | Boolean | Bernoulli 0,5 | Kế hoạch vote nền |
| Quyền GRANTED / can replace | Boolean | Mỗi loại Bernoulli 0,9 | Tình huống quyền/thay phiếu |
| Hành động trễ | Boolean | Bernoulli 0,05 | Kiểm deadline |
| Shared controller | Boolean | Bernoulli 0,25 | Không nhân ngân sách theo ví |
| Delay quyết định | Giây | Đều trên 1,2,3 | Không nhận offer cùng giây |
| Fraction khóa MANA | Tỷ phần | Đều trên 0,5;1 | Khóa có giới hạn nguồn |
| Remaining/Tmax ban đầu | Tỷ phần | Đều trên 0,25;0,5;1 | Kiểm quyền theo thời gian |
| Gia hạn tương lai khi end chưa max | Boolean | Bernoulli 0,25 | Không đổi snapshot cũ |

Các thông số cố định gồm master seed 4302026, bốn ví nền, ba alias SPLIT, cap 100.000 VP, λ_i=1 chi_i/TEST_COIN, snapshot giả định epoch 1700000000, block giả 42, network 1, chính sách majority chung và target ACCEPTED. Chi_i vẫn là utility cá nhân, không là tiền hoặc thước đo phúc lợi cộng giữa người.

## Quan hệ phụ thuộc được công bố

Một controller có một budget và profile dù có nhiều ví. Ví thứ ba có thể chung controller với ví thứ hai. Số principal vì vậy ảnh hưởng số lần lấy profile trong world, không phải các bản sao ngân sách.

Quyền DENIED làm baseline choice=None. MOBILIZE đặt target chưa bỏ phiếu; SPLIT buộc source và alias cùng attacker, source Yes và GRANTED, alias 0 trước phân bổ, tất cả trước snapshot. Xác suất 0,9 cho quyền không áp như rút độc lập lại vào các trường bắt buộc của SPLIT.

Lượng khóa VE phụ thuộc MANA balance, end phụ thuộc remaining fraction; reference VP khớp lượng tài sản thụ hưởng theo mapping đã khai báo. Expected payment phụ thuộc tổng offer nhưng bảo chứng luôn tổng nghĩa vụ tối đa.

Những cost utility 0/1 là proxy phẳng cho lượt thực hiện, không phải lãi vay, báo giá hay mất thanh khoản được tính từ thị trường. Chúng chưa liên kết định lượng với thời lượng escrow hoặc nguồn tài trợ; không suy rằng HELD_LOAN đã được mô hình hóa. Không ghi cùng phí TEST_COIN thêm lần nữa vào các cost utility.

Beliefs ngoại sinh và rho giữ người ngoài ở baseline. Chưa có cập nhật beliefs theo cơ chế hoặc cân bằng chiến lược; việc giữ chúng giữa TW/QV/CAP là đối chứng có điều kiện, không là mô hình người thật thích nghi đầy đủ.
