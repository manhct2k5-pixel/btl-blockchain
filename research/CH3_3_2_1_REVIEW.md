# Rà soát khoa học mục 3.2.1

Ngày: 18/11/2026. Rà soát đặc tả và các chứng minh trên giấy; không chạy ABM, Monte Carlo hoặc thử tấn công. Những kết luận dưới đây không xác nhận đã có hối lộ trong Decentraland.

## 1. Phạm vi và cách kế thừa

Đã đọc 11 tài liệu được yêu cầu của 3.1.1, 3.1.2 và Baseline, cùng dữ liệu/mã nguồn cần thiết. Không viết lại định nghĩa tác tử hoặc sửa các tài liệu cũ. Các biến a0, ΔU, b_i(t), B_i, C, T_in/T_out, D, F và snapshot giữ nguyên ý nghĩa.

Mô hình chính là trò chơi tuần tự A đưa đề nghị trước, nhiều người nhận có thể hành động đồng thời ở lượt sau. Có ba trò chơi riêng theo mức cam kết; các kết quả không bị gộp thành một “cân bằng hối lộ” chung.

## 2. Ma trận rà soát yêu cầu

| Tiêu chí | Kết quả ở mức đặc tả | Căn cứ và giới hạn |
|---|---|---|
| Phục vụ RQ2 | Có | Chấp nhận dựa phần bù λη so với d; A dựa ΔU và F |
| Nash được định nghĩa đúng | Có | E1 kiểm mọi lệch đơn phương trong tập hành động được công bố |
| Trò chơi tuần tự có SPNE | Có phân tích và chứng minh có điều kiện | Phản ứng sau mọi h, kể cả off-path và ∅; kiểm tối ưu A ở gốc |
| Cần phân biệt đồng thời và tuần tự | Đã phân biệt | Không giải ngược từng người trong trò chơi con đồng thời |
| Payoff hai bên có riêng | Có | V_A, V_i, λ_A, λ_i và sở thích khác; không dùng chung B |
| Kế thừa 3.1.1 về ε | Có giới hạn rõ | Exact Nash là mốc ε=0; ε>0 không tự là Nash chính xác |
| Không đếm trùng chi phí | Đã kiểm logic | η ở T; phí và cơ hội ở C; D độc lập chưa nằm trong khoản khác |
| Không tạo VP mới | Có ràng buộc | F kiểm quyền; thêm người vote khác chuyển phiếu; snapshot cố định |
| Công khai không đồng nghĩa đáng tin | Đã tách E/P/U | P có lượt A trả/bội ước; U không ràng buộc choice sau khi trả |
| Không tự gán xác suất chấp nhận | Không gán | Phản ứng từ payoff; α là hỗn hợp giải từ ví dụ ký hiệu, không là tham số thực nghiệm |
| Tách thắng phiếu và thực thi | Có | Gov tính y; e riêng trong z, p_exec riêng nếu mô hình có nguồn |
| Không dùng C như kiểm định hành vi | Có | Giữ giới hạn mẫu outcome-selected và information set |
| Có nhận diện không duy nhất/không thuần | Có | Ví dụ phối hợp có hai NE thuần; ví dụ E6 không NE thuần, có NE hỗn hợp |
| Không chứng minh quá mức | Có phạm vi rõ | Kết quả của trò chơi rút gọn, không phải toàn DAO hoặc chống lệch liên minh |
| Chưa lấn sang 3.2.2/3.3/Chương 4 | Đúng phạm vi | Không xây đường vay, tính tiền/VP lật đề xuất thật, mô phỏng hoặc kết quả phòng thủ |

## 3. Kiểm chứng logic của các kết quả

### 3.1. Người nhận

Lấy hiệu payoff đúng tại cùng h và x_-i cho λ_iη_i−d_i. Tại bằng 0, hai hành động cùng tối ưu. Không thay điều kiện yếu bằng nghiêm ngặt mà không nói quy tắc hòa. d_i có thể đổi khi người khác đổi hành động, nên không mặc định chỉ cần trả vượt một “giá cá nhân” là cả nhóm phối hợp.

Từ chối đề nghị tại h khác việc chưa từng có đề nghị. Phí sunk của việc A công bố h không thể được thu lại khi R từ chối. Những phản ứng/tổn thất công khai khác phải ở V(h,x), không được bỏ để làm lời đề nghị trông có lợi.

### 3.2. Một người nhận

Với d>0, menu hữu hạn khả thi và phản ứng giữ cơ sở lúc hòa, luôn chọn được một giá trị tốt nhất cho A. Giải ngược cho SPNE thuần theo các giả định ở Định lý 2. Tính duy nhất cần phản ứng và lựa chọn nghiêm ngặt ở tất cả các nhánh, không chỉ outcome duy nhất.

Khi dùng η liên tục và bắt giữ cơ sở tại hòa, tập khoản được chấp nhận có thể không có mức nhỏ nhất. Đã nêu chính xác rằng điều này có thể loại **SPNE tuân quy tắc hòa đó**, chứ không loại mọi SPNE thông thường có thể chấp nhận tại hòa.

### 3.3. Nhiều người nhận

Mỗi h mở một trò chơi hữu hạn đồng thời; có NE hỗn hợp, chưa bảo đảm NE thuần. Định lý 3 cố định một lựa chọn NE ở mọi nhánh rồi kiểm A, kể cả lựa chọn σ0 ở nhánh không đề nghị.

Trong ví dụ E6, bốn góc đều có lệch sinh lợi. Hai điều kiện thờ ơ α_2v_1=k_1 và α_1L_2=k_2 cho xác suất ở trong (0,1), đúng theo các bất đẳng thức giả định. Payoff của hai người có đơn vị riêng; các tỷ số xác suất luôn lấy hai đại lượng cùng đơn vị của một người.

Tồn tại một nhánh không có NE thuần loại SPNE hoàn toàn thuần của toàn trò chơi, kể cả nhánh off-path. Không nói điều đó tự loại mọi Nash thuần không hoàn hảo. SPNE hỗn hợp vẫn có thể tồn tại.

Ví dụ E5 có ít nhất hai cân bằng thuần. A không được tự giả nhóm chọn cấu hình có lợi nhất. Biên payoff theo NE chỉ mô tả phụ thuộc lựa chọn tiếp diễn, không cho A quyền điều phối miễn phí.

### 3.4. Cam kết

Với P và không có lợi ích giữ lời/chế tài, sau phiếu A tiết kiệm tiền bằng không trả. Lời hứa trả sau không phải một hành động tối ưu ở lượt cuối. Suy π=0 trong trường hợp đó là giải ngược, không ước lượng về người thật.

Với U, khi tiền nhận trước không phụ thuộc choice và không tạo payoff mới, nó triệt tiêu khi người nhận so 1 với 0. Kết luận không có tác dụng mua thay đổi hành vi chỉ áp cho người vốn thích giữ cơ sở, dưới các giả định đó.

## 4. Những điều mô hình chưa chứng minh

Không xác nhận tồn tại hợp đồng E tự kiểm phiếu, ngân sách hoặc hành vi hối lộ công khai trong dữ liệu. Không biết sở thích, B_A, d_i, η thật, λ_i, π hoặc chi phí theo hợp đồng. Không có nhãn cho một ví hoặc cụm ví là bên đưa/nhận tiền.

Thông tin đầy đủ và tập chiến lược hai hành động là giới hạn lý thuyết. Nếu một người còn có thể chọn option thứ ba, bỏ phiếu khác, thay phiếu nhiều lần hoặc thương lượng lại, phải đưa các lệch đó vào trước khi gọi nghiệm là cân bằng trên trò chơi rộng hơn. Nếu có kiểu riêng tư, cần mô hình thông tin không đầy đủ và niềm tin, chưa được giải ở đây.

Nash/SPNE chỉ loại lệch đơn phương trong trò chơi đã đặc tả. Chưa chứng minh chống cấu kết, coalition-proof, ổn định theo một thuật toán học, đạt được trong động lực hay hiệu quả xã hội.

## 5. Thông tin, khả thi và dữ liệu

Biết payoff trong một ví dụ lý thuyết không cho phép cho tác tử lịch sử biết tally cuối. Bảng điểm cuối, status, Gini và tập người sẽ tham gia không phải thông tin đầu cuộc vote. Retained records thiếu toàn lịch sử thay phiếu, nên việc xác minh đúng phiên bản cuối còn là đầu vào cần có.

Ngân sách bảo chứng của E là nghĩa vụ tối đa, không phải khoản trả kỳ vọng. Các khoản khóa/mở khóa và chi được nối với lịch 3.1.2, không đếm hai lần hoặc giả định lợi ích chưa nhận dùng trả trước. Có ΔU dương nhưng thiếu vốn vẫn bị loại khỏi tập khả thi.

Đã kiểm lại schema/số dòng của các bảng cần cho mô hình. Baseline B vẫn 1.667, khớp 1.276; các số này không được dùng làm xác suất thành công hay thanh toán. Chi phí kinh tế còn thiếu nguồn như báo cáo 3.1.2; chưa tính số tiền cho một proposal thật.

## 6. Mức sẵn sàng cho quy tắc hành vi ABM

**Đủ chuyển thành hợp đồng quy tắc hành vi ở mức lý thuyết, chưa đủ chạy ABM được hiệu chỉnh thực nghiệm.** Các đầu vào và nhánh quyết định đã rõ:

1. Nhận j, quyền, tập hành động, h và trạng thái cam kết; nếu F chưa xác minh thì giữ thiếu, không tự thực hiện.
2. Tính V từng bên, phần chuyển giao đúng chế độ và so payoff; tách giá trị kỳ vọng khỏi thực nhận.
3. Giải hoặc chọn một tiếp diễn theo mô hình đã chốt. Một best response cá nhân chưa bảo đảm cả profile là NE.
4. Kiểm A tại gốc với toàn bộ bản đồ tiếp diễn và a0, không chỉ với một phản ứng có lợi.
5. Chuyển profile sang tổng option bằng thay đóng góp đúng cách; Gov theo proposal; thực thi vẫn riêng.

Những bước này là đặc tả, không phải chương trình hoặc thuật toán được chạy trong nhiệm vụ.

Trước lập trình cần xác định:

| Nhóm đầu vào | Chưa chốt |
|---|---|
| Quần thể và quyền | A/N, quyền có hiệu lực, tập người ngoài và mối quan hệ chủ thể nếu có căn cứ |
| Hợp đồng | Ai thấy gì, loại E/P/U, tiền/token, menu, xác minh, hạn và điều kiện thanh toán |
| Tài chính | b, dòng tiền/khóa/tài trợ, phí, chi phí cơ hội và F |
| Utility | Giá trị chính sách/lợi ích riêng, λ, d_i theo profile, D có căn cứ, xác suất thực thi nếu cần |
| Phản ứng | ρ, thông tin trước lượt, lựa chọn khi nhiều NE, σ0, tie và ε |
| Mục tiêu kiểm chứng | Phạm vi dự báo/replay, split thời gian, dữ liệu hành vi độc lập và tiêu chí sai số |

Nếu dùng ε>0 hoặc học thích nghi thay việc giải NE, cần đánh giá khoảng lệch sinh lợi còn lại trước khi gọi một profile là cân bằng xấp xỉ. Không gọi việc ABM ngừng thay đổi là chứng minh SPNE.

## 7. Hồ sơ và bảo toàn

Chỉ tạo sáu file CH3_3_2_1_*.md. Không sửa dữ liệu nguồn, engine hoặc các tài liệu 3.1. Các kiểm tra lần này là rà soát đại số, điều kiện, cấu trúc tài liệu và đối chiếu nguồn; không dùng 45 tests Baseline để chứng nhận trò chơi mới.

## Tài liệu lý thuyết

Định nghĩa NE hỗn hợp trong trò chơi hữu hạn tham khảo [Nash, 1950](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129/). Khái niệm SPNE và cách xử lý tiếp diễn tham khảo [MIT, Chapter 11](https://ocw.mit.edu/courses/14-12-economic-applications-of-game-theory-fall-2025/mit14_12f12_chapter11_f12.pdf). Các giả định và chứng minh chuyên biệt về hợp đồng là của đặc tả nghiên cứu này.
