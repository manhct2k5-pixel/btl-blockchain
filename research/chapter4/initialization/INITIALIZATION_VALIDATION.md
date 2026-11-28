# Kiểm chứng bộ khởi tạo

Kết quả dưới đây được lấy từ outputs/SUMMARY.json và VERIFICATION.json. Bộ kiểm hoàn tất khởi tạo và phát lại xác định; chưa mô phỏng hành vi tác tử, tấn công hoặc phòng thủ.

## 1. Quần thể và trạng thái đầu

| Chỉ tiêu | A: replay hồi cứu | B: quần thể kịch bản cố định |
| --- | ---: | ---: |
| Agent theo ví | 6.004 | 6.004 |
| ProposalEnvironment | 1.023 | 1.023 |
| Tài khoản nguồn lực mặc định | 6.004 | 6.004 |
| Tài khoản đã biết ngân sách | 0 | 0 |
| Phiếu trong trạng thái đầu | 0 | 0 |
| Trạng thái cặp đã vật chất hóa | 0 | 0 |
| Hàng đợi phiếu giữ lại của bộ kiểm | 63.662 | 0 |
| Cạnh delegation lịch sử được nhập | 0 | 0 |
| Cạnh ảnh hưởng được nhập | 0 | 0 |

Mode B là cấu trúc khởi tạo, chưa là quần thể eligible được hiệu chỉnh. Trạng thái cặp được tạo khi cần, mặc định VP/quyền chưa biết. Các giá trị 0 ở bảng là số đếm hoặc trạng thái phiếu rỗng, không phải ngân sách hay utility được gán bằng 0.

Mẫu C xác minh riêng có 1.006 proposal, 60.804 phiếu và 5.921 ví. Toàn bộ nguồn có 2.852 proposal và 177.729 phiếu. Tập B binding có thêm 17 proposal ngoài C, không bị bỏ khỏi bộ khởi tạo.

## 2. Replay đối chiếu Baseline

- Áp 63.662 phiếu giữ lại theo 63.408 lô giây; sau replay có 63.662 trạng thái ví–đề xuất.
- Từng vector VP, số phiếu và outcome ứng viên khớp Baseline ở 1.023/1.023 proposal.
- Giữ 1.016 khớp và bảy không khớp nhãn quản trị chính thức; khớp Baseline không được đổi thành 100% khớp production.
- Giữ 49 cờ DEFAULT và 10 cờ ngân sách. Deployment và scoring runtime chưa được chứng nhận.
- Execution giữ chưa xác định, không suy từ outcome.

REPLAY_BASELINE_COMPARISON.csv lưu từng Snapshot ID và trạng thái đối chiếu. Chỉ replay retained votes, không tái dựng toàn bộ các lần thay phiếu, bảng điểm tạm thời hoặc thời gian công khai thật.

## 3. Kiểm thử

33 kiểm thử đạt, không lỗi và không thất bại. Xem TEST_LOG.txt.

| Nhóm kiểm | Tình huống được thử |
| --- | --- |
| VP và choices | Total VP không cộng component lần nữa; trọng số theo từng proposal; sai choice/component bị từ chối |
| Danh tính và FK | Trùng sau chuẩn hóa, trùng proposal/vote/cặp, sai agent hoặc proposal bị từ chối |
| Network và snapshot | Sai block/network hoặc snapshot sau created bị từ chối; mạng phụ không nhận block chính |
| Dòng thời gian | created<t, lô cùng giây, đúng end, đồng hồ không lùi, gọi cùng t không cộng lại |
| Thông tin | Không thấy proposal tương lai; thay phiếu tương lai không đổi view hiện tại; không thấy phiếu người khác hoặc outcome cuối |
| Nguồn lực | Cùng principal dùng chung tài khoản; số dư thiếu khác số 0; ngân sách sai chủ thể/âm bị từ chối |
| Chế độ | A không override; B không nhận hàng đợi lịch sử và chưa chạy lịch hành vi |
| Chứng cứ | VP giả định không thành phiếu/quyền VERIFIED; khóa mạng/hành vi ngoài phạm vi bị từ chối |
| Tái lập | Cùng dữ liệu/cấu hình/seed tạo cùng trạng thái xuất |

Các fixture có số tiền/VP minh họa chỉ là kiểm phần mềm, không ước lượng ngân sách hoặc kênh huy động tại Decentraland.

## 4. Kiểm tích hợp và toàn vẹn

Hai bộ trạng thái đầu được kiểm độc lập về số agent/proposal, số dư null, tổng phiếu ban đầu, vai trò và absence của thông tin eligible. Chạy lại toàn bộ với socket mạng bị chặn cho 17 tệp đầu ra giống từng byte. Không cần nguồn mạng để tái lập bộ khởi tạo.

1.292 tệp có trước nhiệm vụ giữ nguyên SHA256; kiểm nguồn đạt 912 raw và 11 normalized. Không sửa Baseline, Chương 3 hoặc dữ liệu gốc. Cấu hình seed mặc định 0, randomness_used=false.

## 5. Những gì phép kiểm chưa chứng minh

Không phát hiện lỗi bất biến trong các trường hợp đã kiểm, nhưng chưa xác minh quyền mới, quyền thay phiếu, mạng delegation lịch sử, block mapping mạng phụ hoặc phiên bản production. Null và UNVERIFIED là trạng thái khoa học được giữ chủ ý, không phải lỗi cần lấp bằng số giả.

Có thể chuyển sang đặc tả luật ở 4.1.2. Trước khi chạy hành vi cần chốt quần thể, quyền/VP hợp lệ, thời gian công khai, utility, ngân sách và dòng tiền, tập hành động, quy tắc cam kết cùng giả định phản ứng. Chưa đủ điều kiện gọi đây là ABM hành vi hiệu chỉnh thực nghiệm.
