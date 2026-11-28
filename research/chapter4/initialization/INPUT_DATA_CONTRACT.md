# Hợp đồng dữ liệu đầu vào

## 1. Phạm vi và tính toàn vẹn

Đơn vị liên kết là Snapshot ID, vote_id và địa chỉ ví chuẩn hóa. Bộ khởi tạo đọc toàn bộ metadata/phiếu để kiểm cấu trúc rồi chọn đúng B binding trước khi xét độ khớp. Không dùng mẫu C thay cho B, không lọc bảy mismatch để làm đẹp kiểm chứng.

Nguồn được giữ nguyên. PROTECTED_INPUTS.json khóa 1.292 tệp có trước nhiệm vụ. integrity.verify_existing đối chiếu 912 raw và 11 normalized; check_provenance đối chiếu URL/body/checksum theo hồ sơ nguồn. OUTPUT_MANIFEST.json khóa các tệp xuất. Những phép kiểm này không chứng nhận deployment production.

## 2. Bảng nguồn

| Nguồn | Khóa và trường cần dùng | Kiểm và giới hạn |
| --- | --- | --- |
| data_enrichment/proposal_metadata.csv và recent/proposal_metadata.csv | snapshot_id; choices_json, strategies_json, created/start/end, snapshot block/network/hash/timestamp, trạng thái final và source | 2.852 khóa duy nhất; cho phép chọn lịch sử có rule, không áp mã cũ cho recent |
| votes_recovered.csv của hai cohort | vote_id; snapshot_id, voter, choice_json/index/label, vp, vp_by_strategy_json, vp_state, created, source | 177.729 phiếu; kiểm khóa, component, số strategy và cửa sổ; không nối chồng với phiếu cũ |
| baseline/BASELINE_VALIDATION.csv | snapshot_id; eligibility, computed totals/outcome, candidate rule, flags | Khóa đủ với metadata; B binding 1.023 |
| Archive Governance đã lưu | snapshot_id; required_to_pass, configuration và trạng thái nguồn | Ngưỡng đúng ảnh archive, kiểm rule/choice và thời điểm đóng |
| RULE_CATALOG và rule_source_versions | commit, family, timestamp, source hash/helper | Rule ứng viên không muộn hơn end; không tự chứng nhận runtime |
| RESULTS 3.3.1 | snapshot_id,scenario,primary_binding_B | Chỉ đối chiếu phạm vi; không lấy vp_margin làm VP cho agent |
| SUMMARY/RESULTS 3.3.2 | Cỡ mẫu và trạng thái chứng cứ | Kiểm tổng hợp, không đưa Gini hoặc outcome cuối cho tác tử |
| baseline/abm_inputs | Mẫu C 1.006 proposal, 5.921 ví | Chỉ kiểm phạm vi và cách dùng; không lấy agents C làm toàn B |
| delegation_current_observations.csv | delegator,delegate,observation_type,source | 1.451 dòng được đọc để kiểm phạm vi, không nhập thành cạnh lịch sử |

Mỗi component thứ h thuộc strategy thứ h của đúng đề xuất. Dữ liệu VP dùng Total VP làm trọng số, không tính lại bằng Total VP cộng components. Sai số kiểm tổng component dùng dung sai đã công bố của Baseline, không sửa nguồn hoặc thay ngưỡng thắng/thua.

## 3. Schema kịch bản B

SCENARIO_TEMPLATE.json chứa bốn khóa cho phép:

| Khóa | Kiểu | Quy tắc |
| --- | --- | --- |
| scenario_label | Chuỗi | Tên giả định, không phải bằng chứng |
| owner_map | Mapping wallet→principal | Ví phải có trong registry; không suy chủ từ dữ liệu lựa chọn |
| budgets_by_principal | Mapping principal→mapping đồng→số hoặc null | Principal phải tồn tại; tiền không âm, hữu hạn, khai báo một lần |
| vp_assignments | Danh sách bản ghi | VP giả định theo ví–snapshot, không tạo phiếu |

Mỗi vp_assignment có đúng wallet_id, snapshot_id, vp, components, network, snapshot_block và basis. basis phải là SCENARIO_ASSUMPTION; block/network phải đúng metadata mạng chính; component không âm và đúng chiều. choice không được đưa vào schema này. Một cặp không được gán hai lần. Không chấp nhận nhãn VERIFIED do người dùng tự điền để nâng quyền.

Ví dụ cấu trúc dưới đây là minh họa schema, không phải dữ liệu tài chính hoặc VP quan sát:

~~~json
{
  "scenario_label": "DECLARED_HYPOTHETICAL_CONFIGURATION",
  "owner_map": {},
  "budgets_by_principal": {},
  "vp_assignments": []
}
~~~

Không hỗ trợ khai báo luật hối lộ, utility, mạng xã hội hoặc delegation chưa có bằng chứng qua cấu hình. Khóa ngoài schema bị từ chối. Thêm tác tử tổng hợp chưa có trong registry cần một mở rộng riêng, chưa được thực hiện.

## 4. Dữ liệu không được suy diễn

Thiếu ngân sách/sở thích/utility là null. Không dùng treasury, grant, giá tài sản hoặc VP thay ngân sách. Không suy eligible universe từ ví từng vote. Mạng phụ thiếu mapping để block=null, không dùng block mạng chính. Các cờ DEFAULT, deployment, mismatch, manual và budget được giữ, không bị thay bằng “đã xác minh”.

Phiếu giữ lại là đầu vào replay, chưa chứng minh lịch thay phiếu đầy đủ, quyền điều khiển hoặc quyền hành động mới. Chưa có cơ chế xác minh signature/scoring production mới trong nhiệm vụ này.

## 5. Hợp đồng thông tin

Luật tương lai chỉ đọc agent_view. Giao diện không cung cấp scores cuối, official outcome, registry người sẽ vote, cạnh hồi cứu, commit chọn theo ngày đóng hoặc thống kê tập trung. Metadata cơ bản chỉ được cung cấp sau start theo giả định có nhãn; threshold không tự công khai nếu chưa chốt chính sách thông tin.

evaluation_archive và PROPOSALS_INITIAL là dữ liệu bộ kiểm/thiết lập, không phải toàn bộ thông tin agent được quyền truy cập. Điều này là hợp đồng lập trình, không phải bảo mật đối với người có quyền sửa Python.

## 6. Tệp xuất

Mỗi mode có CONFIG, AGENTS_INITIAL, RESOURCE_ACCOUNTS, PROPOSALS_INITIAL, CONTEXT_STATES_INITIAL và NETWORK_POLICY. Khóa/đơn vị mô tả trong STATE_VARIABLES. Những số Decimal được lưu dạng chuỗi để giữ độ chính xác; null khác số 0.

evaluation_archive chứa OBSERVED_INCIDENCE, RETAINED_VOTE_EVENTS và REPLAY_BASELINE_COMPARISON. Không nạp hai bảng đầu như thông tin trước quyết định của B. SUMMARY ghi số đếm và phạm vi; INPUT_AUDIT ghi checksum toàn bộ hồ sơ đã đọc. Các tệp replay_outputs chỉ là kiểm tái lập, không cộng thành dữ liệu độc lập.
