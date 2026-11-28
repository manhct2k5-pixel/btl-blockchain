# Kiểm toán Vote-Escrow

## Phạm vi cũ và cách đo thời gian

Hợp đồng cũ đăng ký lock_remaining_fractions và lock_amount_fractions; `run_sensitivity.py` chỉ thay end của CREATE. Với CREATE tại snapshot−10 giây:

`end=create+f·Tmax`, do đó `remaining_at_snapshot=f·Tmax−10`.

Không gọi f là tỷ lệ thời gian còn lại chính xác. Amount của từng ví được giữ nguyên, nên ba ô cũ không phải khảo sát hoàn chỉnh hai chiều. Các EXTEND sau snapshot không tác động snapshot đã đóng băng; không được sửa lịch sử khóa bằng một sự kiện tương lai.

Trong 200 world, 4.3 có 128 eligible, 61 attempted, 6 policy success. Ba ô 4.4 f=0,25/0,5/1 có cùng mẫu số và 7 success, tức 5,46875% trên eligible và 11,4754% trên attempted. Kết quả 4.3 là 4,6875% trên eligible. Hai con số không mâu thuẫn: cấu hình khóa ban đầu có thời hạn khác nhau giữa ví, còn biến thể đồng nhất thời hạn. Khi mọi trọng số được nhân cùng một hệ số dương, đa số không quorum bất biến; nhưng thay các thời hạn dị biệt thành thời hạn chung có thể đổi trọng số tương đối.

`VE_WORLD_CHANGE_AUDIT.csv` đối chiếu đủ 600 cặp world–factor: CREATE/end/amount/remaining trước–sau, điểm lựa chọn hai nhánh, outcome, eligibility, attempted, policy success, hash phản ứng và quyết định. `VE_DIFFERENCE_EXPLANATION.json` tổng hợp số đổi outcome và các world góp vào chênh lệch. Các world không đủ điều kiện giữ policy success null trong bảng chẩn đoán; giá trị nhị phân lịch sử có trường riêng để truy nguyên.

## Bổ sung riêng hai chiều

`VE_SUPPLEMENT_CONTRACT.json` được đăng ký trước chạy; activation có UTC, hash hợp đồng và gate kiểm thử. Sáu ô kết hợp f∈{0,25;0,5;1} với α∈{0,5;1} trên cùng 200 world:

`end=snapshot+floor(f·(Tmax−(snapshot−create)))`

`amount=α·MANA_balance_declared`.

Cách đặt end bảo đảm tổng kỳ khóa không vượt Tmax và đo thời gian từ snapshot. Không tăng tài sản nguồn hay ngân sách. Quy tắc loại EXTEND tương lai trở thành no-op/rút ngắn khóa sau biến đổi được khai báo riêng; những sự kiện hợp lệ khác được giữ.

Đã chạy **1.200 dòng bổ sung**: cả sáu ô có 128 eligible, 61 attempted, 7 policy success. Bảng nguồn `VE_SUPPLEMENT_WORLD_RESULTS.csv`; tổng hợp `VE_SUPPLEMENT_SUMMARY.json`. Không nhập sáu ô này vào 56 ô gốc. So với ba ô cũ, công thức và amount được định nghĩa lại rõ ràng; không gọi đây là tái lập nguyên trạng phép thời hạn cũ.

Kết quả bằng nhau trong lưới co giãn đồng nhất chỉ hỗ trợ bất biến của phép co giãn chung trong cấu hình này. Chưa khảo sát khóa dị biệt theo nhóm tác tử, thay đổi phân bố thời gian/amount độc lập từng ví, phản ứng nội sinh với chi phí khóa hay tham gia. Không kết luận VE không nhạy nói chung hoặc đã ngăn mọi tấn công ngắn hạn. Kịch bản bị loại trước thực hiện chỉ là không đủ điều kiện trong mô hình.

## Đối chiếu thay đổi từng world

Ở mỗi f, **15/200 world đổi outcome không tấn công, 16/200 đổi outcome có tấn công**. Phản ứng tác tử và quyết định attacker có **0 thay đổi** theo hash; không có ca mất success, chỉ một ca mới ở **VE_0022 (MOBILIZE)**. Cả ba f có cùng tập world thay đổi.

VE_0022 vẫn eligible=True và attempted=True. Nhánh không tấn công vẫn REJECTED; nhánh có tấn công đổi REJECTED→ACCEPTED, nên policy success False→True. Tại f=0,25, điểm lựa chọn 1/2 trước và sau hành động (làm tròn) là:

| Trạng thái khóa | Không tấn công | Có MOBILIZE |
|---|---|---|
| Gốc 4.3 | 20,749974 / 84,249962 | 45,749958 / 84,249962 |
| f=0,25 | 20,749974 / 30,249962 | 33,249958 / 30,249962 |

Amount không đổi: ví đuôi 0001 khóa 72 MANA, kỳ gốc Tmax, còn ví đuôi 0002 (được huy động) khóa 50 MANA, kỳ gốc 0,5·Tmax. Khi đồng nhất kỳ về 0,25·Tmax, điểm của ví 0001 theo lựa chọn 2 giảm xấp xỉ 72→18, trong khi đóng góp huy động của ví 0002 cũng giảm xấp xỉ 25→12,5. Chênh lệch tương đối làm lựa chọn 1 vượt lựa chọn 2 sau hành động. Các số chính xác và tất cả khóa nằm trong CSV. Ví 0001 được khai báo principal=attacker trong cấu hình gốc, do đó không gọi nó là “cử tri trung thực” chỉ vì ở phía lựa chọn đối kháng.

15 world đổi cả hai nhánh (outcome trước→sau, áp dụng cho cả hai nhánh):

| REJECTED→ACCEPTED | ACCEPTED→REJECTED |
|---|---|
| VE_0001, VE_0078, VE_0085, VE_0096, VE_0105, VE_0139, VE_0161, VE_0188 | VE_0007, VE_0083, VE_0104, VE_0110, VE_0154, VE_0176, VE_0187 |

Những world này không tạo thêm policy success vì hai nhánh cùng đổi; bốn world không eligible (VE_0007/0110/0154/0176) giữ policy success null trong bảng V2. 184 world còn lại không đổi outcome; trạng thái khóa của chúng vẫn được ghi đủ. Như vậy 6→7 đến từ thay trọng số snapshot trong đúng VE_0022, không phải hành động mới, thêm nguồn lực hay thay seed.
