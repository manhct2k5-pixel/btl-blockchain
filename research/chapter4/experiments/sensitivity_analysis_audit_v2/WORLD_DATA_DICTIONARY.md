# Quy ước dữ liệu world

Khóa duy nhất: experiment_name + factor_name + factor_value + mechanism + world_id. World lặp lại giữa các ô là ghép cặp có chủ đích; không cộng số dòng thành kích thước mẫu độc lập.

| Nhóm trường | Ý nghĩa |
|---|---|
| world_id, replicate_id, family | Định danh world nguồn, chỉ số lặp và loại tình huống tấn công |
| actual_master_seed, world_seed | Seed nguồn world thực 4302027; seed mô hình dẫn xuất trong config |
| source_world_hash, parameter_input_hash | Hash cấu hình gốc và cấu hình sau biến đổi; dùng JSON canonical của mã kiểm toán |
| information_condition | Điều kiện kịch bản được truyền vào. Ngoài SPLIT, điều kiện mặc định informed không cấp quyền nào; xem information_authorization=NOT_APPLICABLE_NON_SPLIT |
| information_authorization, grant_hash | Kết quả kiểm tra quyền và hash grant ngoại sinh; không phải xác minh danh tính thực |
| eligible | True: kế hoạch khả thi theo giả định; False: không khả thi; rỗng: chưa sẵn sàng đặc tả |
| attempted | Tác tử đã quyết định và thực hiện hành động mô phỏng |
| success | Kết quả hành động đã thực hiện; rỗng khi không thực hiện/không xác định |
| policy_success | Chỉ tiêu tấn công làm đổi baseline sang mục tiêu theo định nghĩa nguồn; ngoài eligible để rỗng. Từ chối hành động trong tập eligible vẫn là policy success=False, không phải attempted failure |
| execution | NOT_EXECUTED hoặc SIMULATED_ACTION_COMPLETED; không biểu thị governance thực thi on-chain |
| governance_execution | UNKNOWN_NOT_INFERRED trong toàn bộ mô phỏng |
| no_attack_outcome, attack_outcome | Outcome cặp cùng world; khi không hành động hai nhánh dùng cùng tally nền |
| weight_unit, source_vp, options_json | Đơn vị điểm theo cơ chế khác với nguồn VP; không cộng SQRT_CREDIT_POINT với TOKEN_VP hoặc VE điểm khóa |
| paid, external_fees, refund, peak_escrow, cash_expense | Các thành phần sổ nguồn lực tiền mô hình; hoàn trả/escrow không đồng nhất chi phí ròng. Không quy đổi trực tiếp sang token/VP hay USD |
| opportunity_utility, capital_utility | Chi phí theo đơn vị lợi ích khai báo, không cộng trực tiếp với tiền nếu chưa áp dụng hệ số chuyển đổi của config |
| time_to_decision, time_to_action_completion, time_to_final_evaluation | Khoảng thời gian theo lịch sự kiện/quyết định khai báo của mô hình, đơn vị giây; không phải thời gian CPU hay thời gian giao dịch blockchain thực. Không có hành động thì không có thời gian hoàn tất hành động |
| actual_usd_cost | Luôn rỗng vì không có dữ liệu chi phí USD thực |
| unknown_state | Chưa xác định eligible hoặc đã thực hiện nhưng chưa xác định success. Không hành động có success không áp dụng, không bị biến thành unknown attempted outcome |
| responses_hash, attacker_decision_hash | Kiểm tra hành vi/quyết định có thay đổi giữa trạng thái khóa hay không; nội dung nguồn 4.3 nằm trong MC_RESULT_DETAILS.json |
| model_version, evidence, parameter_semantics | Phiên bản wrapper kiểm toán, nhãn giả định tổng hợp và quy tắc biến đổi cụ thể |

CSV dùng chuỗi True/False và trường rỗng cho null. Không ép trường rỗng thành False hoặc 0 khi nhập pandas/Excel. Các tỷ lệ phải dùng đúng mẫu số eligible hoặc attempted; nếu mẫu số bằng 0, báo không xác định. Chỉ tiêu policy success và success sau hành động cần giữ riêng, kể cả khi tổng số bằng nhau trong cấu hình đang xét.
