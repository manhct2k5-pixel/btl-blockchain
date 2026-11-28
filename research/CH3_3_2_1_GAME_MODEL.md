# 3.2.1. Trò chơi hối lộ công khai

Ngày đặc tả: 18/11/2026, Asia/Saigon. Đây là mô hình lý thuyết có điều kiện, không phải mô tả một thỏa thuận đã xảy ra tại Decentraland. Chỉ đọc dữ liệu hiện có; chưa chạy ABM, Monte Carlo hoặc tính chi phí lật outcome lịch sử.

## 1. Mục tiêu và những nội dung kế thừa

Mô hình phục vụ trực tiếp RQ2: “Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?”. Trạng thái và phản ứng sau đề nghị có thể được kế thừa cho RQ3; quyền, ràng buộc và chi phí có thể được dùng khi nghiên cứu RQ4. Mục này không đưa kết quả động lực học hoặc hiệu năng phòng thủ.

Giữ a0 là phương án không dùng hành vi thao túng, b_i(t) là ngân sách, B_i là lợi ích thành công, ΔU là lợi ích tăng thêm, C là chi phí nguồn lực, T_in/T_out là chuyển giao, D là tổn thất và F có ba trạng thái khả thi như 3.1. Không coi ví là người, VP là tiền hoặc khoản xin grant là lợi ích riêng.

Ký hiệu mới:

| Ký hiệu | Ý nghĩa |
|---|---|
| A | Bên đề nghị chuyển giao, một người chơi có động cơ giả định |
| N={1,…,n} | Tập người có quyền biểu quyết được xét làm người nhận |
| h | Một đề nghị công khai gồm danh sách người được trả, số tiền, hành động và điều kiện |
| η_i≥0 | Tiền danh nghĩa được đề nghị cho i, cùng một đồng thanh toán đã xác định |
| x_i∈{0,1} | 0: hành vi cơ sở; 1: hành động vote được đề nghị |
| s_i(h) | Chiến lược phản ứng của i sau mỗi đề nghị, kể cả đề nghị ngoài đường cân bằng |
| σ_i(h) | Chiến lược hỗn hợp nếu i phân phối xác suất trên các hành động |
| ρ(h,x) | Quy tắc phản ứng của môi trường/người còn lại được công bố trước |
| H_F | Menu hữu hạn các đề nghị được xác nhận khả thi; luôn gồm ∅ không đưa đề nghị |

η tránh dùng r vì r_ij đã chỉ vai trò tác tử ở 3.1.1. x ở đây là hành động ở vòng nhận đề nghị; trạng thái thực thi trong z được gọi e để không nhầm. Đơn vị η là tiền, payoff của từng người là χ_i, quy đổi bởi λ_i theo 3.1.2.

## 2. Người chơi và phương án ngoài thỏa thuận

| Bên | Mục tiêu | Thông tin trong mô hình chuẩn | Nguồn lực và chiến lược | Phương án không thỏa thuận |
|---|---|---|---|---|
| A | Tăng utility riêng so với a0 | Cấu trúc trò chơi, quyền VP, menu, các payoff được giả định là thông tin chung | b_A(t), hành động cơ sở và một h trong H_F; không tự tạo thêm VP | ∅ cùng hành vi vote cơ sở, không mặc định không vote hoặc payoff bằng 0 |
| i∈N | Cân nhắc giá trị outcome, chuyển giao, chi phí và tổn thất riêng | Biết toàn bộ h và các payoff trong mô hình chuẩn | Quyền vote hợp lệ w_ij; chọn hành động sau mỗi h | Giữ hành vi cơ sở tại cùng lịch sử h, không nhận khoản thanh toán cho hành động không thực hiện |
| Người còn lại | Được giữ ngoài tập người chơi tối thiểu | Nhận thông tin công khai theo lịch và quy tắc ρ | Phản ứng cố định hoặc có quy tắc đã công bố | Không được mặc định luôn giữ nguyên nếu thiết kế cho phép phản ứng |

Kết quả cân bằng là của trò chơi rút gọn với ρ đã ấn định. Không gọi nó là cân bằng của toàn bộ DAO nếu người ngoài còn có lựa chọn chiến lược chưa được đưa vào. Muốn họ là người chơi hữu trí phải thêm chiến lược/payoff và kiểm phản ứng tối ưu của họ. Ở định lý một người nhận, người ngoài được giữ cố định để cô lập động cơ song phương.

Người có VP lớn không mặc nhiên thuộc N. N là tập ứng viên do phạm vi giả định công bố, không được gán từ top-k cuối kỳ. Những người có choice giống nhau không tự tạo thành liên minh.

## 3. “Công khai” và hành động được trả tiền

Đề nghị h được công bố cho mọi người chơi N, A và người ngoài có quyền nhận thông tin theo ρ trước lượt phản ứng. Công khai gồm người được trả, η_i, choice mục tiêu, kỳ thanh toán, điều kiện xác minh, điều kiện hoàn tiền và trạng thái tài trợ. Không yêu cầu công khai sở thích riêng trong thực tế; thông tin đầy đủ về payoff là giả định riêng của mô hình chuẩn.

Mô hình chính trả cho **hành động hợp lệ cuối cùng**, không trả chỉ vì tuyên bố nhận đề nghị. Người i nhận tiền khi một bộ kiểm chứng được giả định tồn tại xác nhận phiếu có hiệu lực của đúng i cho choice mục tiêu trong kỳ quy định. Việc xác minh người điều khiển, phiên bản phiếu cuối, deadline và lỗi phải được đặc tả trước. Không chỉ dựa vào một phiếu đã bị thay thế.

“Chấp nhận” trong mô hình hai hành động là thực hiện hành động được điều kiện thanh toán công nhận; không có một bước đồng ý mang tính ràng buộc riêng. Nếu cần bước ký nhận và quyền rút lại, đó là trò chơi mở rộng phải phân tích lại.

Chọn choice mục tiêu k* thuộc danh sách K_j đúng proposal, không mặc định k*=1. Hành động 1 có thể là tham gia bằng quyền đã có hoặc thay một phiếu hiện hành nếu được phép; không phải mua thêm tài sản sau snapshot. Một người vốn đã thực hiện đúng hành động mục tiêu không được coi là đã thay đổi hành vi vì nhận tiền; phải giữ trường hợp trả tiền nhưng không tăng ảnh hưởng biên.

## 4. Ba chế độ cam kết tách biệt

| Chế độ | Dòng thời gian và điều kiện thanh toán | Vấn đề chiến lược |
|---|---|---|
| E: cam kết có điều kiện được bảo chứng | A khóa đủ tiền trước phản ứng; cơ chế giả định không thể đơn phương hủy; trả η_i khi hành động được kiểm chứng | Loại quyết định bội ước sau phiếu, nhưng vẫn còn phản ứng tập thể và ngân sách |
| P: lời hứa không ràng buộc | A công bố η; người nhận vote; A còn quyền chọn trả/không trả sau đó | Phải kiểm tối ưu ở lượt thanh toán; công khai không chứng minh sẽ trả |
| U: trả tiền trước, không kèm ràng buộc người nhận | A chuyển tiền không thể rút lại trước lựa chọn vote | Người nhận có thể giữ tiền và vẫn chọn hành vi mình thích |

E là giả định phân tích về cam kết, không phải hợp đồng đã được chứng minh tồn tại tại Decentraland. Bộ kiểm chứng và tài khoản bảo chứng không có utility riêng, chỉ là quy trình môi trường. Nếu có bên bảo chứng chiến lược, phải thêm người chơi và rủi ro riêng.

Trong mô hình chính E, thanh toán phụ thuộc **hành động cá nhân**, không phụ thuộc đề xuất thắng hoặc được thực thi. A có thể phải trả dù không đạt mục tiêu. Nếu chuyển sang trả chỉ khi outcome đạt, trò chơi khác: η_i phải nhân điều kiện outcome và xác suất thanh toán phụ thuộc người khác. Không dùng kết quả E thay cho biến thể đó.

## 5. Trình tự trò chơi chính

0. Tại t trước hạn vote, công bố j, K_j, quyền VP, rule ứng viên, trạng thái đầu và ρ. Quyền snapshot đã chốt; không thêm quyền chưa xác minh.
1. A chọn ∅ hoặc h∈H_F. Nếu chọn h, thực hiện nghĩa vụ tài trợ và công khai hợp đồng.
2. Sau khi cùng quan sát h, những người nhận chọn x_i đồng thời. Họ không thấy hành động cùng lượt của người khác trước khi quyết định. Sau ∅ cũng có trò chơi biểu quyết tiếp diễn với chuyển giao bằng 0.
3. Môi trường áp ρ, chốt phiếu hợp lệ, tính outcome theo Baseline, xác minh và giải ngân theo h; trạng thái thực thi/rủi ro còn bất định được đánh giá bằng mô hình xác suất đã khai báo nếu có.

Một người nhận tạo trò chơi tuần tự thông tin hoàn hảo trên các quyết định chiến lược, dưới giả định payoff đầy đủ. Nhiều người nhận tạo các trò chơi con đồng thời ở bước 2; không được áp định lý “trò chơi hữu hạn thông tin hoàn hảo có cân bằng thuần” cho phần đồng thời này. Phải giải cân bằng Nash của từng trò chơi con rồi kiểm lựa chọn ban đầu của A.

Sự đồng thời là giới hạn thông tin, không phải thứ tự dòng CSV. Có thể thực hiện theo lô cùng giây hoặc theo một lượt lý thuyết có lịch công bố; không dùng các phiếu phát sinh sau lượt làm tín hiệu trước lượt.

Mỗi người nhận chỉ có một quyết định cuối trong trò chơi rút gọn này. Phản ứng ρ chỉ được thay phiếu trước hạn đóng và khi thông tin đã có thể nhận; sau hạn đó chỉ có thể tác động lớp thực thi/rủi ro được đặc tả, không sửa tally. Nếu cho phép người nhận sửa phiếu tiếp sau khi thấy ρ, phải thêm lượt chiến lược và giải lại; chưa khẳng định mô hình một lượt là toàn bộ giao thức bỏ phiếu lịch sử.

Chọn rõ một cân bằng tiếp diễn σ0 của trò chơi không đề nghị Γ_∅ để định nghĩa a0 của mô hình cân bằng. Không ép các phiếu quan sát thành một cân bằng. Nếu a0 chỉ là chuỗi hành vi replay không tối ưu, nó vẫn là đối chứng mô tả nhưng chưa thể dùng để chứng nhận SPNE của nhánh không đề nghị. Trong định lý song phương, giả định người nhận thích hành vi cơ sở khi không có tiền bảo đảm nhánh đó là tối ưu.

## 6. Menu, tính khả thi và thông tin

H_F là tập hữu hạn được chốt trước, biểu thị tập đề nghị có thể cân nhắc hoặc đơn vị tiền/lựa chọn hợp đồng hữu hạn. Chưa chọn bước giá, số lượng đề nghị hoặc ngân sách số. Tính hữu hạn là giả định dùng chứng minh tồn tại, không phải dữ liệu thị trường.

Mỗi h phải qua F của 3.1. Điều kiện gồm quyền vote hợp lệ, khả năng thực hiện/thay phiếu, xác minh đúng hành động, đủ lịch tiền và tài trợ. Với E, A cần khóa tối đa nghĩa vụ có thể đồng thời phát sinh; trong hợp đồng riêng lẻ cùng trả khi mỗi người làm đúng, tổng bảo chứng là Ση_i nếu mọi hành động mục tiêu đều hợp lệ đồng thời. Không khóa chỉ bằng khoản thanh toán kỳ vọng.

Tiếp tục kiểm K_A(h,z)≤b_A(t) tại từng đường diễn biến như 3.1.2, gồm phí, vốn bị khóa, lãi/phí tài trợ và nghĩa vụ khác. Của i cũng cần F hợp lệ nếu hành động khiến họ phát sinh chi phí tiền. Chưa có bằng chứng không đưa h vào H_F để khẳng định có thể thực hiện; ghi riêng “chưa xác minh”, không gọi là bất khả thi ngoài thực tế.

Mô hình chuẩn giả định cấu trúc, payoff và quy tắc ρ là thông tin chung. Điều này không cho phép lấy tally cuối lịch sử làm thông tin tại t. Nếu payoff riêng tư hoặc chất lượng cam kết không được biết, cần trò chơi thông tin không đầy đủ với phân phối kiểu và niềm tin; không gọi những nghiệm chưa đặc tả đó là SPNE đã giải.

## 7. Khái niệm nghiệm và liên hệ hữu trí giới hạn

Sử dụng SPNE: chiến lược phải là cân bằng Nash trong mọi trò chơi con, kể cả sau đề nghị không được chọn. Khi nhiều người nhận cùng hành động, kiểm lệch đơn phương với hành động của người khác giữ nguyên hoặc theo hỗn hợp đã xác định. SPNE không bảo đảm chống lệch của cả liên minh.

Phần cân bằng chính xác dùng **mốc hữu trí chính xác trong tập chiến lược đã công bố**, tương ứng trường hợp giới hạn ε_i=0. Đây là giả định chuẩn tắc cho chứng minh, không phải ước lượng ε từ Decentraland và không thay quy tắc hành vi 3.1.1. Tại hòa payoff, Nash cho phép cả hai hành động. Quy tắc giữ hành vi cơ sở được phân tích riêng như một lựa chọn tại hòa.

Nếu ABM sau này giữ ε_i>0, một hành động không tối ưu nhưng lợi ích lệch không quá ε có thể được giữ. Khi đó chỉ gọi là phản ứng xấp xỉ hoặc chính sách hành vi; không tự gọi mọi trạng thái dừng là cân bằng Nash chính xác. Không đưa ε thêm lần nữa vào C.

## 8. Giao diện kết quả phiếu

Với tập người nhận có hành vi cơ sở khác target, tổng option phản thực tế:

$$
S_{jk}(x,h)=S^{env}_{jk}(h,x)+
\sum_{i\in N}w_{ij}
\left[(1-x_i)\mathbf1\{k_i^0=k\}+x_i\mathbf1\{k^*=k\}\right].
\tag{G1}
$$

S_env là đóng góp của A và người ngoài theo ρ, đã loại toàn bộ đóng góp của N; k_i^0=⊥ nếu chưa có phiếu, khi đó chỉ báo bằng 0. S và w có đơn vị VP. Không thêm lại N vào tally đã chứa phiếu của họ. Nếu người ngoài không giữ nguyên, phải tính lại S_env theo đúng phản ứng.

Outcome là y_j=Gov_j(K_j,S_j,vote_count,threshold,rule), gọi đúng logic của engine.govern. Thành công biểu quyết của A là một tập outcome mục tiêu được công bố, không phải cứ winner nhiều VP nhất hoặc Yes>No. Thực thi e là trạng thái khác trong z; thanh toán E không mặc định chờ thực thi.

Ví dụ cơ học: thêm người chưa vote làm tăng tổng tham gia w; chuyển k0 sang k* giảm w ở k0 và tăng w ở k*, giữ tổng tham gia. Với hai phe khác nhau, chênh k* trừ k0 tăng 2w khi chuyển, trong khi thêm một phiếu mới vào k* tăng w. Đây là đồng nhất thức, không tính VP tối thiểu hoặc chi phí lật kết quả thực tế.

## Tài liệu phương pháp

Định nghĩa SPNE và cách giải các trò chơi con tham khảo [MIT, Chapter 11: Subgame-Perfect Nash Equilibrium](https://ocw.mit.edu/courses/14-12-economic-applications-of-game-theory-fall-2025/mit14_12f12_chapter11_f12.pdf). Cấu trúc hối lộ, các giả định và kết quả chuyên biệt ở đây là mô hình của nghiên cứu, không phải kết quả thực nghiệm của tài liệu đó.
