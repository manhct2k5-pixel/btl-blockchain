# Hợp đồng dữ liệu và cấu hình

## Hai đầu vào

BehaviorSession nhận một InitializedWorld B chưa có phiếu và không có hàng đợi retained events, cùng một behavior config. Không nhận mode A, không dùng registry như bằng chứng eligible và không đọc archive để sinh sở thích.

CLI mặc định chỉ dựng một bundle tổng hợp qua build_world cũ. source_label=SYNTHETIC_TEST_ONLY; các proposal/agent của bundle là fixture, không phải proposal/ví được nhận diện là thao túng. Để gắn một world B khác, dùng API và cấu hình scope đầy đủ; nhiệm vụ này chưa chạy world của 6.004 ví.

## Schema gốc của behavior config

scenario_id, data_label, seed, allow_assumed_rights, information_policy, budget_conflict_policy, transfers_policy, positive_vp_policy, contexts, signals là các khóa bắt buộc, không nhận khóa ngoài.

data_label phải là SYNTHETIC_TEST_ONLY hoặc DECLARED_SCENARIO_NOT_FORECAST. Seed là số nguyên và khớp world, nhưng chưa có RNG. information_policy là EXOGENOUS_TAGS_STRICT_RECEIPT; transfers_policy là NONE_BASELINE; budget_conflict_policy là CANCEL_ALL_SPENDING_OF_OVERBOOKED_PRINCIPAL.

positive_vp_policy phải là REQUIRE_POSITIVE_VP_FOR_ACTIVE_BALLOT. Đây là giả định hành vi của bộ cơ sở, không sửa điều kiện replay cho phiếu 0 VP lịch sử.

## Mỗi context ví–đề xuất

| Nhóm | Trường bắt buộc |
| --- | --- |
| Định danh và nguồn | wallet_id, snapshot_id, basis=SCENARIO_ASSUMPTION |
| VP và quyền | vp, components, network, snapshot_block, scenario_rights, can_replace |
| Thời gian | valid_from, valid_until, decision_times, review_on_signal |
| Đánh giá | epsilon, utility_unit, utility_scope, values, cash_to_utility, profiles |

Wallet/proposal phải tồn tại và cặp duy nhất. Network/block đúng metadata; components kịch bản cộng chính xác thành VP. UNKNOWN ở quyền là đầu vào thiết yếu còn thiếu, DENIED là biết không được thực hiện. GRANTED cần allow_assumed_rights=true. Mọi quyền vật lý vẫn UNVERIFIED.

Quyền hiện có trong layer bằng chứng không bị nâng cấp bởi config. Nếu VP của trạng thái đã khởi tạo khác VP kịch bản thì từ chối. Không tự suy VP từ retained votes hoặc cộng thêm delegation.

## Profiles và utility

Mỗi profile cung cấp đủ WAIT, KEEP:k, VOTE:k, REPLACE:k cho mọi k. Mỗi action có đúng beliefs, resource_cost_utility, risk_loss_utility, cash_outflow. Beliefs phủ mọi state trong values, không âm và tổng chính xác bằng 1. C/D không âm. Giá trị state có thể âm.

utility_scope là một trong hai diễn giải đã công bố ở UTILITY_INTEGRATION. Đơn vị utility phải khai báo; không được là VP. cash_outflow={} là tuyên bố không có tiền mới; nếu có tiền dương cần số dư và cash_to_utility từng đồng, không giả đồng thiếu bằng 0. WAIT/KEEP không có dòng tiền mới trong bộ cơ sở.

Có thể nhập hữu tỷ như "1/3" cho xác suất/utility. VP, tiền và tài khoản cần thập phân hữu hạn; tín hiệu/choice không nhận số thực làm timestamp hoặc index. Không có ngầm định epsilon, C, D hoặc mu.

## Sẵn sàng và từ chối

Sai schema, thiếu utility/epsilon/quyền, sai thời gian/chain/block, thiếu tiền cho khoản cần biết hoặc thiếu profile tín hiệu làm NotReady. Số dư đã biết nhưng không đủ không làm biến mất cả kịch bản: hành động cần tiền đó INVALID, vẫn có thể đánh giá cơ sở hoặc phương án khác.

READINESS.json ghi ready và issues. CLI không chạy khi blocked. Khi kiểm lại một cấu hình lỗi, các kết quả dẫn xuất của lần chạy cũ trong đúng output folder được dọn để tránh hiểu nhầm là kết quả mới. Không đụng dữ liệu các chương trước.

## Đầu ra và giới hạn

CONFIG giữ khai báo; EVIDENCE_LAYER giữ lớp chứng cứ; DECISION_VIEWS là view đã cấp; DECISION_HISTORY có mọi U/Delta U/F, candidate/committed action và lý do; FINAL_BALLOTS và SUMMARY là kết quả fixture; OUTPUT_MANIFEST kiểm hash.

Mọi đầu ra có data_label, physical_rights và empirically_validated phù hợp. Không báo tỷ lệ dự báo, tỷ lệ tấn công hoặc chi phí tấn công USD. Source audit đọc hồ sơ cũ để kiểm truy xuất, không làm chúng trở thành thông tin tác tử.
