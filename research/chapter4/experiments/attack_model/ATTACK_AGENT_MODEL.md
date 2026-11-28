# Tác tử và luật quyết định

## Vai trò và thông tin

AttackerAgent là vai trò của một principal được chỉ định, không suy từ tài sản hoặc phiếu lịch sử. Principal có thể điều khiển nhiều ví nhưng chỉ có một sổ ngân sách tiền. Mỗi người nhận có sở thích và quy đổi utility riêng; cùng choice không tạo một liên minh mặc định.

View của attacker chứa thời gian, cơ chế, target đã chốt, ngân sách của mình và các tham số đánh giá ex ante của chính mình. View của người nhận chứa quyền/choice của mình, ngân sách dùng chung đã biết, đề nghị công khai đã tài trợ, thời gian nhận và utility của hai phương án. Không view nào nhận tally cuối, outcome của đối chứng, nhãn chính thức hoặc hành động cùng lượt của người khác.

Các cấu hình action plan và ledger đầy đủ thuộc bộ chạy, không được cấp nguyên vẹn cho tác tử. Thông tin quyền giả định được coi đã khai báo và kiểm chứng trong thế giới tổng hợp; điều đó không chứng minh các quyền production.

## Utility và hành động

Mã dùng hàm expected_utility của 4.1.2, với hữu tỷ:

$$
\bar U_i(a)=\sum_y\mu_i(y\mid a,\mathcal I_i)
[g_i(y)+B_i(y)]-C_i(a)-D_i(a)
-\lambda_i f_i(a)+\lambda_i T_i^{in}(a).
$$

g là giá trị quản trị; B là lợi ích mục tiêu riêng, có thể bằng 0 ở người không có động cơ này. Không áp cùng B cho mọi người, không suy chúng từ VP hoặc grant. C,D và utility không là VP hay tiền. Hệ số λ_i mang đơn vị utility riêng/TEST_COIN.

Attacker so ATTACK theo kế hoạch cấu hình với NO_ATTACK. Người nhận so hành động mục tiêu với KEEP hoặc WAIT trong cùng lịch sử đề nghị. Chỉ đổi khi ΔU>epsilon; tại hòa hoặc không vượt epsilon thì giữ cơ sở. Quyền, deadline, thay phiếu và vốn đỉnh được kiểm trước; utility dương không vượt qua kiểm khả thi.

Niềm tin là profile ngoại sinh được khai báo, chưa được fit và chưa phản ứng theo cơ chế. Attacker có thể dự báo sai người nhận hoặc outcome. expected_paid là kỳ vọng tiền chi do attacker khai báo, không thay nghĩa vụ bảo chứng tối đa, không phải tỷ lệ chấp nhận hối lộ được áp cho người nhận.

## Giới hạn nghiệm

Đây là quy tắc ABM hai phương án tại một lượt, không giải Nash hoặc SPNE. Không tìm phản ứng tối ưu cho mọi nhánh của menu đề nghị, không giải trò chơi đồng thời nhiều người nhận, không kiểm lệch tập thể và không tối ưu mức tiền. epsilon>0 càng không tự tạo chứng nhận cân bằng.

Với nhiều ví cùng principal, utility được dùng như chính sách phản ứng theo context của ví, trong khi vốn được kiểm chung. Mô hình chưa tối ưu utility chung của principal qua một danh mục hành động nhiều ví; điều này được giữ là giới hạn trước mô phỏng chiến lược quy mô lớn.
