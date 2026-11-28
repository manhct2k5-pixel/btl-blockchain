# 4.1.2. Mô hình hành vi biểu quyết cơ sở

## Phạm vi

Đã triển khai tham gia/chờ, chọn lựa chọn, thời điểm đánh giá và giữ/thay phiếu. Chỉ chạy trường hợp tổng hợp nhỏ có nhãn SYNTHETIC_TEST_ONLY; không mô phỏng hành vi của 6.004 ví thật, không hối lộ, flash loan, tấn công, phòng thủ hoặc Monte Carlo. Đạt kiểm thử không chứng minh động cơ thật.

Kế thừa [Chương 3](../../chapter3_final/CH3_MASTER_DRAFT.md) và [bộ khởi tạo](../initialization/README.md). Không viết lại hoặc sửa API 4.1.1. BehaviorSession nhận một InitializedWorld B và cấu hình theo từng ví–đề xuất. CLI mặc định chỉ dựng fixture tổng hợp qua chính build_world của 4.1.1.

## Hai lớp dữ liệu

Lớp bằng chứng lưu trạng thái đầu và nhãn physical_rights=UNVERIFIED; không tự bổ sung quyền, ngân sách hoặc sở thích thật. Lớp kịch bản khai báo VP, components, quyền GRANTED/DENIED, cửa sổ hành động, thay phiếu, utility và lịch.

GRANTED chỉ được sử dụng khi allow_assumed_rights=true và basis=SCENARIO_ASSUMPTION. Điều đó cho phép hành động trong thế giới giả định, không xác nhận quyền thực. Mọi phiếu và lịch sử quyết định mới giữ nhãn giả định. Khác biệt giữa VP có sẵn trong bộ khởi tạo và VP mới khai báo phải được giải quyết trước, không ghi đè ngầm.

Quần thể hành vi là contexts theo proposal và thời gian có hiệu lực, không tự lấy toàn bộ registry 6.004 làm eligible ở mọi snapshot. Ví không nằm trong scope không có quyết định và đề xuất không nằm trong scope không được báo kết quả hành vi. Thiếu đầu vào thiết yếu tạo NotReady, không tự chuyển thành 0 hoặc lựa chọn chờ.

## Bốn quyết định

| Quyết định | Thông tin và đầu vào | Luật | Cập nhật |
| --- | --- | --- | --- |
| Tham gia | Quyền/VP kịch bản, lựa chọn, thời gian, utility, chi phí và ngân sách nếu cần | So VOTE:k với WAIT bằng Delta U>epsilon | Thêm đúng một phiếu nếu khả thi |
| Chọn phương án | Giá trị và niềm tin theo từng choice của chính proposal | Cực đại trong tập cân nhắc hợp lệ; hòa theo thứ tự metadata | Không ép Yes/No hoặc chọn theo official outcome |
| Thời điểm | decision_times công bố trước; tín hiệu đã nhận | Lịch xác định trong cửa sổ; có thể thêm lượt review sau tín hiệu | Không hành động trước start/sau end |
| Giữ/đánh giá lại | Choice hiện hành và profile đang biết | KEEP:k là cơ sở; REPLACE chỉ khi được phép và cải thiện vượt ngưỡng | Trừ phiếu cũ trước, không tăng số phiếu khi thay |

Ngưỡng epsilon phải được khai báo, không là phí. Mô hình không dùng VP để suy sở thích hoặc xác suất tham gia. Quy tắc hiện yêu cầu VP dương cho hành động bỏ phiếu, được công bố bằng positive_vp_policy; không phải kết luận giao thức thật cấm mọi phiếu VP=0. Replay 4.1.1 vẫn giữ phiếu 0 VP quan sát được.

## Cách đánh giá tối thiểu

Có thể khai báo giá trị biểu đạt của việc thể hiện lựa chọn, với phân phối trạng thái chủ quan xác định hoặc có nhiều trạng thái. Cách này chạy được mà không gán xác suất thực thi quản trị chưa quan sát. Nếu dùng niềm tin về outcome, đó phải là giả định riêng; không thay bằng kết quả cuối đã biết.

Mỗi profile liệt kê đủ WAIT, KEEP:k, VOTE:k và REPLACE:k theo số lựa chọn của proposal. Chỉ những hành động đúng trạng thái hiện hành mới vào tập cân nhắc. Không tham gia là WAIT, khác Abstain nếu Abstain nằm trong metadata.

## Tương tác tối thiểu

Mọi tác tử trong scope có thể nhận cùng một nhãn tín hiệu ngoại sinh theo lịch giả định và chuyển sang belief profile đã khai báo. Không tự suy mạng xã hội, không nhìn choice của nhau, không phát sinh hối lộ. Người khác đánh giá theo lịch/quy tắc của họ, không bị cố định để bảo đảm một tác tử thắng.

Hiện chưa có phản ứng nội sinh theo tally công khai. Thêm cơ chế đó cần một kênh công bố/nhận thông tin có độ trễ, không đưa toàn bộ tally trong world vào hàm quyết định. strategic_extension là đầu mối chưa triển khai và luôn báo NotImplementedError.

## Cập nhật ODD

Purpose/patterns bổ sung kiểm tra luật trên fixture; entities bổ sung lớp kịch bản và view quyết định; process bổ sung lịch đồng thời; design concepts bổ sung tối ưu trong tập cân nhắc và phản ứng profile. Initialization vẫn do 4.1.1. Input data thêm cấu hình giả định, submodels thêm decide/utility/scheduler. Chưa có mô hình học, dự báo đã kiểm định hoặc kết quả phòng thủ. Không sửa ODD_FRAMEWORK gốc thành một tuyên bố ABM hoàn chỉnh.
