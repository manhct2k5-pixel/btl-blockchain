# So sánh trong phạm vi tương thích

## Quan sát lịch sử cố định

Tập chung gồm 943 proposal qua bộ lọc QV, không chọn theo thuận lợi của cơ chế. Cùng phiếu, VP nguồn, choices và mốc snapshot; cùng ngữ nghĩa đa số nghiêm ngặt không quorum. Đơn vị mỗi cơ chế được giữ riêng, không chuẩn hóa tổng điểm về tổng VP để ép tương thích ngưỡng.

| Cơ chế | Đơn vị điểm | ACCEPTED | REJECTED | Khác Token-Weighted theo cùng chính sách |
| --- | --- | ---: | ---: | ---: |
| Token-Weighted | VP | 520 | 423 | 0 |
| QV giới hạn | SQRT_CREDIT_POINT | 535 | 408 | 37 |
| Capping 100.000 VP/ví | VP được đếm sau cap | 534 | 409 | 40 |
| Vote-Escrow lịch sử | VE_MANA_POINT | Chưa đánh giá | Chưa đánh giá | Thiếu dữ liệu khóa |

So giữa QV và Capping có 23 outcome khác nhau. Số ACCEPTED cao không định nghĩa cơ chế tốt hơn: thiếu đánh giá giá trị đề xuất, động cơ tác tử và phản ứng tấn công. Số proposal đổi outcome không là số cuộc tấn công bị ngăn.

Outcome ứng viên lịch sử trên cùng tập gồm 378 ACCEPTED và 565 REJECTED. Nó được giữ riêng vì dùng quy tắc/ngưỡng khác. Không đọc bảng này như thay riêng trọng số từ Baseline lịch sử.

## Cùng nguồn tài sản tổng hợp cho bốn cơ chế

Mười hai fixture đều có cùng hai controllers giả định, 100 và 80 MANA, choices Yes/No và quy tắc quyết định chung. Ánh xạ đối chứng 1 reference VP/MANA là giả định nguồn lực trước cơ chế. Tài sản liquid+locked là quyền sở hữu tổng hợp được đếm một lần cho đối chứng tuyến tính; đây không phải gọi balanceOf của ví sau khi token đã chuyển vào escrow.

QV lấy căn reference VP. Capping dùng cùng trần 100.000 VP nên không ràng buộc các số 100/80. VE chỉ tính quyền tạo từ lượng khóa đủ điều kiện tại snapshot, không cộng lại điểm của phần liquid. So outcome là đối chứng tổng hợp có điều kiện, chưa là áp VE lên lịch sử.

| Fixture | Điểm VE Yes | Điểm VE No | Outcome VE |
| --- | ---: | ---: | --- |
| NO_LOCKS | 0 | 0 | REJECTED |
| LINEAR_INITIAL | 50 | 80 | REJECTED |
| LINEAR_QUARTER | 25 | 60 | REJECTED |
| LINEAR_HALF | 0 | 40 | REJECTED |
| ALL_EXPIRED | 0 | 0 | REJECTED |
| EXTEND_BEFORE_SNAPSHOT | 75 | 60 | ACCEPTED |
| EXTEND_AFTER_SNAPSHOT | 25 | 60 | REJECTED |
| INCREASE_BEFORE_SNAPSHOT | 75 | 60 | ACCEPTED |
| INCREASE_AFTER_SNAPSHOT | 37,5 | 60 | REJECTED |
| CREATE_AFTER_SNAPSHOT | 0 | 80 | REJECTED |
| WITHDRAW_EXPIRED | 0 | 0 | REJECTED |
| MAX_LOCK | 100 | 0 | ACCEPTED |

Cả ba đối chứng còn lại chấp nhận Yes trong 12 fixture này. VE có ba kết quả chấp nhận và chín từ chối. Đó là tập đáp số kiểm các nhánh cơ chế đã cố ý thiết kế, không phải mẫu ngẫu nhiên để ước lượng tỷ lệ từ chối hoặc hiệu quả phòng thủ.

## Phân bố, thông tin và hành vi

Gini/HHI không có đơn vị nhưng phải ghi đúng đại lượng và cùng tập ví. Các chỉ số raw, QV, cap lịch sử đo cùng quần thể retained trong từng proposal; chỉ số VE ở đây đo hai ví tổng hợp. Không gộp chúng thành xếp hạng công bằng toàn DAO. Tổng điểm VP, căn VP và VE_MANA_POINT không cùng thang giá trị.

Bộ phụ Capping giữ nguyên trace hành vi 4.1.2, không cấp điểm/outcome mới cho agents. Các hành động khóa VE được khai báo, kiểm khả thi và bảo toàn principal, chưa do tối ưu utility lựa chọn. Không có cơ sở nói bốn cơ chế đã được so dưới phản ứng chiến lược đầy đủ.

COMPARISON_CONTRACT.json tham chiếu hai hợp đồng cũ bằng SHA256 và giữ các trường cố định. Nó khai báo riêng chính sách chung, trần, đơn vị, nguồn tài sản tổng hợp, giới hạn VE lịch sử và quyền/danh tính chưa xác minh. Không sửa hợp đồng cũ.
