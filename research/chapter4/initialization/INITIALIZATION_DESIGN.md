# Thiết kế khởi tạo

## 1. Phạm vi

Chỉ dựng thực thể, trạng thái, môi trường và replay để kiểm. Không quyết định hối lộ hoặc phòng thủ. Quy ước theo chapter3_final; tái sử dụng engine/catalog/integrity, không gọi collector.

Pipeline kiểm nguồn, đọc metadata/Baseline/3.3.1, kiểm tất cả phiếu bằng tally, rồi dựng lại tính đủ điều kiện B cho tập chọn. Tập phải đúng 1.023 B binding, không dùng governance_match hoặc C để lọc. Kiểm với tổng 2.852 đề xuất và 177.729 phiếu.

## 2. Trình tự

1. Khóa checksum nguồn; đọc inventory các thư mục được yêu cầu.
2. Kiểm schema, khóa, cặp ví–đề xuất, component và strategy; từ chối duplicate, không loại ngầm.
3. Tạo một Agent mỗi mã chuẩn hóa; không gán VP toàn cục.
4. Tạo tài khoản theo principal; số dư thiếu null, A không cho override.
5. Tạo ProposalEnvironment, vector VP và vote_count bằng 0, tách outcome/execution.
6. Đặt t0=min(start)=1621870140 giây Unix của tập chọn. Đây không phải thời điểm dự báo.
7. A giữ hàng đợi cho bộ kiểm; B không nhận hàng đợi, cạnh tham gia hoặc choice tương lai.
8. Xuất cấu hình/trạng thái trước, sau đó mới phát lại A tới cuối để kiểm.

## 3. Trạng thái cặp tạo khi cần

Không dựng tích toàn bộ ví–đề xuất. Ban đầu states rỗng. Với một proposal đã mở, agent_view trả trạng thái mặc định: choice, VP và components null, quyền chưa xác minh. Không có trạng thái vật chất hóa không có nghĩa không đủ điều kiện.

A tạo trạng thái khi phiếu giữ lại đã tới; sau replay có 63.662 trạng thái. B mặc định chưa gán VP cặp nào. vp_assignments tùy chọn tạo trạng thái giả định, không biến thành phiếu hoặc chứng nhận quyền.

## 4. Đồng hồ

advance_before(t) chỉ áp sự kiện created<t, toàn bộ một giây trong một lô. Không có quyết định giữa lô. Sắp proposal/wallet/vote_id chỉ bảo đảm kết quả xác định, không tạo lợi thế thông tin.

Giữ phiếu đúng end; đóng khi clock>end. Kiểm cuối ở max(end)+1. Replay chỉ khôi phục phiếu cuối còn lưu, không toàn lịch thay phiếu hoặc bảng điểm tạm thời thật. B chưa có lịch hành vi; advance_before bị từ chối và để 4.1.2 đặc tả.

## 5. Thông tin

Choices và cửa sổ giả định được cung cấp khi start, có nhãn ASSUMED_AT_START_NOT_HISTORICAL_PUBLICATION_PROOF. Trước start, agent_view trả null. Threshold/commit giữ trong thiết lập hành chính, không tự đưa cho agent khi chưa có bằng chứng thời gian công bố.

VP/choice của A chỉ hiện riêng sau sự kiện của chính ví. Không hiện phiếu người khác hoặc public tally vì thời gian công khai chưa được xác minh. Số dư kịch bản và vai trò là thông tin riêng khai báo. Chất lượng nguồn, official outcome và thống kê cuối không thuộc giao diện quyết định.

## 6. Snapshot và quyền

Mạng chính giữ block/hash/timestamp từ metadata; kiểm block dương, timestamp không sau created và đúng network. Liệt kê mạng phụ từ strategy nhưng để block null nếu chưa mapping. Không lấy số block Ethereum cho Polygon.

Rule theo catalog và đối chiếu commit Baseline, không muộn hơn end. Cờ deployment, DEFAULT, mismatch, manual, budget giữ riêng cho kiểm toán. Hành động mới luôn UNVERIFIED trong bộ khung hiện tại. Phiếu quan sát là căn cứ replay, không chứng nhận quyền thay phiếu/huy động mới.

## 7. Ngẫu nhiên

Không dùng RNG. Lưu seed nguyên mặc định 0 và randomness_used=false. Cùng nguồn/cấu hình/seed tạo đầu ra giống byte. Seed khác hiện chỉ đổi metadata, không tạo lần thử độc lập.

Nếu lấy mẫu VP, ngân sách hoặc mạng sau này cần định nghĩa RNG, miền, căn cứ hiệu chỉnh và thiết kế thí nghiệm riêng.

## 8. Bất biến

Total VP thêm đúng một lần, component mô tả. Ví/phiếu duy nhất và đúng FK; choice trong danh sách; thời gian không lùi; không preload final tally. Tài khoản cùng principal dùng chung đối tượng. Thiếu giữ null hoặc UNVERIFIED, không thay bằng 0 hay hợp lệ.
