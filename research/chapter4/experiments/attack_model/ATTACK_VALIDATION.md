# Kiểm chứng mô hình trước thí nghiệm

## Cổng kỹ thuật

Đã chạy chín kiểm tra cổng kỹ thuật trước triển khai model: import đúng các module, kiểm số học QV V2, sai kiểu sau warm cache, 50 đáp số căn, chạy cùng tiến trình, cap không phân bổ lại, không dùng ballot tương lai và VE không nhận gia hạn tương lai. TECHNICAL_GATE.json ghi PASSED và hash bản vá.

Bản vá QV giữ công thức và output cũ, không ghi đè helper hoặc tệp 4.2. Kiểm riêng tiến trình cho mã mới xác nhận kết quả không phụ thuộc thứ tự xen kẽ nhiều scenario. Không coi việc chỉ chạy các bộ cũ riêng tiến trình là đã kiểm lỗi cache trong model mới.

## Bộ fixture cố định

Đã chạy 22 cấu hình nhỏ có đáp số định trước. Sổ đếm gồm 4 không khả thi, 2 chưa sẵn sàng, 16 khả thi, trong đó 1 attacker tự chọn không làm và 15 có thực hiện. Trong 15 có 10 đáp số thành công mục tiêu và 5 thất bại. Những số này kiểm nhánh phần mềm, không là xác suất hoặc hiệu năng phòng thủ.

| Tình huống | Đáp số kiểm |
| --- | --- |
| Ngân sách 2, nghĩa vụ bảo chứng 3 | Không khả thi |
| Người nhận từ chối | Không chi eta, hoàn escrow 3 |
| Người nhận chuyển nhưng đối lập vẫn lớn | Vẫn trả 3, outcome thất bại |
| Chuyển 6 VP từ No sang Yes | [3,10] → [9,4], source/count không tăng |
| Sau end hoặc quyền xuất hiện sau snapshot | Không thực hiện |
| Hai context chung principal | Ngân sách không nhân đôi |
| Hai phí vượt ngân sách chung | Hủy mọi spender của principal, không ưu tiên thứ tự |
| Một bên nhận, một bên từ chối | Khóa 4, trả 3, hoàn 1 |
| Vốn nguồn 100 chia 4×25, đối lập 144 | TW không đổi kết quả; QV/Capping đổi theo đáp số |
| Flash trực tiếp đã trả, state chốt không đổi | Không tạo VP mới |
| Thiếu điều khoản vay kéo dài hoặc ngân sách | NOT_READY |
| VE có sự kiện sau snapshot | Không tính vào quyền cũ |

Một kiểm oracle riêng đối chiếu no-attack với tally tay và govern cũ cho trường hợp nhị phân tương thích, không dùng output có tấn công làm baseline. Cùng dữ liệu/seed cho cùng kết quả; hiện không gọi RNG.

## Hồi quy và tái lập

VERIFICATION.json và chín tệp *_TEST_LOG.txt ghi số bài thực tế. Sau hoàn thiện model có 50 bài mới, gồm chín bài cổng kỹ thuật và 41 bài model/metrics; cùng 287 bài cũ tạo **337 bài**. Không sửa bài hoặc module cũ. Các bộ cũ chạy tiến trình độc lập để giữ môi trường cache của chúng; model V2 còn được chạy lặp/xen kẽ trong cùng tiến trình.

Hai lượt xuất tám tệp kết quả giống byte, và mỗi lượt còn tự chạy danh sách fixture hai lần trong một tiến trình. Toàn bộ 1.552 tệp cũ giữ checksum. Có kiểm bảo toàn tiền toàn hệ thống, principal budget, source VP khi chia, view không có final outcome/peer actions và mẫu số metric.

Đây là kiểm định phần mềm/đại số trên dữ liệu tổng hợp. Chưa fit hoặc kiểm định người dùng Decentraland, chưa chạy 943 proposal như tấn công, chưa sinh giao dịch blockchain và chưa chạy Monte Carlo.
