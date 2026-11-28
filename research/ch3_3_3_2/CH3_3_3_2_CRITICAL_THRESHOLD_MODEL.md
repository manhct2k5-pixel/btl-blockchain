# Mô hình điều kiện tới hạn

## Phạm vi khái niệm

Điểm tới hạn là biên của miền hành động mà tại đó outcome Governance tính lại chuyển sang mục tiêu đã quy định, cùng những ràng buộc khiến biên đó đạt được hoặc không thể đạt. Hệ thống được mô tả bằng một họ điều kiện theo đề xuất, quy tắc và kịch bản, không có một con số VP chung cho toàn Decentraland. Đây là độ nhạy có điều kiện, không phải xác suất bị tấn công.

Kế thừa nguyên trạng S1, S2, S3 của 3.3.1, bao gồm chính sách ACCEPTED sang REJECTED, REJECTED sang ACCEPTED và FINISHED sang REJECTED. Mỗi hành động chuyển thuộc một nguồn và một đích. Kết quả không áp dụng cho chuyển phối hợp nhiều nguồn hoặc nhiều đích. S2 chỉ đưa vào quyền VP đã hợp lệ tại snapshot, không tạo quyền mới từ tài sản mua sau đó.

## Chỉ tiêu và đơn vị

Với đề xuất j, V_j=Σ_i w_ij là tổng VP đã bỏ phiếu; N_j là số ví đã tham gia, gồm cả phiếu VP bằng 0. T_j là ngưỡng được lưu, W_j là VP của winner theo đúng phép chiếu của Governance, không mặc định là max của vector raw nếu quy tắc có cách chiếu khác.

Ngưỡng m_js giữ nguyên trạng thái exact minimum, unattained infimum, feasible upper bound hoặc infeasible. Đặt q_js=m_js/V_j để so nhu cầu VP với quy mô đã tham gia. Với S3 chưa chứng minh, q cũng chỉ là cận trên. Không dùng q làm tỷ lệ tham gia toàn dân hoặc xác suất thành công. Mẫu số V_j bằng 0 làm q không xác định, kể cả khi S2 có nhu cầu hữu hạn.

Đặt h_js=m_js/T_j chỉ khi quy tắc thật sự có kiểm tra ngưỡng và T_j>0. Tỷ số này là quy mô thay đổi so với một chuẩn hành chính, không chứng minh x VP thực hiện được hoặc là chi phí tiền. Các họ early không kiểm tra ngưỡng bị đánh dấu không áp dụng. T_j=0 và giá trị thiếu được ghi trạng thái riêng, không tự thay mẫu số bằng 1.

Khoảng cách có dấu là d_j=T_j−W_j, đơn vị VP; chuẩn hóa g_j=d_j/T_j khi áp dụng và T_j>0. g>0 nghĩa winner thiếu ngưỡng, g=0 bằng ngưỡng, g<0 vượt ngưỡng. g nhỏ về trị tuyệt đối chỉ mô tả gần biên ngưỡng của winner; điều kiện lựa chọn hoặc hòa vẫn có thể ngăn outcome đổi. Không phân loại gần/xa bằng một phần trăm tự chọn. Tệp THRESHOLD_PROXIMITY xếp hạng toàn mẫu theo |g| và giữ dấu.

## Tập trung trong người đã tham gia

Với p_ij=w_ij/V_j, HHI_j=Σ_i p_ij², miền [1/N_j,1] khi V_j>0. Dùng thang 0–1. Gini_j=2Σ_i i w_(i)j/(N_j V_j)−(N_j+1)/N_j, với trọng số sắp tăng và giữ cả số 0. Đây là Gini mẫu chưa hiệu chỉnh về 1; tối đa với N hữu hạn là (N−1)/N. Tỷ trọng top-k là tổng k trọng số lớn nhất chia V_j, lấy toàn bộ nếu N_j<k. Báo k=1,5,10 như các kích thước nhóm mô tả, không phải chuẩn rủi ro.

V_j=0 hoặc không có phiếu làm toàn bộ chỉ tiêu tập trung không xác định. Chỉ số được tính riêng từng đề xuất. Không cộng VP của cùng một ví qua các snapshot rồi diễn giải là quyền tại một thời điểm. Không suy ví là người hoặc chủ sở hữu độc lập. Ủy quyền đã nằm trong trọng số ghi nhận, không được cộng thêm.

## Điều kiện ảnh hưởng của một phiếu và nhóm ví

Đặt A_j={i: tồn tại d≠s_i sao cho G_r(c,S−w_i e_si+w_i e_d,N,T)=y*}. A_j khác rỗng chứng minh một phiếu nguyên vẹn đủ đổi outcome trong kịch bản chuyển lựa chọn hợp lệ. Đếm mỗi ví một lần dù có nhiều đích. Thuật toán kiểm tra trọng số từng ví thuộc hợp khoảng đích S1, sau đó kiểm trực tiếp chứng nhân bằng Governance. Bộ xác minh độc lập gọi Governance cho toàn bộ ứng viên, không dựa vào khoảng.

Đối với nhóm ví, chứng nhân S3 từ 3.3.1 cho biết có một tập nguyên vẹn đạt mục tiêu. Số ví trong chứng nhân không phải số ví tối thiểu vì mục tiêu S3 tối ưu VP. Chỉ khi A_j khác rỗng mới chứng minh số ví tối thiểu để đổi outcome bằng 1. Không phát hành danh sách địa chỉ mục tiêu và không suy khả năng mua chuộc từ một tổ hợp trọng số.

## Đường bao năng lực có điều kiện

Cho b≥0 là ngân sách VP chia được tính theo V_j, không phải tiền. Khả năng đạt mục tiêu với x≤bV_j được xác định bởi b>q_js hoặc b=q_js và đầu mút được đạt. Với nghiệm không khả thi trả false; với V_j=0 trả không xác định cho chuẩn hóa.

CAPACITY_CURVES đánh giá tại mọi q quan sát của S1 và S2, lưu số đạt ngay dưới, đúng tại và ngay trên biên. Không chọn tùy ý các mức cao, trung bình, thấp. Mẫu số tổng và số có V>0 được ghi riêng; số không chuẩn hóa được không bị gán là an toàn. Những trường hợp không khả thi vẫn thuộc mẫu số có V>0. Đường S2 chưa ràng buộc nguồn cung nên là đường bao toán học. Tách ALL và hai nhóm DEFAULT để thấy phạm vi phụ thuộc chứng cứ, không dùng khớp outcome làm điều kiện chọn mẫu.

## Quan hệ mô tả

Spearman là tương quan giữa thứ hạng chỉ tiêu tập trung và thứ hạng q trong từng kịch bản, tách trạng thái nghiệm. Hạng hòa lấy trung bình; n<3 hoặc một biến hằng trả không xác định. Báo theo toàn mẫu, loại và thời kỳ. Không kiểm định giả thuyết, không có p-value hoặc khoảng tin cậy vì ví lặp qua đề xuất, thành phần loại và quy tắc không đồng nhất. Phân tách hiện có không phải mô hình nhân quả hay điều chỉnh đồng thời mọi yếu tố.

Tính toán phân loại dùng Fraction chính xác. Các tỷ số CSV hiển thị 40 chữ số có nghĩa; quyết định điểm biên không dựa vào chuỗi đã làm tròn. Phân vị nội suy tuyến tính tại (n−1)p và tách theo loại nghiệm. Đường năng lực lưu thêm phân số chính xác của b.
