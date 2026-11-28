# Thiết kế module cơ chế

## Phụ thuộc thực sự được sử dụng

Engine được import từ đúng baseline/engine.py và thực thi trong cả nhánh lịch sử/tổng hợp. SUMMARY lưu đường dẫn và SHA256. Nếu thiếu hoặc không đúng module, dừng; không thay bằng công thức Yes>No để tiếp tục.

Đã kiểm đầy đủ nguồn, schema, khóa và checksum qua load_sources của 4.1.1. Không gọi hàm thu thập hoặc tạo lại dữ liệu. INPUT_AUDIT ghi các tệp đã đọc.

## Giao diện

| Thành phần | Nhận | Trả hoặc trách nhiệm |
| --- | --- | --- |
| Ballot | Proposal, ví, choice, VP/components, timestamp, chain/block, nguồn và quyền | Bản ghi bất biến, phân biệt HISTORICAL_RETAINED và SCENARIO_ASSUMED |
| WeightPolicy | Phiếu đã kiểm và WeightContext gồm as_of, snapshot/network/block, cờ chứng cứ | Effective weight và weight_unit; hiện chỉ TokenWeighted identity |
| OutcomePolicy | Proposal, vector weights, count, threshold, rule và weight policy | Decision; hiện HistoricalGovernance gọi lõi gốc |
| BallotBox.commit | Batch và as_of, cờ thay phiếu | Kiểm nguyên khối rồi cập nhật tập phiếu cuối |
| BallotBox.evaluate | as_of và trạng thái cuối hiện có | MechanismResult, count, weights, outcome, đơn vị, data_status và audit flags |

Đối tượng không chứa sở thích hoặc lựa chọn thay tác tử. Nó nhận phiếu đã được tạo bởi replay hoặc luật hành vi, kiểm điều kiện phiếu rồi xử lý cơ học. Lớp hành vi vẫn chịu trách nhiệm utility, F của hành động, thời gian, quyền scenario và tiền.

## Trạng thái cuối và số học

Mỗi BallotBox thuộc một proposal, khóa ví bên trong không được dùng cho proposal khác. Version cũ được thay thế rõ ràng; evaluate tính lại từ tập phiếu cuối, không tích lũy mọi version. VP giữ Decimal, tổng ở độ chính xác 120; concentration dùng hữu tỷ, xuất tỷ số 40 chữ số có nghĩa. Dung sai component lịch sử theo Baseline; component giả định phải bằng đúng VP.

as_of không được trước các phiếu đang dùng. Kết quả lúc chưa đóng mang nhãn OPEN_ADMINISTRATIVE_COUNTERFACTUAL_NOT_AGENT_SIGNAL. Đây là phép kiểm nội bộ sau lô, không được đưa vào thông tin tác tử. Execution luôn riêng.

## Kết nối 4.1.2

TokenWeightedBehaviorSession kế thừa BehaviorSession, không override decide, utility, decision_view, lịch, tín hiệu hoặc chính sách ngân sách. Tại hook kiểm bất biến sau mỗi lô, adapter chuyển các trạng thái phiếu đã commit thành Ballot, cập nhật BallotBox, đối chiếu rồi dùng tổng của cơ chế làm tổng chuẩn tại biên lô.

Với Token identity, tổng này đúng bằng source VP mà lớp hành vi đang giữ. Ở cuối, outcome qua cơ chế phải trùng outcome ứng viên của môi trường. Các phép tính trước/sau lô chỉ cho bộ kiểm, không tạo tín hiệu mới.

Bridge hiện có các bất biến chuyên biệt Token-Weighted. Không tuyên bố chỉ đổi class là toàn bộ ABM đã hỗ trợ mọi trọng số mới: cơ chế khác còn cần nối bộ tổng hợp nguồn/effective weights, điều kiện outcome, công bố thông tin và cách niềm tin phản ứng với cơ chế. Có thể mở rộng những điểm nối này mà giữ các luật utility và cấu trúc tác tử; chưa triển khai phương án khác.

## Cổng tương thích

HistoricalGovernance chỉ chấp nhận policy TOKEN_WEIGHTED_VP_IDENTITY với đơn vị VP. Policy khác bị từ chối nếu cố dùng trực tiếp ngưỡng cũ. Định nghĩa giao diện không tự xác nhận tính phù hợp của threshold hoặc rule cho đơn vị mới.

## Tái lập và so sánh về sau

BEHAVIOR_BASELINE_CONFIG khóa population scope, VP/quyền, sở thích, epsilon, profiles, ngân sách, lịch, tín hiệu và seed. COMPARISON_CONTRACT lưu hash config, mã nguồn và hai thiết kế khác nhau:

- So cơ học: giữ phiếu cuối, thay chính sách trọng số sau khi đặc tả outcome tương thích. Trả lời về ảnh hưởng trực tiếp của phép tổng hợp.
- So có phản ứng: chạy lại hành vi dưới cơ chế mới với cùng sở thích/nguồn lực ban đầu, công bố cách cơ chế ảnh hưởng F và niềm tin. Trả lời về hệ thống có phản ứng.

Profiles hiện tại được khóa như cấu hình baseline. Chưa có quy tắc niềm tin phụ thuộc cơ chế, nên không gọi chạy lại cùng bảng mu tĩnh là đã mô hình hóa đầy đủ phản ứng với trọng số mới. Thiết kế sau phải cố định quy tắc cập nhật đã công bố, không buộc mọi giá trị mu thực hiện giống nhau khi cơ chế thay đổi và không điều chỉnh chúng sau khi thấy outcome.

Không gộp hai thiết kế. Không chạy phép so sánh phòng thủ trong nhiệm vụ này.

## Lỗi tích hợp đã xử lý

Runner mới ban đầu trùng tên run_baseline với module chuẩn bị dữ liệu, làm suite cũ import nhầm. Đã đổi thành run_token_weighted.py, không sửa runner hoặc tests cũ. Sau đổi tên, toàn bộ 45 kiểm thử Baseline chuẩn bị tiếp tục đạt. Đây là lỗi tên module của runner mới, không phải thay đổi quy tắc hay số liệu.
