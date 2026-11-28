# Hợp đồng đầu vào 4.3-attack-v1

## Schema và phạm vi

parse_config kiểm tập khóa chính xác. Thiếu trường bắt buộc hoặc sai cấu trúc bị từ chối; giá trị kinh tế/quyền thiết yếu là None/UNKNOWN tạo NOT_READY, không tự lấy 0. Giá trị 0 phải được viết tường minh.

| Khối gốc | Nội dung |
| --- | --- |
| schema/scenario_id/data_label | 4.3-attack-v1, ID duy nhất, SYNTHETIC_TEST_ONLY |
| seed | Số nguyên không âm; hiện không dùng RNG |
| mechanism/cap_vp | TW/QV/CAP/VE; cap thập phân VP khai báo |
| proposal | id, choices, snapshot_time, created, start, end, network, block |
| principals | ID principal → ngân sách và utility riêng |
| attacker | ID principal đã có, không suy từ VP |
| voters | Ví chuẩn hóa → principal, VP, quyền, kế hoạch choice và phản ứng |
| attack | Một kế hoạch với target và chi phí cố định trước đánh giá |
| rho | FIXED_BASELINE_OUTSIDERS_NO_EXTRA_REACTION |
| ve | null cho cơ chế khác; sổ MANA/lock đầy đủ khi dùng VE |

FIXTURE_CONFIGS.json lưu các ví dụ có thể tái lập. Baseline choice là kế hoạch ngoại sinh thực hiện tại start+1, không là tri thức cuối kỳ cấp cho attacker trước snapshot. Target của attacker chỉ đọc cấu hình của chính mình.

## Principal và context ví

Principal bắt buộc budget, governance_values, success_values, beliefs_keep, beliefs_act, money_to_utility, epsilon, utility_unit. Values/beliefs phủ ACCEPTED và REJECTED; probabilities không âm và tổng đúng 1 bằng hữu tỷ. Governance values và success benefits là hai khoản có ý nghĩa riêng, không cộng trùng cùng lợi ích vào cả hai.

Voter bắt buộc principal, vp, choice, rights, rights_at, can_replace, beliefs_keep, beliefs_act, resource_utility, risk_utility, cash_fee. choice là None hoặc index 1/2; rights GRANTED/DENIED/UNKNOWN. Ballot nền cần quyền GRANTED, VP dương và rights_at≤snapshot_time. Một người chưa vote không tự có quyền.

VP và tiền nhập chuỗi thập phân hữu hạn, không nhận float. Utility/probability có thể là chuỗi phân số. Timestamp/block/seed là số nguyên không âm, không nhận bool. Personal utility không được mang đơn vị VP/MANA/TEST_COIN.

## Kế hoạch tấn công

family là SWITCH, BRIBE_E, MOBILIZE, SPLIT, FLASH hoặc HELD_LOAN. target_outcome/target_choice được chốt. published_at, decision_at và allocation_at theo UTC giây. targets duy nhất, phải có trong registry. payments phủ đúng targets, kể cả số 0; chuyển giao chỉ hỗ trợ BRIBE_E.

setup_fee và expected_paid dùng TEST_COIN. resource_utility, opportunity_utility, capital_utility, risk_utility dùng utility của attacker, không âm. expected_paid không vượt tổng liability và không được dùng thay nguồn vốn bảo chứng.

split là danh sách wallet/vp của partition, chỉ dùng principal nguồn, alias rỗng quyền và tổng nguồn không đổi. snapshot_state_unchanged là điều kiện minh thị của kịch bản flash trực tiếp. HELD_LOAN hiện chỉ đánh dấu NOT_READY, chưa có schema hợp đồng nợ được thực thi.

## Vote-Escrow và thứ tự

VE có asset=MANA, network=1, balances_mana theo mọi ví, genesis, max_seconds, min_seconds và events. Mỗi event dùng schema LockEvent của 4.2.3 với lượng cùng đơn vị, controller đúng principal và ID duy nhất. Sự kiện phải theo thứ tự thời gian không giảm; nếu cùng giây thì thứ tự danh sách là thứ tự khai báo. Không có quyền thứ hai cho cùng position_id.

Nếu allocation và snapshot cùng giây trong SPLIT, quy ước synthetic là allocation xảy ra trước chốt quyền. Khóa cùng giây snapshot được coi đã có trong trạng thái chốt khi đứng trong lịch sự kiện đến mốc; không suy rằng timestamp giây có thể chứng minh thứ tự giao dịch production.

Hành động vote phải thỏa start+1<published<decision≤end. Không nhận đề nghị cùng giây rồi giả có thời gian phản ứng. Response cùng batch không nhìn nhau. Settlement end+1 trả theo hành động; outcome chỉ được dùng ở bộ đánh giá sau đó.

## Chứng cứ và output

Mọi input hiện là giả định tổng hợp; source VP, balances, controllers, beliefs và grant rights không là dữ liệu định danh/ngân sách thực. Kết quả ghi seed, policy, numeric patch, currency, identity và execution chưa xác minh. Các tham số chưa quan sát cần được gắn nguồn/assumption trong phiên bản dữ liệu thực nghiệm về sau; schema này không phải bộ nạp lịch sử.
