# Chuẩn bị mục 4.3: mô hình tấn công

Đọc [bản thảo](CH4_4_3_PREPARATORY_DRAFT.md), [rà soát mức sẵn sàng](ATTACK_MODEL_REVIEW.md), [kiểm chứng](ATTACK_VALIDATION.md) và [kế hoạch Monte Carlo](MONTE_CARLO_EXPERIMENT_PLAN.md).

Triển khai mô hình nhỏ tổng hợp với SWITCH, BRIBE_E, MOBILIZE và SPLIT trước snapshot. Flash loan trực tiếp không tạo VP được đánh dấu không khả thi; khoản vay qua snapshot chưa triển khai. Không có giao dịch blockchain, ví lịch sử bị gán attacker hoặc Monte Carlo quy mô lớn.

## Tái lập

Python 3.11 trở lên, thư viện chuẩn, cần workspace đầy đủ. Chạy tại D:\BTL_Blockchain:

~~~powershell
python chapter4/experiments/attack_model/technical_gate.py
python chapter4/experiments/attack_model/verify_attack_model.py
~~~

Lệnh đầu kiểm chín điều kiện kỹ thuật và hash patch. Lệnh sau chạy 337 bài của chín bộ kiểm, xuất 22 fixture hai lần và so tám tệp kết quả với replay/. Các fixture còn được chạy xen kẽ trong cùng tiến trình để kiểm cache. Những lần chạy lặp đó là kiểm tính quyết định, không phải lấy mẫu Monte Carlo.

Chỉ xuất lại fixture sau khi gate đã đạt:

~~~powershell
python chapter4/experiments/attack_model/run_attack_validation.py
~~~

Output chỉ được ghi trong thư mục nhiệm vụ hoặc thư mục con qua --output. Không chạy lại prepare_inputs.py vì ảnh chụp nguồn đã đóng băng và script từ chối ghi đè. Không cần mạng để chạy kiểm/fixture.

## Thành phần

| Nhóm | Tệp |
| --- | --- |
| Kịch bản và hành vi | ATTACK_SCENARIO_DESIGN.md, ATTACK_AGENT_MODEL.md, BRIBERY_AND_RESPONSE_MODEL.md |
| Nguồn lực và kết nối | RESOURCE_AND_BUDGET_MODEL.md, MECHANISM_INTEGRATION.md |
| Schema và đo lường | ATTACK_INPUT_CONTRACT.md, SUCCESS_AND_METRICS.md |
| Thiết kế thực nghiệm | MONTE_CARLO_EXPERIMENT_PLAN.md, MC_READINESS.json |
| Lõi và fixture | attack_core.py, fixtures.py, metrics.py |
| Bản vá có phiên bản | qv_numeric_v2.py, PATCH_IMPACT.json, TECHNICAL_GATE.json |
| Đầu vào/output | FIXTURE_CONFIGS.json, FIXTURE_RESULTS.json, VALIDATION_RESULTS.csv, METRIC_ACCOUNTING.json |
| Kiểm chứng | VERIFICATION.json, SUMMARY.json, *_TEST_LOG.txt, TECHNICAL_GATE_LOG.txt |
| Nguồn và tái lập | PROTECTED_INPUTS.json, READING_INDEX.json, COMPARISON_CONTRACT.json, RESULT_MANIFEST.json, DELIVERY_MANIFEST.json, FINAL_QA.json |

simulate(config) nhận đúng schema 4.3-attack-v1. Thiếu tiền/utility/quyền không được thay bằng 0. Các fixture được viết cố định trong fixtures.py; không có lớp tự tìm đề nghị hoặc chọn target sau khi biết outcome. Tất cả chi phí là TEST_COIN hoặc utility khai báo, không là USD hoặc tiền thực.

FIXTURE_RESULTS.json giữ views, response, ledger, event phase, hai nhánh outcome và số đo. VALIDATION_RESULTS.csv là bảng tóm tắt, không phải tập tấn công lịch sử. METRIC_ACCOUNTING.json chứa các tỷ phần để kiểm công thức; không báo chúng như xác suất thực hoặc suy hiệu quả phòng thủ.

COMPARISON_CONTRACT.json tham chiếu cả ba hợp đồng cơ chế cũ bằng SHA256 và ghi patch prospectively. QV formula V1 giữ nguyên, chỉ implementation mới dùng cache có kiểm kiểu trước lookup. Helper cũ vẫn giữ nguyên; không gọi bản vá này là đã sửa toàn bộ workspace.

RESULT_MANIFEST.json bao phủ tám kết quả tái lập; DELIVERY_MANIFEST.json bao phủ bàn giao trừ chính nó và cache. Sau khi chỉ sửa văn bản, manifest bàn giao cần cập nhật; sau khi sửa mã hoặc fixture phải chạy lại gate/verify và kiểm hash.

MC_READINESS.json hiện NOT_READY_FOR_CALIBRATED_MONTE_CARLO. Cỡ mẫu dự kiến 4.612 world cho một tỷ lệ nhị phân theo điều kiện đã ghi là phép tính thiết kế, không phải lệnh chạy. Trước triển khai thực nghiệm cần chốt distributions, tham số hành vi và kinh tế, tính khả thi bảo chứng/vay cùng quy tắc phản ứng phụ thuộc cơ chế.
