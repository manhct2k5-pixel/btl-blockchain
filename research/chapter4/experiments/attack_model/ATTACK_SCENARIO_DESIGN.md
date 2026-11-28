# Kịch bản tấn công trước Monte Carlo

## Mục tiêu được chốt trước

Mỗi lượt có một principal tổng hợp làm attacker, một proposal, một cơ chế và một kế hoạch hành động hữu hạn đã khai báo. target_outcome và target_choice thuộc cấu hình trước quyết định, không được chọn lại sau kết quả. Mục tiêu chính là outcome có tấn công đạt target đồng thời khác outcome không tấn công, trong cùng cơ chế và cùng nguồn lực ban đầu.

Không gán vai trò cho ví lịch sử dựa trên VP hoặc choice. Các địa chỉ trong fixture chỉ là mã nhận dạng tổng hợp; không có giao dịch hoặc truy vấn blockchain. Outcome tính toán không là nhãn Governance chính thức hay chứng cứ thực thi.

## Phạm vi đã lập trình

| Hành vi | Quyền và hành động | Mức triển khai |
| --- | --- | --- |
| SWITCH | Attacker điều khiển ví, có quyền snapshot và được thay phiếu; quyết định theo ΔU | Chạy và kiểm |
| BRIBE_E | Đề nghị công khai, bảo chứng toàn nghĩa vụ, người nhận chọn nhận hoặc từ chối | Chạy và kiểm |
| MOBILIZE | Ví tổng hợp chưa vote nhưng có quyền dương khai báo tại snapshot | Chạy và kiểm |
| SPLIT | Một nguồn của attacker chia vào các ví cùng principal trước snapshot, bảo toàn VP | Chạy TW/QV/Capping |
| FLASH | Số dư tạm đã trả, scoring snapshot không đổi | Chặn, không sinh VP |
| HELD_LOAN | Khoản vay tồn tại qua snapshot | Đặc tả yêu cầu, trả NOT_READY |

SPLIT chưa hỗ trợ việc phân bổ tài sản VE sang nhiều ví; không tự đổi quyền của lock đã tồn tại. BRIBE_E, SWITCH và MOBILIZE có thể dùng VE khi có sổ tài sản MANA và lock tổng hợp đầy đủ.

## Đối chứng ghép cặp

Hai nhánh giữ ngân sách principal, sở thích, quyền giả định, snapshot, lịch nền, thông tin ngoại sinh, seed và cơ chế. Nhánh không tấn công thực hiện baseline action plan, không phải một cân bằng đã được chứng minh. Nhánh tấn công chỉ thay các hành động được phép và dòng tiền của chúng.

Trong SPLIT, điểm xuất phát chung là trước phân bổ và snapshot: cùng nguồn W, một nhánh giữ tập trung, một nhánh chia theo partition cố định. Đây không là chia quyền sau khi proposal đã chốt. Các lựa chọn của nguồn vẫn cùng target để cô lập phân bổ, không đồng thời đổi lựa chọn nhằm tạo đáp án mong muốn.

## Phản ứng và lịch

rho được khai báo FIXED_BASELINE_OUTSIDERS_NO_EXTRA_REACTION. Người được mời phản ứng cùng lượt theo utility; người ngoài giữ hành vi nền. Đây là giới hạn mô hình được công bố, không là kết luận người thật không phản ứng trước hối lộ.

Kế hoạch trước snapshot diễn ra trước quyền được chốt. Với các hành động vote, initial ballots xuất hiện tại start+1; công bố/funding phải sau mốc này, phản ứng phải ở giây sau công bố và không sau end. Những người nhận cùng lượt chỉ nhìn cùng trạng thái trước batch. Lỗi chi tiêu quá số dư của một principal làm hủy mọi spender liên quan, không ưu tiên theo dòng CSV.

Thanh toán sau end kiểm hành động và phiếu cuối, không phụ thuộc outcome. Bộ đánh giá chỉ so hai outcome sau quyết định. Hiện chỉ có một lượt phản ứng; chưa có sửa phiếu sau khi thấy phản ứng tập thể.

## Lượt kiểm phần mềm

FIXTURE_CONFIGS.json lưu 22 cấu hình cố định, không lấy mẫu ngẫu nhiên. Chúng chủ ý bao phủ thành công, thất bại, từ chối, hoàn tiền, chia ví và dữ liệu thiếu. Không coi tần suất trong bộ đáp số này là phân phối hành vi thực.
