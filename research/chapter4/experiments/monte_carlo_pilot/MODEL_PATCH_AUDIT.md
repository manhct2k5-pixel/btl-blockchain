# Bản sửa mô hình có phiên bản

ATTACK_MODEL_PILOT_V2 được triển khai trong pilot_patch_v2.py dưới dạng lớp hợp đồng kết quả bao quanh simulate V1. Không ghi đè attack_model/, các fixture 22 trường hợp, mã cơ chế hoặc kết quả cũ. PROTECTED_INPUTS.json giữ 1.609 checksum trước nhiệm vụ.

## Thành công và việc tự chọn không làm

V1 trả success=False ở một số nhánh không có attempt, có thể làm bộ tổng hợp nhầm chúng với thất bại. V2 đặt success=None cho mọi nhánh attempted=False. Điều kiện thành công của lượt đã thực hiện không đổi: outcome có hành động đạt target đã định và khác nhánh không hành động.

policy_success tách riêng: False cho cơ hội khả thi nhưng attacker tự chọn không làm; bằng success cho attempt có outcome rõ; None cho INFEASIBLE, NOT_READY hoặc outcome chưa rõ. Thống kê failed attempts chỉ đếm attempted=True và success=False. N_eligible giữ lượt tự từ chối khi tính kết quả chính sách.

Kiểm hồi quy trên toàn fixture xác nhận không đổi outcome, response, tiền hoặc events. V2 chỉ sửa nhãn success khi chưa thực hiện, bổ sung policy_success và chuẩn hóa các trường thời gian.

## Thời gian có mốc hoàn tất theo họ

| Họ | Mốc hoàn tất lấy từ events | Fixture: quyết định / hoàn tất |
| --- | --- | --- |
| SPLIT | PRE_SNAPSHOT_FIXED_SOURCE_PARTITION | 1 / 2 giây |
| SWITCH | OWN_CONTROLLED_BALLOT_ACTION | 1 / 1 giây |
| MOBILIZE | SIMULTANEOUS_RESPONSE_ATOMIC_BATCH | 1 / 1 giây |
| BRIBE_E | VERIFY_FINAL_ACTION_PAY_AND_REFUND | 1 / 79 giây |

BRIBE_E được định nghĩa hoàn tất khi giao thức đã kiểm phiếu, chi tiền và hoàn phần dư. ballot_response_completed_at vẫn giữ mốc bỏ phiếu sớm hơn. Thời điểm hoàn tất BRIBE_E trùng thời điểm đánh giá trong lịch này vì có sự kiện settlement ở đó, không vì lấy final evaluation thay cho mọi hành động.

time_to_decision dùng context quyết định/response đã khai báo tại decision_at trừ published_at. Nó không phải thời gian CPU hoặc thời gian suy nghĩ đo được. Attacker của lõi V1 chọn công bố/tài trợ tại published_at; trường attacker_offer_decision_at giữ riêng mốc đó để không đồng nhất với quyết định hành động/response được lập lịch.

time_to_action_completion lấy timestamp của đúng loại sự kiện, không suy từ kết quả. time_to_final_evaluation giữ end+1−published_at. Khi không thực hiện, các khoảng thời gian hành động để null. first_target_time vẫn null. Mọi giây là thời gian kịch bản, không là latency blockchain.

## Kiểm chứng

30 bài mới kiểm hai bản sửa, ngân sách/quyền/thời gian, sinh world, seed và metric; 337 bài cũ cũng đạt. Có test riêng cả bốn họ. V2 tiếp tục dùng QV_NUMERIC_TYPED_CACHE_V2 cho đường mới; helper QV cũ giữ nguyên. Không cần sửa các kiểm thử cũ để đạt kết quả.
