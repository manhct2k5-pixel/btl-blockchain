# Cơ chế cơ sở Token-Weighted Voting

## Định nghĩa và vai trò

Cơ chế sử dụng quyền biểu quyết VP hợp lệ theo cấu hình snapshot, không chỉ số MANA. Metadata có nhiều strategy và nguồn điểm; các component đã nằm trong Total VP. Với tập phiếu cuối hiện hành B_j và choices của đề xuất j:

$$
S_{jk}=\sum_{b\in B_j}w_b\mathbf 1\{c_b=k\},\qquad w_b=VP_b.
$$

Mỗi ví có tối đa một phiếu cuối trong từng proposal. Không cộng trọng số một ví qua nhiều proposal thành nguồn lực tại một snapshot. Không cộng Total VP với components hoặc delegation lần nữa. Phiếu 0 VP quan sát vẫn được đếm trong chế độ lịch sử nếu thuộc nguồn final hợp lệ.

Token-Weighted được chọn làm đối chứng vì giữ nguyên cách tổng hợp VP của dữ liệu/lõi đã kiểm, giúp phân biệt tác động thay trọng số sau này với lỗi xử lý phiếu. Đây không là kết luận cơ chế hiện tại tối ưu hoặc chống thao túng.

## Bốn lớp cần tách

1. Tổng hợp trọng số: TokenWeighted trả đúng source VP.
2. Quy tắc thông qua: HistoricalGovernance gọi engine.govern với đúng labels, count, threshold và candidate rule.
3. Nhãn quản trị quan sát: chỉ đối chiếu sau tính toán.
4. Thực thi: UNKNOWN_NOT_INFERRED_FROM_OUTCOME, không suy từ ACCEPTED.

Việc lựa chọn nguồn lực/scoring không được tái thực thi đầy đủ trong module này. Lịch sử dùng các VP đã đối soát; B dùng quyền/VP khai báo của fixture và giữ nhãn giả định.

## Điều kiện phiếu

Kiểm proposal, ví chuẩn hóa, choices, cửa sổ, network/block, provenance, trạng thái final, VP/component hữu hạn không âm. Historical chấp nhận nhãn quan sát hồi cứu đủ chuẩn, không tự gọi quyền production đã xác minh. Scenario yêu cầu quyền được khai báo, chính sách bật giả định và cơ chế hành vi đã kiểm F.

Batch lỗi bị từ chối toàn bộ, không loại phiếu ngầm hoặc để lại cập nhật nửa chừng. Phiếu cùng ví chỉ thay khi caller cho phép rõ, thuộc scenario, là phiên bản mới hơn và không đổi VP snapshot. Historical retained records không đủ lịch thay nên duplicate bị từ chối, không tự suy lần thay.

## Hai ý nghĩa Baseline

Baseline ở giai đoạn chuẩn bị dữ liệu là hệ thống kiểm phiếu và đối chiếu nguồn trong baseline/. Baseline cơ chế của 4.2.1 là module hiện tại có trạng thái phiếu cuối, giao diện trọng số/outcome và kết nối hành vi. Cả hai dùng cùng engine ứng viên nên khớp giữa chúng kiểm tính nhất quán, không tạo một kiểm định production độc lập.

## Giới hạn

Giữ 49 DEFAULT, bảy mismatch và 10 cờ ngân sách của B binding; toàn bộ deployment chưa xác minh. Không tính eligible turnout từ 6.004 ví hồi cứu; không báo tỷ lệ tấn công hay chi phí USD. Thay trọng số ở cơ chế khác cần kiểm lại đơn vị và quy tắc thông qua, không mặc định ngưỡng VP cũ còn phù hợp.
