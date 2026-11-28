# Kết nối luật hành vi 4.1.2

## Không đổi hành vi để đổi kết quả

Dùng nguyên fixture nhỏ đã có, dựng world B bằng build_world 4.1.1 rồi chạy BehaviorSession và TokenWeightedBehaviorSession trên hai bản world độc lập cùng cấu hình. Đây là kiểm bảo toàn hành vi, không phải hai quan sát thực nghiệm.

Lịch quyết định, mọi view đã cung cấp, utility, Delta U, epsilon, hành động đề nghị/commit, ngân sách cuối và kết quả đều trùng. Trace và views còn được đối chiếu với tệp đã khóa của 4.1.2. Không sửa mã trước hoặc điều chỉnh tham số.

## Kết quả fixture

Bốn tác tử tổng hợp, hai proposal, năm context và chín lượt quyết định: ba VOTE, một REPLACE, hai KEEP và ba WAIT. Có ba phiếu cuối, không phải bốn vì một phiếu đã bị thay thế.

| Proposal tổng hợp | Choices | Tổng cuối | Phiếu cuối | Threshold | Outcome ứng viên |
| --- | --- | --- | ---: | ---: | --- |
| SYNTHETIC_BINARY | Yes, No | [10,3] VP | 2 | 10 VP | ACCEPTED |
| SYNTHETIC_MULTI | for, against, invalid | [6,0,0] VP | 1 | 5 VP | ACCEPTED |

Toàn bộ quyền, VP, utility, lịch, tín hiệu và epsilon của fixture là giả định đã khai báo, không mô tả hành vi thật. Phiếu cuối được gắn SCENARIO_ASSUMED/physical_rights_verified=false.

## Thay phiếu và lô

Adapter nhận phiếu sau commit, không tự chọn thay tác tử. Tại lô có thay phiếu, ghi outcome trước/sau và flag thay đổi. Trong fixture chuẩn có một lần thay nhưng không đổi outcome cuối của lô đó. Unit test riêng có trường hợp thay hợp lệ làm ACCEPTED thành REJECTED.

Nếu lô có nhiều hành động, before/after là tác động cả lô, không khẳng định một ví riêng gây đổi kết quả. Không suy số lần thay phiếu lịch sử từ trace tổng hợp.

## Thông tin và tiền

Phép tính mechanism audit chỉ cho bộ kiểm. Không đưa vào decision_view; không thêm public tally hoặc nhãn cuối. Không nạp retained votes vào cơ chế quyết định B.

Cơ chế không sửa tài khoản, cấp tiền hoặc đổi principal. Bất biến ngân sách vẫn do BehaviorSession kiểm; kiểm hồi quy bao gồm hai ví chung tài khoản, thiếu tiền và xung đột cùng giây. Seed 19 được giữ, không sử dụng RNG.

## Đầu vào còn thiếu cho thí nghiệm lớn

Registry 6.004 chưa là quần thể eligible. Muốn chạy kịch bản lớn cần scope, quyền/VP theo snapshot, utility, niềm tin, epsilon, ngân sách, lịch và thông tin đủ chuẩn. Không lấy các choice quan sát để suy sở thích rồi xác nhận trên cùng choice.

Có nền tảng để đặc tả cơ chế khác nhưng chưa chạy QV, escrow, capping, tấn công hoặc phòng thủ. Bridge hiện chuyên Token identity; phải kiểm thêm đơn vị và outcome khi mở rộng.
