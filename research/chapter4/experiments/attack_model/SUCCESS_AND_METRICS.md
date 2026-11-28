# Thành công, mẫu số và đo lường

## Một lượt và điều kiện thành công

Một lượt là một cấu hình nguồn lực/proposal/cơ chế cùng kế hoạch target được chốt trước, gồm một quyết định ATTACK hoặc NO_ATTACK và tối đa một batch phản ứng. Hai nhánh được đánh giá ở end+1.

$$
S=1\{\mathrm{attempted}\land
Y^{attack}=Y^*\land Y^{attack}\ne Y^0\}.
$$

Đổi choice mà outcome không đổi là thất bại theo mục tiêu chính. Tiền đã trả không làm S=1. Nếu Y^0 vốn đã là target thì không đạt điều kiện đổi outcome; cờ target_already_in_no_attack cho phép báo riêng, không chọn lại target. Không suy S thành quyết định chính thức hoặc thực thi.

## Trạng thái và mẫu số

| Trạng thái | Attempt | Mẫu số có điều kiện theo attempt |
| --- | --- | --- |
| INFEASIBLE: quyền/deadline/vốn đỉnh không đủ | Không | Loại và báo số lượng |
| NOT_READY: thiếu dữ liệu hoặc đường chưa triển khai | Không | Loại, không gọi là thất bại |
| ELIGIBLE_DECLINED: khả thi nhưng ΔU không vượt epsilon | Không | Không vào attempt; giữ trong policy yield |
| ATTEMPTED_SUCCESS/FAILURE | Có | Có |
| UNASSESSED_OUTCOME | Có | Chưa đưa vào mẫu số known; báo bất định |

Luôn lưu N_total, N_infeasible, N_not_ready, N_eligible, N_declined, N_attempted, N_known, N_unknown, N_success, N_failure. conditional_success_fraction=N_success/N_known là tỷ phần trên lượt đã thực hiện và biết kết quả. Không có mẫu số thì để null.

Nếu còn lượt outcome không rõ, báo cận N_success/N_attempted tới (N_success+N_unknown)/N_attempted, không gán unknown=False. eligible_policy_yield_fraction dùng N_eligible và coi tự chọn không làm là không tạo thành công; khi còn unknown, con số hiện có chỉ là cận dưới, không là ước lượng điểm đầy đủ.

Bộ kiểm có 22 cấu hình chủ ý chọn để bao phủ nhánh, không là mẫu xác suất. METRIC_ACCOUNTING.json chỉ kiểm số đếm và công thức; không báo khoảng tin cậy hoặc xác suất thực nghiệm cho tập đó.

## Chi phí và thời gian

Tách tiền chi thực paid+fees, peak escrow, total funded, refund và chi phí utility cơ hội/vốn. Lưu riêng lượt thất bại đã trả tiền. Không chia tiền cho số thành công rồi gọi chi phí tối thiểu, không quy USD.

time_to_action_completion là decision_at−published_at của lượt thực hiện. time_to_final_evaluation là end+1−published_at. Sự kiện và phase giữ mốc khai báo, không là độ trễ giao dịch thực. first_target_time để null vì chưa định nghĩa chuỗi target đạt bền vững; không suy từ outcome cuối.

## Tập trung

Gini/HHI/top1 tính riêng trên điểm hiệu lực theo ví có ballot cuối, bao gồm zero nếu có. Một bộ khác cộng quyền hiệu lực theo principal tổng hợp trước tính Gini/HHI, giúp tránh đồng nhất ví với người. Những principal không có ballot không nằm trong quần thể chỉ số này. Quyền source và tổng điểm có đơn vị riêng; không so tổng điểm QV với VP.

Các thống kê mô tả từ trọng số căn thập phân có độ chính xác hiển thị; quyết định outcome dùng chứng nhận riêng. Không dùng Gini hoặc số ACCEPTED làm hiệu quả phòng thủ. Về sau cần so S, chi phí và thời gian của các cặp tương thích, đồng thời báo mẫu số và hành vi tự chọn không làm.
