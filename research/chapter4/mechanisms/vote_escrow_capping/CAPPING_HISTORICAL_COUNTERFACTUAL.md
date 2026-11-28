# Capping trên phiếu lịch sử cố định

## Mẫu và phương pháp

Kết quả giả định nếu áp trần ví lên dữ liệu phiếu quan sát; không phải Capping đã xảy ra trong quản trị Decentraland.

Giữ toàn B binding: 1.023 proposal, 63.662 phiếu cuối, 6.004 ví từng tham gia. Nguồn không bị thay bằng tập C đã chọn theo outcome. Toàn bộ 1.023 dòng có trong CAPPING_RESULTS.csv; 943 đánh giá được và 80 giữ chưa đánh giá theo đúng bộ lọc QV. Trong 80 có 46 trường hợp Yes/No thuộc họ đặc biệt và 34 trường hợp có Abstain, đồng thời thuộc họ đặc biệt. Tỷ lệ không đủ điều kiện là 80/1.023, khoảng 7,82%; không phải tỷ lệ lỗi dữ liệu hoặc thất bại phòng thủ.

Trần cố định 100.000 VP được chốt trong CONFIG.json trước lần tính Capping đầu tiên. Không chọn từ nhãn Governance hoặc phân bố VP của từng proposal. Giữ choices, source VP, ví, thời gian, network/block và thông tin; chỉ thay trọng số. Phần vượt trần không được phân bổ lại.

Mã nạp kiểm 912 checksum raw và 11 checksum chuẩn hóa; xác nhận engine và các module cũ đúng đường dẫn. Tổng VP gốc theo lựa chọn và count khớp Token-Weighted trên 1.023 proposal. Kết quả QV và bộ lọc khớp toàn bộ 1.023 dòng QV đã đóng băng. Bảy bất nhất nhãn chính thức, 49 phụ thuộc DEFAULT và 10 cờ ngân sách của toàn B binding không bị sửa.

## Cùng quy tắc quyết định

Cả ba cơ chế dùng ngữ nghĩa Yes>No, hòa/empty/zero từ chối và không quorum tuyệt đối. Các đơn vị vẫn tách riêng: VP gốc, điểm căn, VP sau cap. Dấu chênh lệch được kiểm trong từng đơn vị; không dùng tổng điểm của cơ chế này làm ngưỡng cho cơ chế khác.

| Token-Weighted theo chính sách chung | Capping theo chính sách chung | Số proposal |
| --- | --- | ---: |
| ACCEPTED | ACCEPTED | 507 |
| ACCEPTED | REJECTED | 13 |
| REJECTED | ACCEPTED | 27 |
| REJECTED | REJECTED | 396 |

Capping có 534 ACCEPTED và 409 REJECTED, so với Token-Weighted 520 và 423. Có 40/943 proposal đổi outcome, khoảng 4,24%. Capping và QV khác outcome ở 23/943 proposal. Kết quả mô tả một cấu hình duy nhất, không phải hiệu quả ngoài mẫu của trần đã học hoặc xác suất chống thao túng.

## Tách chính sách lịch sử

So Capping với outcome ứng viên lịch sử có 176/943 proposal đổi kết quả. Con số này không chỉ đo trần trọng số vì còn thay điều kiện thông qua. Ngưỡng thắng VP lịch sử không được dùng lại trong phép chung. CSV giữ riêng changed_cap_vs_tw_common, changed_cap_vs_qv_common và changed_cap_vs_historical; không cộng các số đếm như các tác động độc lập.

## VP và mức tập trung

source_vp giữ tổng quyền gốc. cap_total_effective là tổng được đếm; cap_removed_vp là hiệu số bị bỏ khỏi điểm, không phải tài sản bị đốt hoặc chuyển cho bên khác. cap_option_weights_json ghi trọng số từng lựa chọn.

Trong 943 proposal đủ điều kiện, 942 có chỉ số tập trung xác định: Gini sau cap thấp hơn source ở 816 trường hợp, bằng ở 126. Một proposal tổng VP 0 để trống Gini/HHI. Chỉ tiêu đo trên đúng tập ví có phiếu cuối, kể cả VP 0, không phải chủ thể thật hoặc eligible universe. Không gộp VP của một ví ở nhiều proposal thành tài sản cùng thời điểm.

Không xác minh lại toàn bộ mạng ủy quyền production từ VP cuối. Trần được áp sau Total VP của nguồn, không cộng 1.451 quan sát delegation hiện tại vào lịch sử. identity_verified và physical_rights_verified vẫn False. Dữ liệu khóa không đủ nên ve_outcome ở mọi proposal lịch sử là UNASSESSED_MISSING_LOCK_DATA.
