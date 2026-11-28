# Capping: trần theo ví trên Total VP

## Các thiết kế khác nhau

| Thiết kế | Công thức/đơn vị | Điều kiện và giới hạn |
| --- | --- | --- |
| Trần tuyệt đối theo ví | min(w_ij,C), VP | Có thể tính từ Total VP cuối; dễ bị chia ví |
| Trần theo chủ thể | min(Σ_i thuộc chủ w_ij,C) | Cần nhóm cùng chủ xác minh hoặc khai báo tổng hợp |
| Trần theo tỷ lệ tổng quyền chốt trước | C_j=αE_j, VP | E_j phải có định nghĩa, snapshot và nguồn đầy đủ trước biểu quyết |
| Trần theo phân bố phát triển | C được fit trên development | Phải giữ kỳ phát triển và đánh giá tách biệt |
| Trần theo phân bố chính proposal | C_j=g(phiếu j) | Chỉ mô tả hồi cứu nếu chưa biết trước |
| Trần trước/sau ủy quyền | Áp vào từng nguồn hoặc tổng người nhận | Hai cơ chế khác nhau, không được đồng nhất |

Tài liệu [Snapshot anti-whale](https://github.com/snapshot-labs/snapshot-docs/blob/1354a32a94cfa3b0613c2e8fc7e8c5725985fecf/user-guides/spaces/space-handbook/anti-whale.md) minh họa strategy gán điểm theo các ngưỡng số dư. Đó là ví dụ thiết kế hạn chế trọng số theo địa chỉ, không là bằng chứng min(Total VP,C) đã được Snapshot hay Decentraland triển khai. Công thức dưới đây là giả thuyết nghiên cứu riêng.

Không lấy tổng VP đã tham gia làm toàn quyền eligible. Với trần αE, sau loại phần vượt trần tổng được đếm có thể nhỏ hơn E; tỷ trọng thực tế của ví trên tổng đã cap vì thế không được bảo đảm ≤α.

## Biến thể chính

WALLET_ABSOLUTE_POST_AGGREGATION_NO_REDISTRIBUTION_V1:

$$
w_{ij}^{cap}=\min(w_{ij},C),\qquad C=100.000\ \mathrm{VP}.
$$

w_ij là Total VP cuối đã đối soát, gồm các thành phần scoring theo nguồn cũ. Không coi đó là số MANA và không thêm component hoặc delegation lần nữa. Trần áp sau tổng hợp tại ví nhận quyền, không riêng từng strategy.

Phần vượt trần e_ij=max(w_ij−C,0) không được tính điểm, không phân bổ lại và không chuyển cho No hoặc ví khác. Tổng VP nguồn vẫn tồn tại trong dữ liệu; tổng điểm được đếm giảm đúng Σ_i e_ij. C=0 làm mọi điểm bằng 0, được kiểm như trường hợp biên toán học, không phải chạy độ nhạy trên lịch sử.

## Cách chọn và thời điểm công bố

Chọn loại A: một hằng số giả định cố định. CONFIG.json được chốt và checksum trước lần chạy outcome Capping đầu tiên. Không fit development, không chọn từ phân vị của chính proposal, không thử nhiều mức để tối đa hóa số kết quả đổi. Giá trị 100.000 VP là mốc kiểm cơ chế dễ kiểm toán, chưa được hiệu chỉnh như ngưỡng tối ưu hoặc đại diện sở thích xã hội.

cap_determined và cap_source trong mỗi dòng kết quả ghi nguồn và thứ tự chốt tham số. Đây là công bố trước **lần tính phản thực tế**, không khẳng định DAO đã biết trần trước biểu quyết lịch sử. cap_preannounced_in_history=False. Không được gọi phép tính này là kiểm định ngoài mẫu của một trần đã học hoặc được ban hành trong quá khứ.

DESIGN_FREEZE.json lưu checksum cùng thời gian sửa CONFIG.json trong filesystem, được ghi lại từ bản đã chuẩn bị trước lần chạy Capping đầu tiên. cap_parameter_determined_at_utc và cap_parameter_time_basis xuất cùng từng dòng. Mốc này phục vụ kiểm toán quy trình nghiên cứu, không phải timestamp on-chain hoặc bằng chứng DAO từng công bố trần.

## Outcome và quyền

Cùng chính sách đa số nghiêm ngặt mới như QV về ngữ nghĩa: Yes>No, hòa/không phiếu/zero từ chối, không quorum. Chênh lệch so trong VP sau cap; không dùng ngưỡng thắng VP lịch sử dù cùng ký hiệu VP. Sự tương thích đơn vị là cần thiết nhưng không tự đủ để giữ cùng ý nghĩa ngưỡng. Các họ đặc biệt và Abstain giữ chưa đánh giá theo đúng bộ lọc QV.

Trần không làm mất quyền sở hữu hoặc xóa source VP. Thay phiếu chỉ chuyển điểm cap giữa lựa chọn, count và VP snapshot không tăng. Trùng phiên bản/ví trong batch bị từ chối nguyên tử.

## Khi nào hạn chế và khi nào bị vượt qua

Trên tập địa chỉ cố định, VP thêm sau C không tăng điểm của ví đó: lợi ích biên về điểm bằng 0, còn dưới trần bằng 1 VP điểm/VP nguồn. Đây là đạo hàm của quy tắc, không suy tác tử sẽ mua hay từ bỏ mua quyền.

Nếu W được chia n ví, tổng điểm có thể đạt min(W,nC) thay vì min(W,C). Khi thiếu nhận dạng cùng chủ hoặc chi phí/ràng buộc chia quyền, trần theo ví không là trần theo người. Một ví nhận toàn 100 VP bị trần 60, nhưng cùng nguồn được định tuyến 60 và 40 cho hai người nhận có thể được đếm đủ 100. Các ví dụ chỉ là fixture nguồn quyền được khai báo trước snapshot; không thay quyền của snapshot đã chốt.
