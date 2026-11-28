# Mục 4.2.3: Vote-Escrow và Capping

Bắt đầu từ [bản thảo báo cáo](CH4_4_2_3_REPORT_DRAFT.md), [so sánh cơ chế](MECHANISM_COMPARISON.md), [rà soát](VE_CAPPING_REVIEW.md) và [kết quả kiểm thử](TEST_RESULTS.md).

## Kết quả

Capping giả định 100.000 VP/ví trên 943 proposal chung chính sách đổi 40 kết quả so Token-Weighted. CAPPING_RESULTS.csv giữ đủ 1.023 proposal, gồm 80 chưa đánh giá. Không có VE lịch sử được suy dựng; VE_SCENARIO_RESULTS.csv chứa riêng 12 fixture tổng hợp.

Không có Monte Carlo, tối ưu tấn công, độ nhạy hoặc chứng minh cơ chế phòng thủ tối ưu. Tất cả module/dữ liệu cũ giữ nguyên.

## Tái lập

Python 3.11 trở lên, thư viện chuẩn, cần workspace đầy đủ gồm dữ liệu và module cũ. Chạy tại D:\BTL_Blockchain:

~~~powershell
python chapter4/mechanisms/vote_escrow_capping/verify_ve_cap.py
~~~

Lệnh chạy tám bộ kiểm trong các tiến trình độc lập, sau đó tính toàn mẫu hai lần khi chặn mạng, kiểm mười tệp kết quả giống byte trong replay/ và kiểm checksum tệp cũ. Số bài/chi tiết ở VERIFICATION.json và *_TEST_LOG.txt. Việc tách tiến trình tránh chia sẻ cache helper QV cũ; giới hạn được ghi công khai ở TEST_RESULTS.md.

Chỉ tính lại các kết quả:

~~~powershell
python chapter4/mechanisms/vote_escrow_capping/run_ve_cap.py
~~~

--output chỉ nhận thư mục con của nhiệm vụ. Không chạy runner cũ có thể ghi lại output cũ. Không chạy lại prepare_inputs.py: bước chuẩn bị đã đóng băng đầu vào và từ chối ghi đè. Không cần mạng để tái lập kết quả sau chuẩn bị.

CONFIG.json chốt trần và tham số nghiên cứu. Runner kiểm checksum cố định; thay cấu hình cần thiết kế và phiên bản mới, không gọi kết quả thay tham số là bản tái lập này. Các giá trị cap/duration nhỏ khác trong unittest chỉ là đáp số biên tổng hợp, không phải chạy nhiều cấu hình lịch sử.

## Tệp bàn giao

| Nhóm | Tệp |
| --- | --- |
| Lý thuyết | VE_THEORY_AND_DESIGN.md, CAPPING_THEORY_AND_DESIGN.md |
| Kiến trúc và dữ liệu | MECHANISM_IMPLEMENTATION.md, VE_DATA_AND_ASSUMPTIONS.md, LOCK_DATA_AUDIT.json |
| Phân tích | CAPPING_HISTORICAL_COUNTERFACTUAL.md, MECHANISM_COMPARISON.md, SYBIL_AND_DELEGATION_REVIEW.md |
| Mã | escrow.py, policies.py, scenario_fixtures.py, behavior_sidecar.py, run_ve_cap.py, verify_ve_cap.py, tests/ |
| Cấu hình | CONFIG.json, DESIGN_FREEZE.json, COMPARISON_CONTRACT.json, VE_SCENARIO_CONFIG.json, CAPPING_BEHAVIOR_CONFIG.json |
| Kết quả | CAPPING_RESULTS.csv, VE_SCENARIO_RESULTS.csv, SUMMARY.json |
| Dấu vết | VE_LOCK_AUDIT.json, CAPPING_BEHAVIOR_DECISIONS.json, CAPPING_BEHAVIOR_VIEWS.json, CAPPING_BEHAVIOR_AUDIT.json |
| Tái lập và kiểm toán | VERIFICATION.json, FINAL_QA.json, RESULT_MANIFEST.json, DELIVERY_MANIFEST.json, PROTECTED_INPUTS.json, INPUT_AUDIT.json, READING_INDEX.json |
| Nguồn kỹ thuật | SOURCE_MANIFEST.json, sources/VotingEscrow.vy |

## Đọc số liệu

CAPPING_RESULTS.csv có khóa snapshot_id duy nhất. tw_, qv_, cap_ dùng cùng chính sách quyết định nhưng đơn vị khác nhau; trường weight_unit ghi rõ. historical_outcome/historical_threshold_vp chỉ tham chiếu Baseline, không tham gia hiệu chỉnh. source_vp là quyền gốc, cap_removed_vp là phần không đếm, không phải mất tài sản.

status/exclusion_reason xác định mẫu số đánh giá. ve_outcome lịch sử luôn UNASSESSED_MISSING_LOCK_DATA, không phải REJECTED. Gini/HHI tính trên cùng tập ví retained của từng proposal, bao gồm VP 0; tổng 0 để trống. Tổng điểm QV và VP không so như cùng thang đo. Không cộng các tổng qua nhiều snapshot thành tài sản cùng thời điểm.

VE_SCENARIO_RESULTS.csv có khóa scenario_id duy nhất. Đối chứng source_vp_reference dùng cùng tài sản MANA khai báo với ánh xạ 1 VP/MANA; đó là sổ tài sản thụ hưởng liquid+locked, không phải số dư ERC20 liquid sau khi chuyển vào escrow. Mỗi đơn vị principal chỉ có mặt một lần. ve_exact_weights_json giữ phân số chính xác, các trường thập phân còn lại phục vụ hiển thị. VE_MANA_POINT không được cộng vào VP hoặc điểm QV.

Các cột attack_success_rate/attack_cost_usd để trống. Các nhãn danh tính/quyền khóa ghi đúng nguồn giả định hoặc chưa xác minh. COMPARISON_CONTRACT.json tham chiếu hai hợp đồng cũ bằng SHA256, không sửa chúng. RESULT_MANIFEST.json bao phủ mười kết quả; DELIVERY_MANIFEST.json bao phủ toàn bộ bàn giao trừ chính nó và cache.
