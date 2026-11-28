# Chia ví, ủy quyền và quyền kiểm soát

## Capping

Trần đang xét là theo địa chỉ, không theo chủ thể đã xác minh. Với một nguồn W thuộc cùng chủ thể giả định, một ví được đếm min(W,C), còn chia n ví có thể được đếm tới min(W,nC). Không có dữ liệu để gán các địa chỉ thật thành người độc lập hoặc nhóm cùng chủ.

Fixture toán học: một bên có 100 VP, đối lập có hai ví mỗi ví 20 VP. Với C=30, một ví bên Yes chỉ được đếm 30 và thua 40. Chia cùng 100 VP thành bốn ví 25 VP tạo tổng 100 và thắng 40. Tổng source VP vẫn 140; không tối ưu số ví, không chi thêm tiền, không suy quyền có thể chuyển sau snapshot.

Fixture nguồn ủy quyền: s1=60 VP và s2=40 VP. Gán cả hai cho một ví tạo 100 trước cap, chỉ đếm 60 nếu C=60. Gán s1 và s2 cho hai ví tạo 60+40 sau cap. Trần do đó phụ thuộc nơi quyền được gom lại. Đây là kiểm hai cấu trúc quyền tổng hợp, không là phát lại delegation thực tế.

aggregate_delegated_sources yêu cầu mỗi source ID có đúng một người nhận. Thiếu nguồn hoặc thêm bản sao bị từ chối, tổng VP nguồn phải bằng nhau. Không xử lý chuỗi chuyển quyền hoặc chủ thể thật. Trên lịch sử, dùng Total VP cuối đã đối soát; không cộng lại strategy hoặc delegation. Giới hạn này không tự chứng nhận scoring production đã khử mọi đếm trùng toàn hệ thống.

## Vote-Escrow

Với cùng thời điểm kết thúc và cùng hệ số, quyền tuyến tính theo lượng khóa:

$$
\kappa(L_1+L_2)\frac{T-t_s}{T_{\max}}
=\kappa L_1\frac{T-t_s}{T_{\max}}
+\kappa L_2\frac{T-t_s}{T_{\max}}.
$$

Chia cùng lượng khóa qua ví không tăng tổng điểm trong điều kiện đó. Test 25+75 MANA cùng còn 75/100 thời gian cho tổng 75 điểm, bằng một vị thế 100 MANA. Điều kiện cùng thời hạn rất quan trọng; thay thời hạn là thay mức cam kết, không chỉ chia địa chỉ.

Một ví chỉ có một lock chưa rút, position_id duy nhất toàn bản snapshot, controller rõ và liquid+locked bảo toàn. Snapshot bất biến không nhận tăng lượng/gia hạn tương lai. Không có ủy quyền hoặc chuyển nhượng VE trong phiên bản này; các action đó bị từ chối. Vì vậy không có cộng một lock cho chủ sở hữu rồi thêm cùng quyền cho đại diện trong các kịch bản đã chạy.

Đây không chứng minh VE chống Sybil hoặc chống phối hợp. Một chủ có thể chia hoặc phối hợp nhiều vị thế, người đã khóa có thể có động cơ bán phiếu, quyền kiểm soát có thể có rủi ro ngoài mô hình. Min lock không là yêu cầu thời gian còn lại tối thiểu sau mỗi snapshot. Tài sản khóa cũ sắp hết hạn vẫn có quyền nhỏ dương, và proposal giữ nguyên quyền snapshot sau ngày hết hạn thực tế.

## Phạm vi danh tính

Blockchain wallet, controller, principal tài sản và tác tử mô phỏng không được đồng nhất. Alice/Bob là nhãn kịch bản; cùng controller ở nhiều ví chỉ xuất hiện trong test được khai báo. Không nhận dạng chủ thật từ 6.004 địa chỉ quan sát. Giảm Gini theo ví không chứng minh giảm quyền của liên minh hoặc rủi ro thao túng.
