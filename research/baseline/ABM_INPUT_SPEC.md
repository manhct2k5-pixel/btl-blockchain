# Đặc tả đầu vào ABM

Đây là dữ liệu replay và hợp đồng đầu vào, chưa có mô hình hành vi/utility. Toàn bộ file dưới abm_inputs/ được sinh từ Baseline độc lập. Mẫu C là mẫu chọn có điều kiện theo outcome; không dùng nó như một quần thể đại diện hay tập kiểm định độc lập.

## 1. Bảng, khóa và đơn vị

| File | Khóa / số dòng | Nội dung và phạm vi |
|---|---|---|
| agents.csv | agent_id; 5.921 ví | Địa chỉ chữ thường; đơn vị ví, không phải người. Quần thể là người đã tham gia trong C, không gồm eligible nonvoters |
| agent_proposal_votes.csv | vote_id; 60.804 dòng | agent_id + snapshot_id duy nhất; VP, lựa chọn theo index, timestamp, delay, history trước phiếu, phase, nguồn |
| vp_components.csv | vote_id + strategy_index; 414.718 dòng | Component VP quan sát; name/symbol/network lấy đúng strategy của proposal. Không cộng lại lên total VP |
| proposals.csv | snapshot_id; 1.006 dòng | Type, choices đầy đủ, block, start/end, candidate rule/threshold, phase, has_unverified_default_constant, deployment_verified=False |
| proposal_features_after_close.csv | snapshot_id | Số voter quan sát, VP đã sử dụng, Gini/HHI/top-k theo ví; chỉ biết sau đóng; eligible_wallet_count/eligible_vp/population_turnout để trống |
| empirical_parameters.csv | parameter; 6 dòng | Q25/median/Q75 của delay và VP tham gia; chỉ B-development, không fit validation/final hoặc C |

VP là đơn vị voting power quan sát, không phải MANA hoặc USD. strategy_index bắt đầu từ 0; choice_index bắt đầu từ 1. Unix timestamps là giây UTC; normalized_delay là (created-start)/(end-start), vô hướng. Gini/HHI/shares dùng phân bố ví tham gia từng proposal; trường undefined khi không có phiếu để trống, không điền 0.

Trong file component, symbol MANA, LAND, ESTATE, NAMES, delegated, wearables hoặc rental là nhãn strategy; tham số gốc còn trong metadata/strategies_json ở data_enrichment và raw nguồn. Không suy token balance hay quyền sở hữu từ một số VP. delegated_vp_component là phần nằm trong total VP, không phải VP thêm vào.

source_raw_file tương đối với thư mục **data_enrichment/**, kể cả khi đang đọc bảng ở baseline/abm_inputs/. Liên kết bằng Snapshot ID để lấy choices, strategies/params, provenance và scores tham chiếu. Không dùng tên proposal làm khóa; Governance UUID và Snapshot ID khác nhau.

## 2. Ba nhóm thông số

| Nhóm | Trường / tham số | Căn cứ và giới hạn |
|---|---|---|
| Đo trực tiếp | voter, vote ID, timestamp, choice, VP và component, Type/choices/start/end, block, ngưỡng được công bố | Quan sát từ nguồn được lưu; không phải bằng chứng danh tính người hoặc scoring version bất biến |
| Tính trực tiếp từ quan sát | Tổng option, Gini/HHI/top-k theo ví tham gia, delay, prior retained votes | Không phải tham số hành vi đã nhận diện; features sau đóng chỉ phục vụ mô tả/replay |
| Ước lượng từ dữ liệu | 6 quantile trong empirical_parameters.csv | 15.216 phiếu/487 proposal B-development; quan sát lặp ví theo snapshot, không phải mẫu độc lập về tài sản dân cư |
| Giả định chưa định giá | Utility, chi phí cơ hội, budget/khả dụng VP, phản ứng tham gia, thông tin, mạng ảnh hưởng, ý chí hối lộ | Chưa có giá trị số, chưa có hàm lợi ích hoặc chiến lược. Cần dữ liệu/giả định rõ ở Chương 3 |
| Giả định về phiên bản | Candidate commit theo thời điểm đóng, DEFAULT_CHOICES ứng viên ở các phiên bản thiếu định nghĩa | Không coi là quan sát production; giữ has_unverified_default_constant và deployment_verified |

Không dùng quantile VP để thay cho chi phí huy động VP. Không gọi phân phối delay hay tần suất vote là xác suất tham gia toàn DAO khi chưa có mẫu số eligible.

## 3. Thời gian và chống nhìn trước

- agents.csv là danh sách biết được **sau khi quan sát mẫu C**. Không nạp toàn danh sách này làm quần thể biết trước cho một bài toán dự báo ex ante rồi tuyên bố không có leakage.
- Choice và thời điểm gửi thực tế là các sự kiện cần replay/giải thích, không phải predictor cho lựa chọn chưa diễn ra.
- VP gắn proposal/block; không cộng VP qua các proposal hoặc dùng VP của một snapshot tương lai làm trạng thái quá khứ.
- prior_retained_votes_strictly_before chỉ đếm timestamp nhỏ hơn t. Tất cả sự kiện cùng giây bị loại khỏi lịch sử trước t; không tự dùng thứ tự CSV hoặc vote ID để giả vờ có thứ tự quan sát trong cùng giây.
- Dữ liệu Hub giữ phiên bản phiếu cuối còn được trả; thiếu toàn bộ lịch sử thay phiếu. Một số đặc trưng lịch sử vì thế là đại lượng trên tập retained records, không phải thông tin lịch sử đầy đủ.
- proposal_features_after_close không được làm đầu vào ra quyết định trong cửa sổ vote. Top-k/Gini cuối kỳ khác phân bố toàn bộ eligible VP tại lúc mở.
- Tham số ước lượng chỉ dùng giai đoạn development đóng trước 01/01/2022 UTC. Mốc validation=2022, final_historical từ 01/01/2023 đã chốt trước chạy. Tập cuối là hồi cứu, không quảng bá là hoàn toàn chưa từng khảo sát.

## 4. Điều kiện sử dụng

Baseline C có 1.006 proposal/60.804 vote; 38 proposal còn thiếu định nghĩa DEFAULT trong source archive. Giữ cờ này trong mọi mô hình tiếp theo, không tự xóa để tăng kết quả. Đối với kiểm chứng khả năng khớp kết quả, dùng đầy đủ B trước lọc outcome và báo cáo cả mismatch; C chỉ phục vụ phân tích trường hợp có điều kiện.

Đối với mô phỏng hành vi toàn cộng đồng, trước tiên cần tổng thể eligible wallets, VP tại snapshot và thông tin delegation/network có thời gian hiệu lực. Không suy số ví không tham gia từ hiệu giữa số ví members và số voter của một proposal; members là mẫu được chọn và số dư của thời điểm khác.

Chưa có giả định mặc định cho chiến lược tấn công, money budget, private utility, cơ chế phòng thủ, Sybil identity hoặc xác suất hối lộ. Không có các trường này được điền bằng 0 để giả vờ đã quan sát.
