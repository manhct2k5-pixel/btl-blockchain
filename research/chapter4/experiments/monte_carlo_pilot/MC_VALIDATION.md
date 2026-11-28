# Kiểm thử và kiểm chứng pilot

## Cổng trước chạy

Verifier chạy toàn bộ các bộ kiểm trước khi ghi PILOT_GATE.json. run_pilot.py từ chối chạy nếu code hash hoặc contract hash khác gate. MC_EXPERIMENT_CONTRACT.json được khóa trong DESIGN_FREEZE.json trước lần pilot đầu tiên.

Đã đạt **367 bài**, không lỗi hoặc thất bại:

| Bộ kiểm | Số bài |
| --- | ---: |
| Pilot/V2 mới | 30 |
| Attack model cũ | 50 |
| Khởi tạo | 33 |
| Hành vi | 49 |
| Token-Weighted | 31 |
| QV | 32 |
| VE/Capping | 52 |
| Baseline | 45 |
| Chương 3 biên VP | 27 |
| Chương 3 điểm tới hạn | 18 |

## Các bất biến đã kiểm

1. SPLIT bảo toàn tổng registry VP; MOBILIZE chỉ tăng phần tham gia trong registry đã có.
2. Alias dùng chung principal và một ngân sách, không tạo tiền theo ví.
3. Không dùng khoản hối lộ tương lai trả phí hiện tại.
4. Tiền paid và external fees ghi một lần; hoàn vốn không giảm chi phí giả tạo.
5. Deadline và quyền snapshot tiếp tục chặn hành động.
6. Views không có final outcome hoặc hành động đồng lượt của người khác.
7. Nhánh không tấn công không lấy từ kết quả có tấn công; outcome của fixture cũ giữ nguyên.
8. Target cố định từ hợp đồng, không chọn lại theo kết quả.
9. NOT_READY không trở thành thất bại.
10. Không attempt có success=null; tự từ chối chỉ có policy_success=False.
11. Bảo chứng dùng tổng nghĩa vụ tối đa, không dùng expected payment.
12. Sổ liquid+escrow+fees và chuyển giao giữa principal bảo toàn.
13. VE dùng MANA-first và lock snapshot, QV dùng cache typed V2, cap không phân bổ lại dư.
14. Cùng seed sinh cùng world/kết quả.
15. Đảo thứ tự cơ chế không làm thay đổi world hoặc RNG.
16. Miền dữ liệu hữu hạn; VP/tiền không âm, utility có thể âm trong miền đã công bố.
17. Seed/contract/distribution/input/code hashes được lưu; tham số dùng đúng cấu hình đã khóa.
18. Các fixture và thư mục cũ không ghi đè; 1.609 checksum cũ giữ nguyên.

## Tái lập toàn pilot

Lượt chính và replay dùng cùng 120 world, replay đảo thứ tự cơ chế. Tám tệp trong RESULT_MANIFEST.json giống byte: CSV từng lượt, worlds, details, seeds, summary, paired comparisons, code manifest và run metadata. Nhật ký UTC/thứ tự thực thi tách riêng nên được phép khác; không dùng nó như thời gian hành động kịch bản.

Mọi world qua parse schema và feasibility check. Không rút thay world không khả thi. Kết quả có đủ tự từ chối, phản ứng từ chối, trả tiền nhưng thất bại và outcome đổi. Những hiện tượng này được giữ theo cấu hình đầu tiên, không thay seed để bổ sung.

Các kiểm bảo toàn và nguồn được xác nhận lại trên toàn 320 dòng, không chỉ lấy một fixture làm bằng chứng. FINAL_QA.json ghi kiểm cuối về mẫu số, thời gian lấy từ đúng event, null, khóa hash và số world duy nhất.

## Phạm vi chứng minh

Kiểm phần mềm và tái lập không chứng minh dữ liệu đầu vào đại diện người dùng Decentraland. Các bộ cũ chạy tiến trình độc lập để giữ trạng thái cache riêng; tính ổn định của đường QV mới còn được kiểm trong các lượt pilot cùng tiến trình. Không sửa code/test cũ để làm chúng đạt.

Đã chạy Monte Carlo pilot Cấp A, chưa chạy Cấp B, độ nhạy hoặc hàng nghìn world. Các lượt replay không tạo thêm mẫu độc lập. Không có giao dịch blockchain.
