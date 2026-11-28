# 4.4. Phân tích độ nhạy và giới hạn diễn giải

Mục này khảo sát sự phụ thuộc của kết quả mô phỏng Cấp A vào thành phần tình huống, quyền thông tin, ngân sách, số ví, trần trọng số và trạng thái khóa. Type A tái trọng số các kết quả đã ghép cặp theo world; Type B chạy lại mô hình trên cấu hình biến đổi. Các tỷ lệ là tần suất trong thế giới tổng hợp, không ước lượng xác suất DAO bị tấn công thực tế.

World Type B được tái sử dụng từ 4.3, với seed sinh thực tế **4302027**; con số 4302028 trong đăng ký cũ không được truyền vào bộ sinh. Kiểm toán tái sinh 1.200 world (1.000 MAIN, 200 VE) khớp toàn bộ cấu hình nguồn. Dùng chung world giúp so sánh có ghép cặp, nhưng không tạo các mẫu độc lập mới. Seed bootstrap là 4302029.

Định nghĩa cần phân biệt: world được tạo, cơ hội đủ điều kiện, quyết định thực hiện và policy success. Không đủ điều kiện không được gán thất bại sau thực hiện; tỷ lệ có mẫu số bằng 0 không xác định. Trong MAIN có 282 world SPLIT, trong đó 257 đủ điều kiện và 138 thực hiện. Tỷ lệ policy success trên eligible và tỷ lệ thành công trên attempted trả lời hai câu hỏi khác nhau.

## 4.4.1. Thành phần tình huống và điểm giao

Trên 257 cơ hội SPLIT đủ điều kiện, TW/QV/Capping có 0/19/19 policy success. Trên 452 cơ hội còn lại, số tương ứng là 17/16/17. Đặt p là tỷ trọng SPLIT giả định trong hỗn hợp cơ hội đủ điều kiện. Chênh lệch tỷ lệ QV−TW là:

`Δ(p)=p·19/257−(1−p)·1/452`.

Điểm giao ước lượng là `p*=257/8845≈2,9056%`. Đây là đặc trưng của hai đường ước lượng trong hỗn hợp, không phải ngưỡng phổ quát. Bootstrap 10.000 lần giữ cùng vector kết quả cơ chế của mỗi world, lấy lại mẫu riêng trong hai tầng. Chỉ **75,65%** lần có nghiệm duy nhất trong [0,1]; **24,35%** có nghiệm ngoài miền. Percentile nghiệm đại số trên trục thực là [−12,1456%; 15,3198%]. Giá trị âm là ngoại suy toán học, không phải tỷ trọng SPLIT khả dĩ. Không có cơ sở cho khoảng hẹp [1,8%; 4,5%].

Nếu chỉ giữ nghiệm hợp lệ, percentile là [0%; 15,9330%]; khoảng này có điều kiện và không được trình bày như CI 95% vô điều kiện. Báo cáo ưu tiên chênh lệch tỷ lệ theo p cùng khoảng pointwise ghép cặp: tại p*=2,9056%, chênh lệch QV−TW bằng 0 với khoảng [−1,0062; 0,9271] điểm phần trăm. Tại p=10%, chênh lệch 0,5402 điểm phần trăm với khoảng [−0,4165; 1,4877]. Vì vậy chưa thể kết luận thứ tự chắc chắn đảo chiều đúng ở 2,91%. Toàn bộ lưới và khoảng bất định được lưu trong `DIFFERENCE_POINTWISE_BANDS.csv`; các khoảng không phải dải tin cậy đồng thời.

Capping−TW có đường điểm `p·19/257`, bằng nhau tại biên p=0, không có điểm giao nội miền tương tự QV−TW. Số tổng gần nhau trong OTHER không chứng minh ba cơ chế tương đương về an toàn.

![Chênh lệch tỷ lệ policy success và khoảng percentile pointwise 95% từ bootstrap ghép cặp](DIFFERENCE_POINTWISE_BANDS.png)

Hình 4.4: Trục tung là chênh lệch điểm phần trăm; giá trị dương biểu thị rủi ro policy success mô phỏng lớn hơn TW. Hình lấy trực tiếp từ bảng 204 dòng đã kiểm toán, không ngoại suy ngoài p∈[0,1]. Vùng tô không phải dải tin cậy đồng thời và không phải khoảng tin cậy của p*.

## 4.4.2. Quyền thông tin và chia ví

Đối với kế hoạch SPLIT nhắm proposal, việc phân bổ phải hoàn tất trước snapshot. Nhãn cấu hình “người đề xuất biết trước” trong mã cũ chưa xác minh quyền hay nội dung. Bản kiểm toán cấp một grant **ngoại sinh trong thế giới tổng hợp**, ràng buộc principal, vai trò, nguồn quyền, nội dung kế hoạch và thứ tự biết thông tin–quyết định–phân bổ–snapshot–công bố. Đây không phải nhận dạng người đề xuất thực tế. Grant hiện xác nhận khả thi của kế hoạch cấu hình sẵn; mô hình chưa có bộ tối ưu kế hoạch từ nội dung thông tin riêng.

Với tiền đề thông tin này, các ô informed có 257 eligible, 138 attempted, số policy success TW/QV/Capping là 0/19/19. Không biết kế hoạch trước thì kế hoạch nhắm proposal nói trên không đủ điều kiện; các tỷ lệ với eligible=0 là không xác định. Cấu hình cấm SPLIT cần quy tắc ngoại sinh cụ thể. Phân bổ tổng quát từ trước, không nhắm proposal, **chưa được mô phỏng**; không suy ra nó bất khả thi. Snapshot delay và che phiếu chưa được kiểm nghiệm như biện pháp vô hiệu hóa người nắm kế hoạch từ trước.

| Số ví k | TW success | QV success | Capping success |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 10 | 18 |
| 4 | 0 | 19 | 19 |
| 8 | 0 | 29 | 19 |

Mỗi ô trên cùng 282 world SPLIT, 257 eligible, 138 attempted. TW giữ tổng nguồn VP khi chia các ví cùng lựa chọn. QV căn bậc hai theo ví và capping theo ví có thể tăng tổng điểm khả dụng khi chia tài sản. Các kết quả này không chứng minh TW miễn nhiễm mọi thao túng hoặc QV hoàn toàn vô hiệu trong mọi cấu hình.

## 4.4.3. Trần và ngân sách

| Trần VP/ví | Eligible | Attempted | Capping policy success |
|---:|---:|---:|---:|
| 25.000 | 709 | 388 | 75 |
| 50.000 | 709 | 388 | 59 |
| 100.000 | 709 | 388 | 36 |
| 200.000 | 709 | 388 | 22 |

Trên quần thể này, giảm trần đi cùng số ca policy success tăng. Trần cũng thay đổi trọng số ví phía đối kháng và baseline; không suy ra mọi DAO có trần thấp đều kém an toàn. Tương tác số ví–trần cho k1 là 0/0/0/0, k2 là 35/28/18/4, k4 và k8 cùng 52/40/19/4 theo thứ tự bốn trần. Vì vậy số ví và trần cần được xét cùng nhau.

So với trần 100.000, baseline không tấn công đổi outcome ở 83/52/66 world khi dùng trần 25.000/50.000/200.000; nhánh có tấn công đổi ở 88/59/68 world. Đây là thay đổi cả hệ trọng số, không chỉ riêng năng lực attacker. Bảng nguồn: `CAPPING_BASELINE_CHANGE_AUDIT.json`.

| Hệ số ngân sách | Eligible | Attempted | TW | QV | Capping |
|---|---:|---:|---:|---:|---:|
| 0,5× | 669 | 371 | 15 | 33 | 34 |
| 1× | 709 | 388 | 17 | 35 | 36 |
| 1,5× | 719 | 394 | 19 | 37 | 38 |
| 2× | **733** | **401** | **20** | **38** | **39** |

Tại 2×, tỷ lệ trên eligible là 2,7285%/5,1842%/5,3206%; tỷ lệ trên attempted là 4,9875%/9,4763%/9,7257%. Con số 745 trong bản thảo cũ phải sửa thành 733. Khi ngân sách thay đổi, tập đủ điều kiện cũng thay đổi; không xem mọi chênh lệch tỷ lệ là hiệu ứng trên một tập eligible cố định.

## 4.4.4. Vote-Escrow

Ba ô cũ chỉ thay thời hạn CREATE thành `end=create+f·Tmax`, f=0,25/0,5/1, giữ nguyên số tài sản khóa. Do CREATE xảy ra trước snapshot 10 giây, thời gian còn lại thực là `f·Tmax−10`, không đúng bằng f·Tmax. Mặc dù đăng ký có tỷ lệ tài sản khóa, mã cũ chưa khảo sát chiều đó.

Mỗi ô có 200 world, 128 eligible, 61 attempted, **7/128=5,46875%** policy success, trong khi 4.3 có **6/128=4,6875%**. Đây là hai trạng thái khóa khác nhau: thời hạn dị biệt ban đầu được thay bằng thời hạn chung. Các factor chung dương có thể triệt tiêu trong so sánh đa số không quorum, giải thích vì sao ba ô thời hạn cho kết quả giống nhau; điều này không chứng minh VE không nhạy nói chung. Đối chiếu từng world, trạng thái khóa, outcome và hành vi được cung cấp trong `VE_WORLD_CHANGE_AUDIT.csv` và báo cáo VE riêng.

Ở mỗi ô, 15 world đổi outcome nền và 16 world đổi outcome sau hành động; phản ứng và quyết định attacker không đổi. Chỉ **VE_0022 (MOBILIZE)** tăng policy success: baseline vẫn REJECTED, nhánh có huy động đổi sang ACCEPTED do thay trọng số tương đối; không có ca mất success. Đây là nguyên nhân chính xác của 6→7, không phải tác tử thực hiện thêm hành động.

Đợt kiểm toán đăng ký riêng phép bổ sung sáu ô: tỷ lệ thời gian còn lại khả thi tối đa 0,25/0,5/1 và tỷ lệ MANA khóa 0,5/1, trên cùng 200 world. Quy tắc thời gian giới hạn tổng kỳ khóa và xác định từ snapshot. Kết quả bổ sung được lưu riêng, không thay ba ô cũ hay số liệu 4.3; kết luận chỉ áp dụng phép co giãn đồng nhất này. Không coi việc loại tình huống khỏi tập khả thi là VE đã đánh bại mọi tấn công ngắn hạn.

Cả sáu ô bổ sung đã chạy, mỗi ô có 128 eligible, 61 attempted và 7 policy success; 1.200 dòng nguồn nằm trong `VE_SUPPLEMENT_WORLD_RESULTS.csv`. Kết quả này chưa khảo sát phân bố amount/thời hạn dị biệt nội sinh giữa các nhóm tác tử.

## 4.4.5. Kiểm chứng và giới hạn

Hồ sơ kiểm toán cung cấp bảng đối chiếu toàn bộ 56 ô, bản xuất Type B theo world, hợp đồng, seed, bootstrap draws, kiểm thử và SHA-256 nguồn trước/sau. Dữ liệu kiểm toán sửa ngữ nghĩa không hành động: success chưa xác định, NOT_EXECUTED, baseline được tally thật; chi phí USD và thực thi quản trị on-chain không được suy ra. Số kiểm thử thực tế và tình trạng hoàn tất được ghi trong `TEST_QUALITY_AND_EXECUTION.md` và `SENSITIVITY_AUDIT_FINAL_REVIEW.md`.

Đã hoàn tất **56/56 ô khớp JSON/CSV gốc** từ **27.034 dòng world**, cộng 1.200 dòng VE bổ sung riêng. Kiểm chứng cuối đạt **443/443 bài**; hash của **1.759 tệp cũ** không thay đổi. Quy ước null, đơn vị và khóa ghép cặp được ghi trong `WORLD_DATA_DICTIONARY.md`.

Hiệu quả phòng thủ phụ thuộc quần thể, ngân sách, thời gian, thông tin và luật hành vi. Gộp danh tính, hạn chế chia nguồn hoặc các quy tắc thời gian là hàm ý thiết kế cần kiểm chứng thêm, chưa phải khuyến cáo triển khai tuyệt đối cho Decentraland. Những hạn chế quan trọng còn lại là phân bổ tổng quát chưa triển khai, thông tin được cấp ngoại sinh, và VE bổ sung chỉ dùng co giãn chung. Mục này không mở rộng sang 4.5.
