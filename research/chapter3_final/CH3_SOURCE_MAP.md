# Bản đồ nguồn và khả năng truy xuất

## Thứ tự ưu tiên

Bảng chi tiết và mã đã kiểm chứng > SUMMARY/VERIFICATION > bản thảo từng mục > báo cáo kiểm tra cũ. Việc ưu tiên không có nghĩa tự ghi đè nguồn cũ; khi khác nhau do mẫu hoặc định nghĩa, giữ cả hai và ghi phạm vi.

INPUT_AUDIT.json khóa nội dung tệp đã đọc; FACTS.json ghi thống kê tái kiểm của đợt này. VERIFICATION ghi phép kiểm nhỏ và toàn vẹn nguồn. Đợt biên tập không chạy lại collector, tối ưu margin hoặc pipeline scoring.

## 1. Số liệu thực nghiệm

| Mã | Số liệu/nhận định | Nguồn cụ thể và phép lấy | Vị trí trong bản chính |
| --- | --- | --- | --- |
| S01 | 2.852 đề xuất, 177.729 phiếu | metadata hai cohort và votes_recovered hai cohort; kiểm FK Snapshot ID; audit_chapter3.py | Bảng 3.2 |
| S02 | A final 2.850, hai đề xuất còn 18 pending | BASELINE_VALIDATION: level_a_final, pending_votes; engine.level_b_eligibility và BASELINE_RESULTS | Bảng 3.2 |
| S03 | B 1.667, 101.268 phiếu | BASELINE_VALIDATION: level_b_eligible_pre_outcome=True, sum computed_votes | Bảng 3.2 |
| S04 | B khớp 1.276/1.667=76,54%; 391 không khớp | governance_match trên toàn B; không lọc C trước | 3.3.1 |
| S05 | B binding 1.023; 1.016 khớp, bảy không khớp | primary_binding_B trong 3.3.1, độc lập FK với B; original_governance_match | Bảng 3.2 |
| S06 | C 1.006, 60.804 phiếu, 5.921 ví | BASELINE_VALIDATION: level_c_source_selected; abm_inputs/agents và votes/events theo ABM_INPUT_SPEC | Bảng 3.2, không dùng làm mẫu chính |
| S07 | B binding 63.662 phiếu, 6.004 ví | RESULTS 3.3.2: participating_wallets; SUMMARY; analysis.py dựng lại đúng B votes | 3.3.2 |
| S08 | DEFAULT 84 toàn B, 49 binding; 10 cờ ngân sách binding | default_dependency_gap trong validation; default_definition_gap/budget_layer_unverified 3.3.1 | 3.3.1 và giới hạn |
| S09 | S1 307/301/415; S2 850/167/6; S3 335/273/415 | RESULTS 3.3.1: scenario,status, primary_binding_B; chỉ đếm một lần theo khóa kép | Bảng 3.3 |
| S10 | 1.018 đề xuất có giá trị hữu hạn ở ít nhất một kịch bản | Hợp Snapshot ID có vp_margin khác rỗng; không cộng ba scenario | 3.3.1 |
| S11 | Sáu nhóm phân vị VP | SUMMARY 3.3.1: scenario_results/quantiles_by_status; run_analysis.quantile | Bảng 3.4 |
| S12 | 607 cặp S1/S2 hữu hạn; trung vị tỷ số 2; 189 tỷ số>2 | Hai dòng cùng Snapshot ID có vp_margin; giữ trạng thái, so bằng hữu tỷ trong kiểm cuối | 3.3.1 |
| S13 | 1.829 loại khỏi mẫu chính, các lý do | SUMMARY 3.3.1 exclusion_reasons, RESULTS reason trên một scenario | 3.3.1 |
| S14 | 410 vướng tổng, cả 410 có S2 hữu hạn | RESULTS 3.3.2: s1_total_floor_obstruction và s2_finite_supply_unknown | Bảng 3.5 |
| S15 | Năm vướng khác đều DEFAULT, bốn FINISHED có V>=2Theta | S1_OTHER_OBSTRUCTIONS; FK metadata choices_json; engine.govern nhánh abstain_default | 3.3.2 |
| S16 | 377 đề xuất có phiếu đơn đổi outcome | RESULTS 3.3.2: single_wallet_switch_exists; analysis.py interval membership; verify.py đối chiếu Governance trực tiếp | Bảng 3.5 |
| S17 | Một proposal V=0, tỷ số/tập trung không xác định | RESULTS 3.3.2 concentration_status, participating_vp, normalization_status | 3.3.2 |
| S18 | Phân nhóm loại và thời kỳ | proposal_type,phase; s1_vp_margin; GROUP_METRICS, không lọc theo khớp | Bảng 3.6 |
| S19 | Trung vị M/V 0,4999; 0,3028; 0,5626 | GROUP_METRICS 3.3.2 group=ALL, đúng scenario/status; s1/s3_over_total_median | 3.3.2 |
| S20 | HHI Spearman 0,254/0,118/0,741/−0,039 | CONCENTRATION_ASSOCIATIONS: ALL, feature=hhi, scenario và status; không gộp cận trên | 3.3.2 |
| S21 | 1.011 recent chưa có ánh xạ outcome đủ điều kiện | Baseline gate NO_HISTORICAL_RULE; CURRENT_SCOPE và CURRENT_EVIDENCE 3.3.2 | Phạm vi hiện tại |
| S22 | 27 kiểm thử/bốn CSV tái lập của 3.3.1 | TEST_LOG, VERIFICATION, OUTPUT_MANIFEST và verify.py của 3.3.1 | Bằng chứng kiểm phương pháp, không nói đợt này chạy lại |
| S23 | 18 kiểm thử, 62.347 lời gọi, sáu CSV tái lập của 3.3.2 | VERIFICATION, TEST_LOG và verify.py của 3.3.2 | REVIEW kỹ thuật |

Các bảng cùng tên ở thư mục replay được dùng đối chiếu tính tái lập, không phải dữ liệu độc lập để nhân đôi cỡ mẫu.

## 2. Công thức và kết luận lý thuyết

| Mã | Nhận định | Nguồn nội bộ đã kiểm | Nguồn ngoài và giới hạn |
| --- | --- | --- | --- |
| M01 | Utility trạng thái, a0, Delta U, epsilon | UTILITY_MODEL (1)–(6), AGENT_MODEL mục 3–6 | Đặc tả của nhóm, chưa nhận diện từ phiếu |
| M02 | Ngân sách theo thời điểm, vốn đỉnh, nhiều đồng | BUDGET_MODEL B1–B3 | Đồng nhất thức kế toán và điều kiện mô hình |
| M03 | P/R, mất ròng/lãi, chi phí không trùng | COST_MODEL C1–C7, bảng hạch toán | Không có nguồn giá đủ để cho chi phí USD |
| M04 | Payoff và đánh đổi người nhận | PAYOFF_MODEL P1–P8 | Trò chơi E giả định cam kết, không phải hợp đồng quan sát |
| M05 | SPNE song phương hữu hạn | EQUILIBRIUM E1–E4, GAME_MODEL | MIT Chapter 11 cho khái niệm; kết quả chuyên biệt do nhóm chứng minh |
| M06 | Hỗn hợp nhiều người nhận | EQUILIBRIUM định lý 3; E5–E8 minh họa | Nash 1950 cho tồn tại hữu hạn; cần trò chơi thông thường với payoff đầy đủ |
| M07 | Tiền liên tục và từ chối khi hòa | EQUILIBRIUM mục 4 | Phản ví dụ có giả định, không định lý phủ định mọi SPNE |
| M08 | P không cam kết/U trả trước | EQUILIBRIUM mục 8, PAYOFF_MODEL mục 6 | Chỉ khi không chế tài, uy tín hoặc nghĩa vụ mới như đã nêu |
| M09 | Bất biến snapshot của đường trực tiếp | FEASIBILITY 3.2.2; SOURCE_MANIFEST; SDK_PROVENANCE | Mã Snapshot/Aave khóa commit, chưa runtime production |
| M10 | Margin/infimum/rời rạc | VP_MARGIN_MODEL, margins.py, wallet_solver.py | Mục tiêu và miền một nguồn/một đích của nhóm |
| M11 | Gini, HHI, chuẩn hóa, đường năng lực | CRITICAL_THRESHOLD_MODEL và analysis.py 3.3.2 | Thống kê tập ví tham gia, không tổng thể eligible hoặc xác suất |

## 3. Nguồn kỹ thuật và lưu trữ

- RULE_CATALOG.json có commit, source_path, source_sha256, source_url, helper và cờ DEFAULT/deployment. Các trường này là đầu mối chính xác hơn một URL nhánh master.
- data_enrichment/source_log.csv liên kết body đã tải với URL, thời gian và checksum. Tên cache .json không buộc body là JSON. Bộ integrity.verify_existing kiểm 912 raw và 11 normalized, không biến source thành production.
- ch3_3_2_2_evidence/SOURCE_MANIFEST có URL và SHA cho 96 tệp nguồn đã lấy thành công và giữ bốn lỗi nguồn. Các lỗi được lưu, không trích nội dung chưa lấy như chứng cứ.
- SCORING_HISTORY, SDK_PROVENANCE và PACKAGE_INTEGRITY giải thích checkpoint và phụ thuộc đã kiểm. Chúng chưa nối được runtime mỗi phiếu.
- CURRENT_EVIDENCE của 3.3.2 chỉ ghi những gì nhánh nguồn/tài liệu được đọc cho phép nói. Không dùng một định nghĩa DEFAULT ở nhánh hiện nay sửa hồ sơ cũ.

## 4. Chuẩn hóa tài liệu tham khảo

Bản chính dùng LT cho lý thuyết, KT cho nguồn kỹ thuật, DL cho dữ liệu và sản phẩm nhóm. Nash (1950), tên bài, tạp chí, trang và DOI được đối chiếu tại PMC. MIT được trích theo tên chương và cơ quan, không gán năm từ URL. Snapshot và Aave được trích bằng commit đầy đủ trong manifest. Decentraland Transparency được trích như nguồn của ảnh đã lưu, không như lời bảo đảm nội dung website hiện tại.

Không thêm tài liệu chưa đọc, DOI phỏng đoán hoặc tác giả suy từ URL. McFadden là tài liệu tùy chọn của hồ sơ cũ; lần truy cập trong đợt rà soát trả 403 nên không đưa vào danh mục bản chính. Việc bỏ nguồn không cần thiết không làm đổi mô hình tự đặc tả của nhóm.
