# Mục 3.1.1: Biến, đơn vị và nguồn tham số

## 1. Quy ước bằng chứng

Ba trạng thái chính là **Quan sát được**, **Ước lượng**, **Giả định**. Các phép tính xác định từ quan sát ghi “Quan sát được, tính trực tiếp”, để phân biệt với ước lượng tham số hành vi. “Giả định, chưa định giá” nghĩa là một chỗ trống cần đặc tả, không phải một dữ liệu số đã được tạo. Không biến dữ liệu thiếu thành 0.

Đường dẫn trong bảng tính từ workspace. B là tập Baseline đủ điều kiện trước khi nhìn độ khớp; C là mẫu binding đã chọn theo outcome. i là đơn vị quyết định, j là Snapshot ID, t là thời gian giây UTC, k là choice index. χ là đơn vị lợi ích nhất quán trong mỗi phép so sánh của cùng tác tử.

## 2. Nguồn đã đọc và phạm vi sử dụng

| Nguồn | Quy mô kiểm tra toàn bảng | Được dùng cho 3.1.1 | Giới hạn |
|---|---:|---|---|
| baseline/BASELINE_VALIDATION.csv | 2.852 proposal | Cờ A/B/C, candidate rule, tổng tính độc lập, phạm vi so nhãn | 1.667 trong B; 1.276 khớp; không phải nhãn hành vi |
| baseline/abm_inputs/agents.csv | 5.921 ví | Mã ví để replay C | Không phải eligible universe hoặc danh tính người |
| baseline/abm_inputs/agent_proposal_votes.csv | 60.804 phiếu | VP/choice/thời gian từng sự kiện trong C | Chọn theo outcome; không phải tập kiểm định hành vi độc lập |
| baseline/abm_inputs/vp_components.csv | 414.718 dòng | Phân rã VP theo strategy của phiếu C | Không thêm vào tổng đã có; không phải số dư tài sản |
| baseline/abm_inputs/proposals.csv | 1.006 proposal | Choices, start/end, block, ngưỡng và rule ứng viên | 38 proposal phụ thuộc DEFAULT thiếu định nghĩa; deployment chưa xác minh |
| baseline/abm_inputs/proposal_features_after_close.csv | 1.006 proposal | Mô tả VP tham gia sau đóng | 1.006 dòng trống eligible/turnout; 1 dòng Gini/HHI/top-k không xác định |
| baseline/abm_inputs/empirical_parameters.csv | 6 tham số mô tả | Quantile VP và delay của B-development | 487 proposal/15.216 phiếu, không phải mô hình tham gia/utility |
| data_enrichment/proposal_metadata.csv và votes_recovered.csv | 1.841 proposal/104.878 phiếu lịch sử | Nguồn toàn lịch sử để chuẩn bị mẫu hành vi không lọc theo độ khớp sau này | Không tự tái tạo mọi phiên bản phiếu hoặc scoring |
| data_enrichment/recent/ | 1.011 proposal/72.851 phiếu | Tally ngoài phạm vi rule lịch sử | Không áp mã năm 2023 cho toàn bộ giai đoạn mới |
| Báo cáo kiểm tra, bổ sung và Baseline | Đọc cùng các giới hạn, không coi báo cáo cũ là kết luận mới nhất | Nguồn gốc, sai khác, thứ tự khắc phục khoảng trống | Các số mẫu cũ khác B hiện tại do tiêu chí khác nhau |
| Mã Baseline và tests | engine, catalog, pipeline, export, integrity, oracle và kiểm thử | Kiểm cách tính, split và giới hạn thông tin | 45 tests/parity là chứng cứ cho Baseline, không kiểm định mô hình hành vi mới |

Đã đọc toàn bộ bản ghi của validation và sáu bảng đầu vào CSV, gồm cả các trường trống. Trong validation, 154 proposal thiếu loại/UUID Governance, 1.163 chưa có threshold/outcome tính theo rule, 1.011 không có candidate rule do cohort recent. Các khoảng trống không được điền bằng suy luận từ tiêu đề. C đủ trường cơ học để replay không có nghĩa đủ trường utility.

## 3. Bảng biến quan sát và tính trực tiếp

| Biến | Ý nghĩa | Đơn vị và miền | Nguồn / cách xác định | Trạng thái | Giới hạn và thời điểm được dùng |
|---|---|---|---|---|---|
| i, agent_id | Mã đơn vị quan sát | Địa chỉ ví chuẩn hóa | agents.agent_id, votes.voter | Quan sát được | Không xác nhận một người hoặc nhóm cùng chủ; agents C biết sau chọn mẫu |
| j | Khóa Snapshot | Chuỗi ID | snapshot_id trong mọi bảng | Quan sát được | Không phải Governance UUID hoặc block number |
| governance_proposal_id | Khóa nền tảng quản trị | UUID hoặc thiếu | BASELINE_VALIDATION, metadata | Quan sát được | Thiếu phải giữ thiếu; không thay j |
| K_j, k | Danh sách choices và chỉ số | Danh sách; k nguyên từ 1 đến số choice | proposals.choices_json; vote.choice_index/choice_label | Quan sát được | Theo từng proposal; không mặc định 1=Yes; abstain/invalid tùy metadata |
| type_j | Loại đề xuất | Nhãn nguồn | validation.proposal_type, metadata.governance_type | Quan sát được | Không suy threshold hoặc payoff chỉ từ type |
| t_start, t_end | Cửa sổ vote | Giây UTC; start≤end | proposals.start/end; metadata | Quan sát được | Hiệu lực lịch sử và thời điểm công bố cần tách riêng |
| t_vote | Thời điểm phiếu retained | Giây UTC | votes.created | Quan sát được | Có thể không phải lần đầu từng bỏ phiếu; không phải thời gian nhận tín hiệu |
| b_j^snap | Block snapshot | Số block nguyên theo chain | proposals.snapshot_block; metadata/header | Quan sát được | Khác ngân sách b_i; strategy đa chuỗi có thể cần mapping riêng |
| w_ij | VP của phiếu được scoring công bố | VP≥0 | votes.vp | Quan sát được | Chỉ theo proposal; không phải tiền hoặc số dư tối đa; dữ liệu hindsight khi làm dự báo |
| w_ij,l | Component VP của strategy l | VP≥0; l bắt đầu từ 0 | vp_components.vp_component, strategy_name/network | Quan sát được | Tổng đã nằm trong w; nhãn token không tự xác định giá tiền |
| d_ij | Component delegation | VP≥0 | votes.delegated_vp_component | Quan sát được | Không khôi phục toàn mạng ủy quyền; không cộng lại |
| c_ij^obs | Choice retained đã quan sát | k thuộc K_j | votes.choice_index | Quan sát được | Là đầu ra hành vi/replay, không phải predictor cho chính lựa chọn đó |
| τ_ij | Delay chuẩn hóa | [0,1], vô hướng | (created−start)/(end−start), end>start | Quan sát được, tính trực tiếp | Chỉ trong những phiếu retained đã có; không suy hazard tham gia của eligible universe |
| H_i^ret(t) | Số phiếu retained trước t | Số nguyên≥0 | prior_retained_votes_strictly_before; timestamp<t | Quan sát được, tính trực tiếp | Loại cùng giây; thiếu lịch sử thay phiếu; không bảo đảm information set đầy đủ |
| S_jk | Tổng VP option cuối kỳ | VP≥0 | Cộng w theo j,k, validation.computed_option_vp_json | Quan sát được, tính trực tiếp | Sau đóng; không dùng làm tín hiệu biết trước |
| N_j^part, W_j^used | Số ví và VP đã tham gia | Số ví nguyên; VP≥0 | features.observed_voters/observed_used_vp | Quan sát được, tính trực tiếp | Không phải số eligible hay VP toàn DAO |
| G_j, HHI_j, top-k_j | Tập trung VP của ví tham gia | Gini/HHI/share vô hướng [0,1] khi xác định | features.gini_participants/hhi_participants/top1_share/top5_share | Quan sát được, tính trực tiếp | Sau đóng; không phải người/toàn DAO; undefined giữ trống |
| r_j^code | Candidate rule và phụ thuộc | Commit, family, SHA và flags | validation; RULE_CATALOG.json; catalog.py | Quan sát được về source, giả định về áp dụng | Commit gần nhất trước đóng không xác nhận deployment |
| T_j^VP | Ngưỡng lịch sử | VP≥0 nếu có | threshold_effective; archive required_to_pass | Quan sát được | Theo rule; không luôn so tổng tham gia; metadata lưu chưa bảo đảm thông tin công khai đầu kỳ |
| y_j^calc | Outcome từ phiếu | ACCEPTED/REJECTED/FINISHED | engine.govern từ tally độc lập | Quan sát được, tính trực tiếp có điều kiện rule | Không phải trạng thái thực thi hay nhãn thành công của kẻ tấn công |
| y_j^obs | Status Governance lưu | Nhãn nguồn | official_status_observed + basis | Quan sát được | Nhãn tham chiếu; 391 B mismatch không phải bằng chứng tấn công |
| flags_j | Cờ thiếu rule, ngân sách, pending, production | Boolean/nhãn có nguồn | validation và mismatch log | Quan sát được về chứng cứ | Không dùng để xóa mismatch nhằm làm đẹp mô hình hành vi |
| money_request_j | Khoản xin cấp nếu có | Token/đơn vị nguồn | data_enrichment/grant_request_economics.csv | Quan sát được | Không phải B_i, tiền giải ngân hoặc lợi nhuận riêng |

## 4. Tham số ước lượng hiện có và có thể ước lượng có điều kiện

| Biến | Ý nghĩa và đơn vị | Nguồn / cách xác định | Trạng thái | Giới hạn |
|---|---|---|---|---|
| Q_τ(.25,.5,.75) | Quantile delay, vô hướng | empirical_parameters: 0,0568142361; 0,1635871362; 0,4226889054 | Ước lượng mô tả | Chỉ phiếu retained B-development; không ước lượng xác suất không vote |
| Q_w(.25,.5,.75) | Quantile VP của phiếu, VP | empirical_parameters: 1,4; 188,7153254684; 5.617,0630048349 | Ước lượng mô tả | Gộp theo phiếu, không theo tài sản người; không tự dùng làm ngân sách |
| Phân phối τ theo loại/thời kỳ | Thời gian gửi có điều kiện đã vote | Có thể ước lượng từ lịch sử development sau chốt phạm vi | Ước lượng, chưa thực hiện bổ sung | Cần xử lý quan sát lặp theo ví/proposal và thiếu lịch sử thay phiếu |
| Mức lặp tham gia trong mẫu | Tần suất trên các cơ hội quan sát xác định | Dữ liệu ví/proposal có cửa sổ và risk set công bố rõ | Ước lượng có điều kiện, chưa thực hiện | Chưa có eligible risk set; không suy turnout DAO |
| h, H_ij | Ngưỡng/nhãn VP lớn; h có đơn vị VP | Nếu cần, chốt h bằng development hoặc lý do lý thuyết rồi H=1[w≥h] | Giả định về định nghĩa; h có thể dựa ước lượng | Chưa chọn h; không dùng top-k cuối kỳ để phân loại ex ante |

Không ước lượng thêm tham số trong nhiệm vụ này. Các số quantile chỉ được chép từ tệp hiện có, không phải giá trị utility mới. Các lượng ước lượng mô tả không nhận diện động cơ hoặc quan hệ nhân quả.

## 5. Biến chưa quan sát và đầu vào cần đặc tả

| Biến | Ý nghĩa | Miền / đơn vị | Nguồn và cách xác định cần có | Trạng thái hiện tại | Giới hạn |
|---|---|---|---|---|---|
| r_ij | Vai trò cơ sở/thao túng/giám sát | Nhãn kịch bản | Thiết kế có lý do dựa RQ; không gán ví thật | Giả định | Không lấy VP hoặc status làm nhãn động cơ |
| v_ij(z), B_ij | Giá trị gộp trạng thái; lợi ích thành công rút gọn | v∈R hữu hạn, B≥0; χ | Khảo sát/quan hệ lợi ích có căn cứ hoặc giả định công bố | Giả định, chưa định giá | Phiếu không xác định cardinal utility; grant không bằng lợi ích riêng |
| μ_ij(z∣a,I,m) | Phân phối niềm tin | [0,1], tổng=1 | Mô hình niềm tin có dữ liệu hoặc giả định riêng | Giả định, chưa định giá | Không phải tỷ lệ match Baseline hay xác suất thật |
| p_vote | Xác suất chủ quan đạt mục tiêu phiếu | [0,1] | Từ μ và sự kiện mục tiêu | Giả định, chưa định giá | Không đồng nhất ảnh hưởng biên của một vote |
| p_exec∣vote | Xác suất thực thi mục tiêu khi thắng | [0,1], chỉ định nghĩa khi điều kiện có xác suất dương | Lịch sử thực thi cùng phạm vi hoặc giả định | Giả định, chưa định giá | 32 liên kết receipt trong enrichment không đủ hiệu chỉnh chung |
| q, L | Xác suất sự kiện tổn thất và tổn thất có điều kiện | [0,1]; L≥0, χ | Căn cứ về sự kiện/quyền chế tài và mức thiệt hại | Giả định, chưa định giá | q không bằng 1−p hoặc xác suất phát hiện mặc định |
| T_in, T_out | Chuyển giao nhận/trả | ≥0, χ | Điều kiện thanh toán và counterpart rõ ràng | Giả định, chưa định giá | Không có dữ liệu hối lộ gắn sự kiện; không gán xác suất chấp nhận |
| C_ij(a,z) | Chi phí nguồn lực ròng theo trạng thái | ≥0, χ | Giao diện cho 3.1.2; nguồn giá, phí và giá trị thu hồi | Giả định, chưa định giá | Chưa có hàm chi phí tấn công; không lấy VP×giá MANA |
| b_i(t) | Ngân sách khả dụng | ≥0, tiền/token có đơn vị xác định | Nguồn lực có bằng chứng hoặc giả định kịch bản | Giả định, chưa định giá | Khác VP; không phải chi phí kinh tế tự động |
| Δw_ij(a) | VP tăng được strategy công nhận | ≥0 VP nếu tăng hợp lệ | Tài sản, quyền, chain/block, strategy và thời điểm hiệu lực | Giả định về kênh, chưa xác minh | Sau snapshot không tự tăng VP hiện tại |
| F_ij(a,t) | Mặt nạ khả thi | Hợp lệ/không hợp lệ/chưa xác minh | Thời gian, choice, quyền, nguồn lực, scoring | Tính từ quan sát nếu đủ; còn thiếu thì giả định chưa xác minh | Không cho unknown đi qua như true |
| I_ij(t) | Information set tác tử được biết | Tập sự kiện/tín hiệu | Mỗi sự kiện có thời điểm hiệu lực, công khai và nhận | Quan sát một phần, giả định về nhận tin | Không dùng retained votes như lịch sử công khai hoàn chỉnh |
| A_consider, θ_ij | Hành động cân nhắc và tham số đánh giá | Tập hữu hạn; vector có đơn vị từng trường | Mô hình hữu trí giới hạn được công bố | Giả định | Không suy toàn bộ sở thích từ một choice |
| ε_i | Mức cải thiện tối thiểu để hành động | ≥0, χ | Dữ liệu hành vi riêng hoặc giả định | Giả định, chưa định giá | Không phải một khoản C; chưa chọn mặc định 0 |
| a0, ΔU | Hành động đối chứng và hiệu utility | Hành động; ΔU∈R, χ | Định nghĩa AGENT_MODEL/UTILITY_MODEL, cùng bối cảnh | Định nghĩa mô hình; ΔU chưa tính được | Không tấn công vẫn có thể vote; U(a0) không mặc định 0 |
| eligible_j, w_nonvoter | Tổng thể đủ điều kiện và VP chưa vote | Tập ví; VP≥0 | Số dư/quyền tại snapshot của toàn tập liên quan | Chưa quan sát, không dựng thay | Không lấy members hiện tại hoặc C trừ voters để sinh nonvoters |
| owner(i), delegation(t) | Chủ thể điều khiển và mạng ủy quyền lịch sử | Quan hệ có thời gian hiệu lực | Nhãn có phương pháp và lịch sử block | Chưa quan sát đầy đủ | Không suy Sybil; ủy quyền hiện tại không thay mạng quá khứ |
| m, authority_monitor | Nhãn cơ chế và quyền giám sát | Nhãn/quyền hợp lệ | Đặc tả sau có căn cứ | Giả định/giao diện chưa kích hoạt | Không tự thêm phủ quyết, capping hoặc xác suất phát hiện vào Baseline |

## 6. Hợp đồng thông tin cho lập trình sau này

Mỗi trường quyết định cần giá trị hoặc nhãn thiếu, đơn vị, nguồn, nhóm bằng chứng, thời điểm hiệu lực, thời điểm có thể nhận biết và phạm vi proposal. Một hằng giả định phải mang tên giả định và lý do, không lưu vào cột quan sát. Trạng thái thiếu phải được phân biệt với 0, không khả thi và chưa xác minh.

Chỉ được dùng một trường ở t khi thời điểm nhận nhỏ hơn t và không có phụ thuộc vào dữ liệu tương lai. Khi không xác minh được thời điểm công khai, replay được dùng như mô tả hậu nghiệm; một mô hình dự báo phải ghi giả định thông tin hoặc không dùng trường đó.

Giữ r_j^code và các cờ DEFAULT/deployment trong đầu ra sau này. Không sửa source, threshold hoặc choice theo mục tiêu utility. Mọi kết quả suy từ utility giả định phải được gọi là kết quả mô hình có điều kiện, không phải quan sát động cơ thật.
