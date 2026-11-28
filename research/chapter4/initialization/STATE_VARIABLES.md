# Trạng thái, đơn vị và nguồn

Kế thừa Chương 3: i là đơn vị ví, j là Snapshot ID; w_ij theo snapshot, b_i là tiền; choice khác outcome, outcome khác execution. Số 0 do cấu trúc không phải một giá trị thiếu.

## 1. Agent và tài khoản

| Trường | Đơn vị/miền | Bằng chứng và khởi tạo |
| --- | --- | --- |
| wallet_id | Địa chỉ duy nhất | Quan sát retained votes, registry biết sau đóng |
| principal_id | Mã tài khoản | Quy ước hoặc giả định owner_map, không suy người thật |
| role | Nhãn | A chưa gán; B cơ sở giả định, không theo VP |
| population_basis | Nhãn | Hồi cứu A; quần thể cố định giả định B |
| balances | Đồng→tiền không âm hoặc null | Mặc định null, chỉ kịch bản khai báo |
| preferences | Đối tượng hoặc null | Chưa nhận diện, null |
| utility_parameters | Đối tượng hoặc null | Chưa nhận diện, null |

Không gán ε hoặc utility từ các quantile. Cùng principal chia sẻ tài khoản, không nhân theo proposal.

## 2. AgentProposalState

| Trường | Đơn vị | Nguồn/quy tắc |
| --- | --- | --- |
| wallet_id,snapshot_id | Khóa kép | FK có kiểm, duy nhất |
| vp | VP hoặc null | Total VP A đã tới, hoặc giả định B; không cộng component |
| components | Tuple VP hoặc null | vp_by_strategy theo strategies, đúng số chiều cấp ngoài |
| choice | 1..len(choices) hoặc null | Phiếu A đã tới; B chưa có; null khác abstain |
| known_since | Giây UTC hoặc null | created của retained vote A hoặc start giả định của khai báo B, không là bằng chứng công khai cho người khác |
| vp_basis | Nhãn | UNKNOWN, OBSERVED_RETAINED_VOTE, SCENARIO_ASSUMPTION |
| permission_status | Nhãn chứng cứ | UNVERIFIED hoặc historical record, không chứng nhận hành động mới |
| replacement_permission | Nhãn | UNVERIFIED |

Mỗi component nối qua vote_id/source_raw_file và vị trí h với strategies[h]. Metadata giữ cấu hình lồng nhau, chain và tham số. Nguồn điểm quan sát chưa là tái thực thi scoring. Delegation đã nằm trong Total VP.

## 3. ProposalEnvironment và đồng hồ

| Trường | Đơn vị | Nguồn/khởi tạo |
| --- | --- | --- |
| choices,start,end | Nhãn, UTC giây | Metadata, giữ nguyên |
| snapshot_references | Network→block/hash/time | Chính quan sát; phụ chưa mapping null |
| strategies | Cấu hình | Metadata, runtime chưa kiểm đủ |
| threshold | VP | Archive, kiểm với Baseline, production còn giới hạn |
| rule | Commit/family | Ứng viên không muộn hơn end |
| totals | Vector VP | 0 ban đầu, không preload |
| votes_count | Số nguyên | 0 ban đầu |
| lifecycle | DORMANT/OPEN/CLOSED | Theo clock; đóng sau end |
| voting_outcome | Trạng thái hoặc null | Engine tính khi A đóng |
| execution_state | Trạng thái hoặc null | null, chưa replay thực thi |
| clock,t0 | Unix UTC giây | t0=min(start) |

Cờ riêng: default_dependency_gap, production_deployment_verified, governance_match, budget_layer_unverified, manual_adjustment_fields_present_current, level_c_source_selected. Chúng là dữ liệu kiểm toán, không cấp vào agent_view. scoring_runtime_verified, eligible_universe_known và retained_vote_history_complete đều false.

## 4. Quan sát, ước lượng, giả định

Quan sát là mã, phiếu còn lưu, VP/component, choice, timestamp và metadata. Rule là suy dựng có điều kiện từ source, không phải production chắc chắn.

Không có biến mới được ước lượng hoặc lấy mẫu để khởi tạo, không dùng phân vị toàn mẫu để fit.

Giả định gồm quần thể B cố định từ archive, vai trò B, metadata cung cấp tại start, tổ chức tài khoản mặc định và mọi owner_map/budget/VP khai báo. Còn thiếu sở thích, utility, eligible nonvoters, quyền mới, cạnh lịch sử và block mạng phụ.

Không truyền nguyên raw metadata cho luật hành vi vì chứa scores/nhãn cuối. Luật sau này chỉ được dùng agent_view.
