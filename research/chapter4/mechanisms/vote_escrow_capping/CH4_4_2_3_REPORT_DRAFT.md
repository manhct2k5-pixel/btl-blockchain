# 4.2.3. Vote-Escrow và Capping

Mục này xây dựng hai cơ chế giả định nhằm kiểm tra cách thời gian cam kết tài sản và giới hạn trọng số theo ví làm thay đổi quyền biểu quyết được tính. Vote-Escrow gắn quyền với tài sản bị hạn chế sử dụng trong một khoảng thời gian. Capping chỉ đếm quyền của mỗi ví đến một trần đã định. Hai cơ chế giải quyết những khía cạnh khác nhau và không mặc nhiên chống được thao túng. Nghiên cứu không coi chúng là các cơ chế đã được Decentraland áp dụng trong lịch sử.

Vote-Escrow được thiết kế dựa trên nguyên lý quyền giảm theo thời gian còn lại của khóa, tham khảo [tài liệu kỹ thuật Curve](https://curve.readthedocs.io/dao-vecrv.html). Phiên bản nghiên cứu chỉ cho phép MANA giả định trên network 1, không khóa Total VP hỗn hợp hoặc các quyền từ LAND, ESTATE, NAME và nguồn khác. Thời lượng tối đa 31.536.000 giây và tối thiểu 86.400 giây được khai báo riêng, không kế thừa giới hạn bốn năm của Curve. Với L_i là MANA đã khóa hợp lệ, T_i là thời điểm hết hạn, t_s là thời gian snapshot và κ=1 điểm VE/MANA:

$$
w_i^{ve}(t_s)=\kappa L_i(t_s)
\frac{\max(T_i(t_s)-t_s,0)}{T_{\max}}.
$$

Tỷ lệ thời gian không có đơn vị, nên kết quả mang đơn vị VE_MANA_POINT. CREATE, INCREASE, EXTEND và WITHDRAW được triển khai với kiểm chủ điều khiển, nguồn tài sản và thời điểm. Việc khóa làm giảm tài sản liquid và tăng tài sản locked đúng cùng lượng; rút sau hết hạn trả principal. Không cho rút sớm, không đúc thêm tài sản và không tính principal bị khóa như khoản mất vĩnh viễn. Quyền được cố định tại snapshot của đề xuất; hành động xảy ra sau mốc đó không làm thay đổi ngược quyền đã chốt. Các snapshot mới có thể ghi nhận suy giảm, tăng lượng hoặc gia hạn đã xảy ra trước mốc mới.

Hồ sơ đã cung cấp không có chuỗi dữ liệu hợp đồng khóa, lượng khóa, gia hạn và rút đủ chứng cứ cho mô hình này. Vì vậy, Vote-Escrow không được tính từ VP lịch sử, tuổi ví hoặc thời gian bỏ phiếu. Nghiên cứu chỉ thực hiện 12 kịch bản tổng hợp với hai chủ thể giả định giữ 100 và 80 MANA. Trong ví dụ ban đầu, bên Yes khóa 100 MANA nửa năm, bên No khóa 80 MANA một năm, tạo 50 và 80 điểm. Sau một phần tư năm, điểm còn 25 và 60. Nếu bên Yes gia hạn trước snapshot, điểm tăng thành 75 so với 60; gia hạn sau snapshot vẫn giữ kết quả 25 so với 60 tại mốc cũ. Khi cả hai hết hạn, quyền bằng 0. Những số này là đáp số kiểm cơ chế, không là bằng chứng hành vi người dùng Decentraland.

Capping sử dụng biến thể trần tuyệt đối theo ví, áp sau tổng hợp quyền tại ví nhận và không phân bổ lại phần dư:

$$
w_{ij}^{cap}=\min(w_{ij},C),\qquad C=100.000\ \mathrm{VP}.
$$

w_ij là Total VP cuối đã đối soát, không phải số MANA. Thành phần strategy hoặc quyền ủy quyền đã nằm trong nguồn không được cộng lần nữa. Phần vượt trần bị bỏ khỏi điểm tính, không bị đốt khỏi tài sản hoặc chuyển cho lựa chọn khác. Trần 100.000 VP là hằng số giả định được chốt trước lần tính Capping đầu tiên. Nó chưa được hiệu chỉnh để tối ưu kết quả và không được gọi là chính sách đã công bố trước cuộc biểu quyết lịch sử.

Để so sánh công bằng về cách ra quyết định, Token-Weighted, QV giới hạn và Capping được đánh giá trên cùng 943 đề xuất Yes/No đủ điều kiện của QV. Cùng phiếu cuối, VP gốc, lựa chọn, thời gian và thông tin được giữ nguyên. Cả ba dùng chính sách thử nghiệm Yes phải có điểm lớn hơn No; hòa, không phiếu hoặc tổng điểm 0 đều từ chối; không áp quorum tuyệt đối. Điểm vẫn có đơn vị riêng từng cơ chế. Ngưỡng thắng VP lịch sử không được dùng lại hoặc chuyển thành ngưỡng điểm QV. Các trường hợp có Abstain hoặc họ quy tắc đặc biệt giữ chưa đánh giá.

| Cơ chế theo chính sách chung | Chấp nhận | Từ chối | Khác Token-Weighted |
| --- | ---: | ---: | ---: |
| Token-Weighted | 520 | 423 | 0 |
| QV giới hạn | 535 | 408 | 37 |
| Capping 100.000 VP/ví | 534 | 409 | 40 |

Trong 40 đề xuất đổi kết quả do Capping dưới chính sách chung, 13 chuyển từ chấp nhận sang từ chối và 27 theo chiều ngược lại. Capping khác QV ở 23 đề xuất. Nếu so với outcome ứng viên lịch sử thì có 176 đề xuất đổi kết quả, nhưng phép so này thay cả trọng số lẫn quy tắc thông qua nên được giữ riêng. Toàn bộ 1.023 đề xuất B binding, 63.662 phiếu và 6.004 ví vẫn có trong tệp kết quả; 80 đề xuất chưa đánh giá không bị loại khỏi dữ liệu. Vote-Escrow lịch sử giữ trạng thái thiếu dữ liệu khóa cho toàn bộ mẫu.

Các chỉ số tập trung được tính trên đúng đại lượng và tập ví có phiếu cuối. Trong 942 đề xuất có chỉ số xác định thuộc tập đánh giá, Gini sau Capping giảm ở 816 trường hợp và bằng ở 126; một đề xuất tổng VP 0 không có chỉ số xác định. Kết quả này chưa chứng minh giảm quyền của chủ thể hoặc liên minh. Nếu một chủ thể chia W VP qua nhiều ví, trần từng ví có thể cho tổng điểm cao hơn giữ W tại một ví. Kiểm tổng hợp với 100 VP và C=30 cho 30 điểm khi tập trung, nhưng cho 100 điểm khi chia thành bốn ví 25 VP. Ngược lại, Vote-Escrow tuyến tính bảo toàn tổng quyền khi chỉ chia cùng lượng tài sản với cùng thời hạn. Cả hai nhận xét đều có điều kiện, không xác minh chủ thật hoặc chứng minh chống Sybil.

Chi phí cơ hội của Vote-Escrow có thể được đưa vào thành phần chi phí nguồn lực của hàm lợi ích bằng hệ số utility trên lượng tài sản và thời gian, nhưng hệ số này chưa được ước lượng. Capping làm phần quyền huy động thêm tại cùng ví không tăng điểm sau trần; chưa suy ra phản ứng mua quyền, chuyển ví hoặc tham gia. Bộ phụ Capping giữ nguyên chín quyết định và một lần thay phiếu của fixture hành vi cũ. Hành động khóa được chỉ định tường minh trong kịch bản, chưa do luật tối ưu hành vi lựa chọn. Do đó mục này chuẩn bị giao diện cho RQ2, RQ3 và RQ4, chưa trả lời động lực tấn công hoặc hiệu năng phòng thủ bằng mô phỏng chiến lược.

Đã thực hiện 287 bài kiểm thử, gồm 52 bài mới và toàn bộ bảy bộ kiểm cũ trong workspace. Hai lượt tính đầy đủ khi chặn mạng cho mười tệp kết quả giống byte; 1.491 tệp cũ giữ nguyên checksum. Các kiểm xác nhận đơn vị, thời gian, bảo toàn nguồn lực, xử lý phiếu và tái lập trong phạm vi đã chốt. Trước mô phỏng tấn công còn cần tham số động cơ, ngân sách, chi phí huy động, danh tính hoặc cấu trúc kiểm soát được giả định rõ, niềm tin phụ thuộc cơ chế và quy tắc lựa chọn hành động khóa. Chưa thực hiện Monte Carlo, tối ưu tấn công, phân tích độ nhạy hoặc kết luận cơ chế tối ưu.
