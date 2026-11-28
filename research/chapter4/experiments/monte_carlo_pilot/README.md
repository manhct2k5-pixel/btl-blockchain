# Monte Carlo pilot cho mục 4.3

Đọc [bản thảo khoa học](CH4_4_3_PILOT_DRAFT.md), [bảng kết quả](MC_PILOT_SUMMARY.md), [so sánh ghép cặp](MC_MECHANISM_COMPARISON.md) và [mức sẵn sàng](MC_READINESS_REVIEW.md).

Đã chạy pilot Cấp A: **100 world TW/QV/Capping ghép cặp và 20 world VE riêng**, tạo 320 dòng cơ chế. Đây là mô hình tổng hợp theo giả định đã khóa, chưa hiệu chỉnh hành vi Decentraland. Không có blockchain transaction, độ nhạy hoặc đợt 4.612 world.

## Tái lập

Python 3.11 trở lên, thư viện chuẩn, cần workspace đầy đủ. Lượt kiểm thực tế dùng Python 3.12.10. Chạy tại D:\BTL_Blockchain:

~~~powershell
python chapter4/experiments/monte_carlo_pilot/verify_pilot.py
~~~

Lệnh chạy 367 bài kiểm của mười bộ trước pilot, ghi gate gắn code/contract hash, chạy đúng 100+20 world và replay với thứ tự cơ chế đảo ngược. Tám kết quả phải giống byte. Replay không được tính thêm vào 120 world độc lập.

Chỉ chạy lại khi gate còn khớp:

~~~powershell
python chapter4/experiments/monte_carlo_pilot/run_pilot.py
~~~

--output chỉ nhận thư mục con của nhiệm vụ; --reverse-mechanisms phục vụ kiểm thứ tự. Mã từ chối gate cũ hoặc contract khác checksum. Không chạy lại prepare_pilot.py; ảnh chụp nguồn và thiết kế đã đóng băng, script từ chối ghi đè.

Không dùng runner cũ để tạo pilot và không ghi kết quả vào attack_model/ hoặc cơ chế cũ. Sau thay mã cần chạy lại verifier; thay phân phối cần hợp đồng nghiên cứu mới, không coi là tái lập lần này.

## Tệp

| Nhóm | Tệp |
| --- | --- |
| Sửa mô hình | pilot_patch_v2.py, MODEL_PATCH_AUDIT.md |
| Bộ sinh | world_generator.py, MC_SCENARIO_DESIGN.md, MC_RANDOM_GENERATOR.md |
| Phân phối khóa | MC_EXPERIMENT_CONTRACT.json, DESIGN_FREEZE.json, MC_ASSUMPTION_REGISTER.md |
| Đầu vào và seed | WORLDS.json, SEEDS.json |
| Từng lượt | MC_PILOT_RESULTS.csv, MC_RESULT_DETAILS.json |
| Tổng hợp | MC_SUMMARY.json, PAIRED_COMPARISONS.json, RUN_METADATA.json |
| Kiểm | tests/, VERIFICATION.json, PILOT_GATE.json, *_TEST_LOG.txt, FINAL_QA.json |
| Nhật ký/checksum | EXECUTION_LOG.json, CODE_MANIFEST.json, RESULT_MANIFEST.json, DELIVERY_MANIFEST.json, PROTECTED_INPUTS.json, READING_INDEX.json |

## Đọc CSV

Khóa duy nhất là world_id,mechanism. input_hash riêng cho config cơ chế, shared_world_hash chung cho ba nhánh MAIN. Registry source VP tách với VP tham gia: MOBILIZE có thể tăng participating VP bằng quyền đã có mà không tạo nguồn mới.

success để trống khi không attempt; policy_success=False cho cơ hội tự từ chối. INFEASIBLE/NOT_READY không tự trở thành thất bại. Các mẫu số, unknown và khoảng Wilson trong MC_SUMMARY.json có định nghĩa ở MC_PILOT_SUMMARY.md.

time_to_decision, time_to_action_completion và time_to_final_evaluation là giây kịch bản của lượt thực hiện. completion_event chỉ sự kiện thật được dùng; BRIBE_E bao gồm settlement. first_target_time vẫn trống, không suy từ outcome cuối.

weight_unit tách VP, điểm căn và điểm VE. Gini/HHI theo ví có ballot cuối và theo principal tổng hợp không là số đo người thật hoặc toàn eligible. paid/fees/peak/refund dùng TEST_COIN; cost utility không là USD. MC_RESULT_DETAILS.json giữ views, responses, events và từng tài khoản để kiểm không đếm trùng.

Monte_Carlo=True trong kết quả pilot nói nguồn world được rút ngẫu nhiên. decision_rng_used=False nói phản ứng theo utility là xác định khi world đã có. Các fixture cũ vẫn mang Monte_Carlo=False và không bị sửa.

RESULT_MANIFEST.json bao phủ tám tệp ổn định. EXECUTION_LOG.json có UTC và thứ tự thực thi thực, được phép khác ở replay; không dùng thời gian máy đó làm latency kịch bản. DELIVERY_MANIFEST.json bao phủ bàn giao trừ chính nó và cache.
