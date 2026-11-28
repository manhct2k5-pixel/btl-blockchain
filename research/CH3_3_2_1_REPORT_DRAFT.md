# 3.2.1. Cân bằng Nash trong kịch bản hối lộ công khai

Mục này nghiên cứu động lực đưa và nhận chuyển giao nhằm tác động đến hành động biểu quyết. Trò chơi được xây dựng trên hàm lợi ích, phương án không tấn công và ràng buộc tài chính của mục 3.1. Dữ liệu Decentraland được dùng để xác định bối cảnh quyền biểu quyết và quy tắc kiểm phiếu. Kịch bản chuyển giao là giả định nghiên cứu, không phải bằng chứng đã xảy ra hối lộ tại DAO.

## Cấu trúc trò chơi và mức độ cam kết

Mô hình tối thiểu gồm bên đề nghị A và một hoặc nhiều người có quyền biểu quyết hợp lệ. A muốn tăng lợi ích riêng so với phương án a0 không sử dụng hành vi thao túng. Người được đề nghị cân nhắc giá trị quản trị theo sở thích của mình, khoản tiền nhận và phần chi phí hoặc tổn thất nếu thay đổi hành động. Một người có VP lớn không mặc nhiên là người nhận tiền; những ví có lựa chọn giống nhau cũng không tự được xem là phối hợp.

Các tác tử ngoài thỏa thuận được mô tả bằng quy tắc phản ứng công bố trước. Họ có thể giữ nguyên hành động hoặc phản ứng với thông tin đề nghị theo phạm vi mô hình. Cân bằng thu được là của trò chơi rút gọn với quy tắc đó, chưa phải cân bằng của toàn DAO nếu người ngoài còn có lựa chọn chiến lược chưa xét.

“Công khai” nghĩa là nội dung đề nghị được những người chơi và người ngoài theo quy tắc thông tin nhận biết trước lượt phản ứng. Nội dung gồm người được trả, khoản tiền η_i, hành động mục tiêu, điều kiện và thời điểm thanh toán. Công khai không đồng nghĩa sở thích riêng được biết đầy đủ, và cũng không bảo đảm bên đề nghị sẽ thực hiện lời hứa.

| Hình thức | Đặc điểm thanh toán | Vấn đề phải kiểm |
|---|---|---|
| Cam kết có điều kiện được bảo chứng | Khóa đủ tiền trước; giải ngân khi hành động hợp lệ được xác minh | Quyền thực hiện, bộ kiểm chứng, tài trợ và phản ứng tập thể |
| Lời hứa không ràng buộc | Bên đề nghị vẫn có quyền chọn trả sau khi phiếu đã được thực hiện | Động cơ giữ lời ở giai đoạn thanh toán |
| Trả tiền trước không ràng buộc hành vi | Người nhận giữ tiền dù sau đó chọn thế nào | Khoản tiền có còn làm thay đổi lợi ích giữa các lựa chọn hay không |

Phân tích chính dùng hình thức cam kết có điều kiện, ký hiệu E. Đây là giả định có một cơ chế bảo chứng thực hiện đúng quy tắc, không phải khẳng định Decentraland hiện có hợp đồng như vậy. Tiền được trả khi người được chỉ định thực hiện đúng hành động bỏ phiếu có hiệu lực cuối cùng. Không trả chỉ vì họ tuyên bố đồng ý. Trong mô hình này, thanh toán không phụ thuộc cuộc biểu quyết chung thắng hoặc đề xuất được thực thi.

Trình tự gồm ba giai đoạn chiến lược và xử lý kết quả. Trước hết A chọn không đưa đề nghị hoặc chọn một đề nghị h khả thi. Người nhận cùng quan sát h rồi chọn hành động đồng thời. Sau đó môi trường chốt phiếu, tính outcome và thanh toán theo điều kiện. Nếu chỉ có một người nhận, quyết định của họ diễn ra sau đề nghị của A. Nếu có nhiều người nhận, họ không được biết trước hành động cùng lượt của nhau.

Do có thứ tự, nghiên cứu sử dụng cân bằng hoàn hảo theo trò chơi con, viết tắt SPNE. Đây là cấu hình chiến lược tạo cân bằng Nash ở mọi phần trò chơi tiếp diễn, kể cả sau đề nghị không được chọn. Cân bằng Nash yêu cầu không người chơi nào được lợi khi tự đổi chiến lược trong khi chiến lược của những người khác giữ nguyên. Cách giải là kiểm quyết định tiếp diễn trước rồi quay lại lựa chọn của A. Cơ sở phương pháp tham khảo [MIT, Chapter 11](https://ocw.mit.edu/courses/14-12-economic-applications-of-game-theory-fall-2025/mit14_12f12_chapter11_f12.pdf).

## Lợi ích và điều kiện chấp nhận của người nhận

Xét một người nhận i có hai hành động trong phạm vi cân nhắc. Hành động 0 là giữ hành vi cơ sở; hành động 1 là thực hiện hành động vote được đề nghị. Cả hai phải hợp lệ theo snapshot, thời gian và quyền. Nếu có các hành động khác cần xét, chúng phải được bổ sung trước khi kết luận cân bằng trên một tập chiến lược rộng hơn.

Gọi V_i(h,x_i,x_-i) là utility kỳ vọng chưa gồm khoản hối lộ mới, đã chứa giá trị quản trị, chuyển giao nền nếu có, chi phí C và tổn thất D như mục 3.1. x_-i chỉ hành động của những người nhận khác. V_i có đơn vị lợi ích χ_i riêng của người i. Đặt:

$$
d_i(h,x_{-i})=
V_i(h,0,x_{-i})-V_i(h,1,x_{-i}).
\tag{1}
$$

d_i đo phần đánh đổi khi chuyển từ cơ sở sang hành động mục tiêu trước khi nhận tiền. Nó có thể dương, bằng không hoặc âm. Nếu d_i dương, người nhận cần được bù; nếu âm, họ vốn đã thích hành động mục tiêu trong bối cảnh đó. Không suy d_i từ VP, một lựa chọn đã quan sát hoặc số tiền xin cấp của đề xuất.

Với E và khoản thanh toán η_i, phần lợi ích tăng thêm khi chọn hành động 1 là:

$$
\Delta U_i(1;0\mid h,x_{-i})=
\lambda_i\eta_i-d_i(h,x_{-i}).
\tag{2}
$$

η_i có đơn vị tiền; λ_i là số đơn vị χ_i trên một đơn vị tiền như quy ước 3.1.2. Vì vậy hai vế của phép trừ đều có đơn vị χ_i. Người nhận chọn 1 như một phản ứng tối ưu khi phần bù không nhỏ hơn phần đánh đổi. Khi nhỏ hơn, họ giữ cơ sở. Tại bằng nhau, cả hai hành động cùng tối ưu; không được mặc định họ chắc chắn nhận đề nghị.

Nếu chỉ có xác suất π_i nhận đủ tiền sau khi làm đúng, phần chuyển giao kỳ vọng trong biểu thức trên trở thành λ_iπ_iη_i. π_i là xác suất thanh toán có điều kiện, khác xác suất chấp nhận. Khi d_i>0 và π_i giảm, cần mức danh nghĩa cao hơn để bù cùng phần đánh đổi nếu các yếu tố khác không đổi. Khi π_i bằng không, lời hứa đó không bù được một phần đánh đổi dương. Nghiên cứu chưa gán số cho π_i.

Phần tiền chuyển giao được ghi ở T_in của người nhận và T_out của A, không được trừ lại thành một chi phí hối lộ trong C. Các phí kiểm chứng, phối hợp và sử dụng vốn vẫn thuộc C; tổn thất độc lập có căn cứ thuộc D. Hai bên có sở thích và thước đo utility riêng, không dùng chung một lợi ích thành công.

## Điều kiện của bên đề nghị

Một đề nghị đủ tiền chưa chắc có lợi. A cần kiểm lịch dòng tiền và vốn bị khóa theo mục 3.1.2, đồng thời so utility với a0. Trong E, tiền bảo chứng phải bao phủ nghĩa vụ tối đa có thể đồng thời phát sinh, không chỉ khoản thanh toán kỳ vọng. Nếu mọi người được trả riêng khi vote đúng, A có thể phải trả toàn bộ dù outcome chung không đạt mục tiêu.

Gọi σ(h) là cấu hình chiến lược tiếp diễn sau h. Bên A đánh giá:

$$
G_A(h;\sigma)=
\mathbb E_{\sigma(h)}
\left[V_A(h,x)-\lambda_A\sum_i\eta_i x_i\right]
-\bar U_A(a_0).
\tag{3}
$$

G_A có đơn vị χ_A, là lợi ích kỳ vọng tăng thêm của việc đưa h. V_A đã chứa chi phí và tổn thất ngoài khoản chuyển giao mới; không trừ lại các khoản đó. a0 có thể gồm hành vi vote cơ sở, không mặc định utility bằng không. Trong mô hình cân bằng, nhánh không đề nghị cũng cần một tiếp diễn Nash để xác định đối chứng này.

Giá trị mục tiêu của A phải phân biệt thắng biểu quyết với thực thi. Nếu lợi ích chỉ xuất hiện khi vừa thắng vừa được thực thi, utility phải dùng xác suất giao hoặc xác suất thắng nhân xác suất thực thi có điều kiện. Một người nhận đồng ý không bảo đảm thay outcome, còn thay outcome chưa bảo đảm thực thi. Tỷ lệ khớp Governance của Baseline không phải xác suất để thay vào hàm lợi ích.

## Cân bằng trong trường hợp một người nhận

Xét trường hợp lý thuyết đơn giản: chỉ có một người nhận, người ngoài giữ nguyên, E thực hiện đúng cam kết và menu đề nghị khả thi hữu hạn. Người nhận có phần đánh đổi d>0 không phụ thuộc mức tiền. Gọi g là phần tăng giá trị phi chuyển giao của A nếu người nhận làm đúng; f(η)≥0 là chi phí công khai và thiết lập đề nghị, có đơn vị χ_A.

Theo quy tắc giữ cơ sở khi hòa, người nhận đổi hành động khi λ_Rη>d. Nếu đổi, payoff tăng thêm của A là:

$$
g-f(\eta)-\lambda_A\eta.
\tag{4}
$$

Nếu người nhận không đổi, A chỉ chịu −f(η). Không đưa đề nghị tạo lợi ích tăng thêm bằng không theo định nghĩa đối chứng, không có nghĩa utility tuyệt đối của a0 bằng không.

Cân bằng được tìm bằng cách xác định phản ứng người nhận sau mọi khoản tiền, rồi để A chọn giá trị tốt nhất trong toàn menu cùng phương án không đề nghị. Menu hữu hạn và luôn có phương án không đề nghị nên tồn tại một lựa chọn tốt nhất. Người nhận tối ưu ở mọi nhánh, A tối ưu ở bước đầu; cấu hình đó là một SPNE thuần theo các giả định đã nêu.

Nếu có một đề nghị được chấp nhận và tạo payoff tăng thêm dương, lựa chọn tốt nhất của A phải là một đề nghị có lợi được chấp nhận. Nếu mọi đề nghị được chấp nhận đều gây lỗ, không đề nghị là một lựa chọn cân bằng. Khi A hoặc người nhận hòa utility, có thể có nhiều cân bằng. Vì vậy không kết luận nghiệm duy nhất chỉ từ việc xác định một mức tiền bù đủ.

Nếu chi phí f không giảm theo mức tiền, mức thấp nhất trong menu hữu hạn được chấp nhận là mức tốt nhất trong nhóm đề nghị được chấp nhận. Kết luận này có điều kiện, không xác định một mức tiền thực nghiệm. Khi cho tiền thay đổi liên tục và người nhận bắt buộc từ chối tại hòa, một mức nhỏ nhất được chấp nhận có thể không tồn tại. Do đó phải công bố menu và cách xử lý hòa, thay vì tự dùng một khoản nhỏ vô cùng như giá khả thi.

## Nhiều người nhận và khả năng không có cân bằng thuần

Khi nhiều người nhận cùng quyết định, phần đánh đổi của một người có thể phụ thuộc hành động những người khác. Chẳng hạn, một người chỉ thấy việc đổi phiếu có ích khi đủ người cùng thực hiện. Khi đó, cùng một đề nghị có thể hỗ trợ cả trạng thái tất cả giữ cơ sở và trạng thái cùng hành động. Đây là vấn đề phối hợp; A không tự có quyền chọn trạng thái thuận lợi cho mình.

Không phải mọi trò chơi con đều có cân bằng thuần. Trong minh họa ký hiệu được chứng minh ở tài liệu EQUILIBRIUM, hai người chỉ tạo outcome mục tiêu khi cùng hành động. Người thứ nhất muốn hành động khi người thứ hai cùng làm, nhưng không muốn chịu chi phí một mình. Người thứ hai muốn nhận tiền khi outcome chưa đạt, song muốn rút khi outcome đó đem lại tổn thất lớn. Khi các bất đẳng thức tương ứng thỏa, cả bốn cấu hình thuần đều có người muốn đổi hành động.

Trò chơi con đó có một cân bằng hỗn hợp với xác suất được suy từ điều kiện thờ ơ. Đây là kết quả lý thuyết, không phải một xác suất hối lộ được gán cho ví thật. Các minh họa chỉ giả định những người có quyền hợp lệ, không tạo người không tham gia từ dữ liệu hiện có.

Trong mô hình hữu hạn, từng trò chơi con có ít nhất một Nash hỗn hợp theo [Nash, 1950](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129/). Chọn một tiếp diễn ở mọi nhánh rồi kiểm lựa chọn đầu của A cho phép xây SPNE, nhưng chưa bảo đảm tất cả chiến lược đều thuần hoặc cân bằng duy nhất. Nếu một nhánh khả thi không có Nash thuần, toàn trò chơi không có SPNE hoàn toàn thuần. Cần kiểm cả nhánh không xảy ra trên đường cân bằng.

## Lời hứa không ràng buộc và tiền trả trước

Với lời hứa không ràng buộc, phải xét thêm lượt A quyết định trả sau khi phiếu đã chốt. Nếu trả tiền không thay kết quả đã có và không có chế tài bội ước, giá trị danh tiếng hoặc lợi ích tương lai, không trả giúp A tiết kiệm khoản tiền dương. Giải ngược cho thấy người nhận không có lý do đổi hành động vì lời hứa đó nếu họ vốn thích giữ cơ sở.

Đây là kết luận có điều kiện. Khi có nghĩa vụ thực thi hoặc thiệt hại giữ lời liên quan, cần đưa chúng vào payoff và giải lại lượt thanh toán. Công khai lời hứa không thay thế được việc kiểm động cơ ở lượt cuối.

Với tiền trả trước không thể thu hồi và không có ràng buộc hành vi, người nhận giữ cùng khoản tiền dù chọn thế nào. Sau khi nhận, khoản đó triệt tiêu khi họ so hai hành động. Nếu vốn thích cơ sở, họ vẫn giữ cơ sở; A không tạo được thay đổi chỉ bằng việc đã chuyển tiền. Những giả định về nghĩa vụ có đi có lại hoặc trả đũa sẽ tạo một mô hình khác, chưa được suy từ dữ liệu.

## Liên kết với biểu quyết và quy tắc hành vi sau này

Mô hình giữ đúng danh sách choices, trọng số và quy tắc của từng proposal. Thêm phiếu từ người có quyền nhưng chưa vote làm tăng VP tham gia. Chuyển một phiếu hiện hành sang choice khác làm giảm đóng góp ở choice cũ và tăng ở choice mới, không làm tăng tổng VP tham gia. Nhóm cùng lựa chọn tạo tác động qua tổng option, không phải A tự sinh VP.

Ngay cả khi Yes nhiều hơn No, proposal vẫn có thể không đạt ngưỡng hoặc không thuộc bộ lựa chọn được rule nhận diện như một quyết định chấp thuận. Vì vậy phải dùng hàm Governance ứng viên của Baseline, không thay bằng đa số đơn giản. Quyền và khả năng thay phiếu phải được kiểm tại snapshot và trong cửa sổ vote.

Tăng lợi ích mục tiêu của A có thể khiến một đề nghị có lợi hơn nếu các yếu tố khác giữ nguyên. Tăng ngân sách mở rộng tập đề nghị khả thi nhưng không buộc thỏa thuận diễn ra. Chi phí cơ hội người nhận tăng có thể nâng phần bù cần thiết. Phản ứng người ngoài, mức tập trung VP và ngưỡng thông qua có thể đổi payoff và cân bằng, nhưng không có kết luận đơn điệu chung rằng VP tập trung luôn làm hối lộ rẻ hơn.

Các chứng minh dùng phản ứng tối ưu chính xác trong tập chiến lược để xác định mốc Nash. Quy tắc hành vi có ngưỡng ε_i>0 ở 3.1.1 vẫn được giữ cho nghiên cứu ABM sau này, nhưng một trạng thái ổn định của quy tắc đó không tự là Nash chính xác. Cần phân biệt hành vi có giới hạn, cân bằng xấp xỉ và cân bằng đã chứng minh.

Khung hiện đủ để chuyển thành đặc tả quy tắc hành vi ABM ở mức lý thuyết. Trước khi lập trình hoặc hiệu chỉnh thực nghiệm, cần xác định người chơi và quyền, payoff, ngân sách, menu, cơ chế cam kết, điều kiện xác minh/thanh toán, thông tin, phản ứng người ngoài và cách chọn khi có nhiều cân bằng. Những đại lượng này chưa được nhận diện từ dữ liệu phiếu. Nhiệm vụ hiện tại dừng ở mô hình và chứng minh, chưa có kết quả mô phỏng hoặc kết luận về một vụ thao túng thực tế.
