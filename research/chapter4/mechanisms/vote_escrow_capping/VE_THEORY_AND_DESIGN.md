# Vote-Escrow: cơ sở và biến thể được triển khai

## Nguồn kỹ thuật và giới hạn kế thừa

Curve yêu cầu khóa CRV để có veCRV, quyền không chuyển nhượng và giảm tuyến tính theo thời gian còn lại. Tài liệu mô tả giới hạn bốn năm cùng các thao tác tạo khóa, tăng lượng, gia hạn và rút sau hết hạn; triển khai làm tròn thời điểm kết thúc theo tuần. [Tài liệu kỹ thuật Curve](https://curve.readthedocs.io/dao-vecrv.html).

[Knowledge Hub của Curve](https://docs.curve.finance/user/vecrv/what-is-vecrv) xác nhận quan hệ giữa lượng CRV, thời gian còn lại và quyền veCRV. [Mã VotingEscrow](https://github.com/curvefi/curve-dao-contracts/blob/master/contracts/VotingEscrow.vy) đã được lưu tại sources/ cùng commit và SHA256 trong SOURCE_MANIFEST.json để kiểm tra checkpoint và trạng thái khóa. Nguồn này không xác nhận Decentraland sử dụng veCRV hoặc một hợp đồng tương đương.

Biến thể nghiên cứu duy nhất là MANA_ONLY_LINEAR_REMAINING_TIME_FROZEN_SNAPSHOT_V1. Nó dùng MANA tổng hợp trên network 1, không nhận CRV, LAND, ESTATE, NAME, WEARABLE, RENTAL hoặc Total VP lịch sử làm tài sản khóa. Không có hợp đồng production được chỉ định. Max lock 31.536.000 giây và min lock 86.400 giây là **giả định riêng của nghiên cứu**, không lấy giới hạn bốn năm hay làm tròn tuần của Curve.

Đây không phải bản tái tạo byte chính xác hợp đồng Curve. Mô hình dùng hữu tỷ cho quyền, không mô phỏng làm tròn số nguyên Vyper, checkpoint theo tuần, gas, điều kiện smart-wallet hoặc ngoại suy timestamp từ block. Snapshot 42 trong fixture là ID giả định, không là chứng cứ trạng thái blockchain.

## Biến trạng thái

| Biến | Đơn vị và miền | Nguồn |
| --- | --- | --- |
| liquid | MANA, hữu tỷ không âm | Tài sản tổng hợp khai báo |
| locked, L_i | MANA, hữu tỷ không âm | Sau hành động khóa được kiểm khả thi |
| start | UTC giây nguyên | Thời điểm CREATE đã xảy ra |
| end, T_i | UTC giây nguyên | CREATE hoặc EXTEND đã xảy ra |
| max_seconds, T_max | Giây nguyên dương, 31.536.000 | Giả định cố định |
| min_seconds | Giây nguyên dương, 86.400 | Giả định thời lượng khi tạo khóa |
| position_id | ID duy nhất khi CREATE | Provenance tổng hợp |
| controller | Nhãn chủ thể điều khiển tài sản | Giả định rõ, không danh tính thực |
| asset/network | MANA / 1 | Phạm vi duy nhất phiên bản này |
| quyền snapshot | VE_MANA_POINT, không âm | Công thức trên khóa đủ điều kiện tại snapshot |

Mỗi ví có tối đa một vị thế chưa rút. Tài sản liquid+locked được bảo toàn theo ví; không có vay, đúc token, lợi tức hoặc dòng tiền tự sinh. Số lượng đã khóa vẫn thuộc tài sản bị hạn chế sử dụng, không tự trở thành khoản mất toàn bộ.

## Công thức và đơn vị

$$
w_i^{ve}(t_s)=\kappa L_i(t_s)
\frac{\max(T_i(t_s)-t_s,0)}{T_{\max}},
\quad \kappa=1\ \mathrm{VE\_MANA\_POINT/MANA}.
$$

Chỉ lịch sử trạng thái đến t_s được đọc. Tỷ lệ thời gian không có đơn vị; kết quả là điểm VE_MANA_POINT. Không cộng MANA với VP hoặc điểm QV. Không giữ lại các nguồn VP khác rồi cộng tùy ý vào điểm khóa.

Để so sánh tổng hợp, nguồn tài sản ban đầu là 100 và 80 MANA. Đối chứng tuyến tính được khai báo riêng 1 reference VP/MANA; đây không là phép suy ngược token từ VP lịch sử. Chưa có dữ liệu để gắn cùng ánh xạ vào toàn Decentraland.

## Hành động và thời gian

CREATE yêu cầu chủ điều khiển được khai báo, đủ MANA liquid, không có khóa chưa rút, lượng dương và thời lượng trong min/max. INCREASE chỉ dùng tài sản liquid đủ, khóa còn hiệu lực và không tự gia hạn. EXTEND chỉ tăng thời điểm end của khóa còn hiệu lực, không quá thời điểm hành động cộng T_max. WITHDRAW chỉ cho phép khi time≥end và trả toàn principal về liquid. Khóa đã hết hạn nhưng chưa rút vẫn giữ tài sản trong escrow, dù quyền bằng 0.

Ủy quyền và chuyển nhượng quyền khóa bị tắt tường minh; DELEGATE/TRANSFER bị từ chối. Không có cổng nhận dạng người thật. Actor chỉ được dùng tài sản của ví theo bảng controllers tổng hợp.

freeze tạo bản trạng thái bất biến với snapshot ID, network, block và thời gian. Khóa mới, tăng lượng hoặc gia hạn sau snapshot không đổi quyền của đề xuất đã chốt, dù đã có sự kiện đó trong ledger toàn kịch bản. Khi lấy một snapshot mới, quyền có thể giảm do thời gian hoặc tăng vì hành động đã xảy ra trước mốc mới. Quyền không tiếp tục giảm trong cùng cuộc biểu quyết đã đóng băng.

## Chi phí và hiệu lực ràng buộc

Min lock ngăn tạo khóa rồi rút ngay trong cùng giao dịch trong mô hình này; nó không bảo đảm mọi khóa còn ít nhất một ngày sau snapshot. Một khóa cũ có thể sắp hết hạn, khi đó điểm nhỏ nhưng dương. Khóa có thể hạn chế thanh khoản trực tiếp nhưng không tự ngăn hối lộ người đã khóa, thuê quyền kiểm soát, phối hợp hoặc rủi ro khác.

Hàm opportunity_cost_utility nhận tường minh lượng MANA, thời gian còn lại và hệ số utility/(MANA·giây), trả chi phí cơ hội bằng hữu tỷ. Hệ số thiếu không mặc định 0. Hàm là giao diện minh họa cho C_i trong mô hình lợi ích, không phải ước lượng chi phí lịch sử. Không trừ principal như chi phí mất vĩnh viễn, không ghi chi phí utility thành dòng tiền lần nữa. Kịch bản không có phí hoặc tối ưu hành vi khóa; các sự kiện được khai báo để kiểm cơ chế.
