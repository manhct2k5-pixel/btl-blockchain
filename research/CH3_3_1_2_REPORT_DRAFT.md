# 3.1.2. Ràng buộc ngân sách và hàm chi phí tấn công

Mục này xác định điều kiện tài chính để một hành động có thể được thực hiện và cách ghi nhận nguồn lực kinh tế mà tác tử phải chịu. Các ký hiệu tác tử, thông tin, hành động và phương án không tấn công được kế thừa từ mục 3.1.1. Nội dung chỉ thiết lập ràng buộc và cấu trúc chi phí, chưa xác định chiến lược tối ưu hoặc giải cân bằng.

## Ngân sách, dòng tiền và chi phí kinh tế

Ngân sách b_i(t) là lượng tiền thanh khoản mà tác tử i có thể sử dụng tại thời điểm t, sau các nghĩa vụ và cam kết khác. Ngân sách này khác B_ij là lợi ích khi đạt mục tiêu. Nó cũng khác VP có hiệu lực w_ij. Nắm giữ nhiều VP không chứng minh tác tử có tiền để tài trợ thêm một hành động.

Một hành động có thể cần bỏ tiền mua tài sản, khóa tiền bảo chứng, trả phí hoặc chuyển tiền cho bên tham gia. Một phần tiền có thể được nhận lại khi bán tài sản hoặc mở khóa bảo chứng. Vì vậy, tổng tiền phải chi không đồng nghĩa với chi phí kinh tế mất ròng.

| Đại lượng | Ý nghĩa trong mô hình |
|---|---|
| Ngân sách khả dụng | Tiền có thể dùng để đáp ứng nghĩa vụ tại thời điểm xét |
| Tiền phải bỏ ra | Các khoản thanh toán và tiền bị khóa theo lịch |
| Nhu cầu vốn lớn nhất | Mức thiếu vốn đỉnh trước khi có tiền vào đúng hạn |
| Chi phí ròng | Nguồn lực mất sau khi xét phần thu hồi và các khoản phải chịu |
| VP hiện có và VP huy động | Quyền biểu quyết được strategy công nhận, không phải giá trị tiền |

Chẳng hạn về mặt logic, một tài sản có thể được mua rồi bán lại với cùng giá trị. Khi đó phần mất ròng do giá mua và giá bán có thể bằng không, nhưng tác tử vẫn phải có tiền trước khi mua. Đây là tính chất của ràng buộc dòng tiền, không phải một kết quả thực nghiệm về thị trường.

## Ràng buộc thanh toán theo thời gian

Xét từ thời điểm đánh giá t đến chân trời H. H phải đủ để ghi nhận nghĩa vụ nợ và tài sản còn lại, đồng thời được áp dụng nhất quán khi so hành động a với phương án a0. Chưa chọn một thời hạn số trong nghiên cứu này.

Gọi O_i(u;a,z) là tiền đã trả lũy kế tới u, I_i(u;a,z) là tiền vào không phải vốn vay, L_i(u;a,z) là vốn vay đã giải ngân và E_i(u;a,z) là tiền vẫn thuộc tác tử nhưng đang bị khóa hoặc không thể sử dụng. z biểu thị đường diễn biến tương lai. Tất cả các khoản được ghi bằng cùng đồng thanh toán và không âm. Tiền còn tự do là:

$$
\ell_i(u;a,z)=b_i(t)+I_i(u;a,z)+L_i(u;a,z)
-O_i(u;a,z)-E_i(u;a,z).
\tag{1}
$$

ℓ có đơn vị tiền. Công thức theo dõi khả năng thanh toán tại từng sự kiện, thay vì chỉ xem số dư cuối kỳ. Tiền mở khóa làm E giảm, không đồng thời được tính thêm vào I. Khi tiền trong bảo chứng được chuyển trả cho bên khác, E giảm và O tăng cùng khoản tiền.

b_i(t) trong biểu thức là tiền tự có khả dụng, chưa gồm khoản vay mới của hành động a. Vốn vay được ghi ở L một lần. Tiền trả gốc và lãi nằm trong O theo kỳ hạn. Không coi khoản vay là một lợi ích kinh tế hoặc coi việc trả vốn gốc là chi phí mất ròng lần thứ hai.

Nhu cầu vốn tự có lớn nhất được định nghĩa:

$$
K_i(a,z)=\max_{u\in[t,H]}
\left[O_i(u;a,z)+E_i(u;a,z)-I_i(u;a,z)-L_i(u;a,z)\right]_+.
\tag{2}
$$

K có đơn vị tiền, không âm; ký hiệu [x]_+ là phần dương của x. Trong một đường diễn biến xác định, điều kiện K_i(a,z)≤b_i(t) tương đương với tiền còn tự do không âm tại mọi thời điểm. Cách định nghĩa này phản ánh lượng vốn phải chuẩn bị trước khi những khoản thu sau đó xuất hiện.

Tại t chưa biết z. Muốn gọi hành động khả thi có bảo đảm trong phạm vi mô hình, điều kiện ngân sách và tài trợ phải thỏa trên mọi đường diễn biến thuộc tập kiểm tra đã công bố. Nếu chỉ thỏa trong một số đường, kết luận phải có điều kiện. Nếu thiếu ngân sách, lịch tiền hoặc điều kiện vay, trạng thái là chưa xác minh. Dòng tiền kỳ vọng dương không đủ bảo đảm tác tử trả được nợ khi khoản thu bị chậm hoặc không xảy ra.

Tiền bán tài sản hoặc lợi ích dự kiến chỉ được dùng sau khi thực sự có thể nhận. Không dùng khoản thu kỳ vọng từ kết quả đề xuất để tài trợ một khoản phải chi trước snapshot. Hạn mức vay cũng chỉ được dùng khi quyền tiếp cận và điều kiện giải ngân được xác minh.

Khi có nhiều đồng tiền, ràng buộc phải kiểm riêng cho từng đồng. Một giá trị tương đương USD không tự bảo đảm có ETH để trả phí mạng đúng hạn. Muốn tổng hợp hoặc chuyển đổi phải có tỷ giá, phí, thời gian và thanh khoản của việc đổi tiền. Ngân sách của một tác tử được dùng chung cho các hành động, không được cấp lại toàn bộ cho từng ví hoặc từng đề xuất.

## Chi phí tài sản sau thu hồi

Đối với tài sản l mua mới bởi hành động a, đặt P_l(a) là tiền thực trả và R_l(a,z) là giá trị thu hồi có thể thực hiện tại H. Hai khoản có cùng đơn vị tiền quy chiếu, không âm và chưa gồm các khoản phí được ghi riêng. R có thể là tiền bán hoặc giá trị thanh lý có căn cứ khi tài sản vẫn còn được giữ. Giá niêm yết không tự bảo đảm khả năng thu hồi.

Để giữ điều kiện C≥0 đã xác lập ở 3.1.1, tách:

$$
c_l^{asset}(a,z)=[P_l(a)-R_l(a,z)]_+,
\qquad
g_l^{asset}(a,z)=[R_l(a,z)-P_l(a)]_+.
\tag{3}
$$

c_asset là phần mất ròng, g_asset là phần lãi tài sản; cả hai có đơn vị tiền. Đẳng thức g_asset−c_asset=R−P bảo đảm không mất thông tin về trường hợp giá tăng. c_asset đi vào C, còn g_asset đi vào thành phần giá trị tài sản của v trong hàm lợi ích. Khi đó, tiền bán không được cộng thêm vào T_in một lần nữa.

Toàn bộ P thuộc dòng tiền mua tại lúc thanh toán. Tuy nhiên, không thể đồng thời trừ toàn bộ P như chi phí mất hẳn rồi tiếp tục trừ phần giảm giá. Theo quy ước ở đây, giảm giá hoặc thiếu thu hồi của chính tài sản đó đã nằm trong R và c_asset, không được ghi lại trong D. Nếu có một khoản phạt độc lập, khoản đó được xét riêng.

Đối với tài sản đã sở hữu trước t, giá mua quá khứ không phải khoản chi mới của hành động. Cần so cùng tài sản ở a và a0 để xác định phần giá trị thay đổi hoặc cơ hội bị mất. Cũng không mặc định dùng tài sản sẵn có là miễn phí về kinh tế. Nếu một tài sản phục vụ nhiều đề xuất, sổ danh mục phải giữ một tiền mua và một giá trị thu hồi, tránh nhân toàn bộ chi phí cho từng đề xuất.

## Các nhóm chi phí còn lại

Chọn một đồng quy chiếu đã xác minh để mô tả chi phí bằng tiền. Gọi F_trade là phí thị trường mua và bán, F_net là phí mạng, F_loan là lãi và phí vay, F_hire là phí thuê quyền sử dụng hợp lệ, F_coord là tiền thuê dịch vụ phối hợp và O_own là chi phí cơ hội vốn tự có. Những khoản này không âm, có cùng đơn vị tiền và được định nghĩa không trùng nhau. C_effort là công sức chưa nằm trong phí dịch vụ, đo bằng đơn vị lợi ích χ.

Gọi λ_i là số đơn vị χ tương ứng một đơn vị tiền quy chiếu khi sử dụng quy đổi tuyến tính. Nếu utility được đo bằng chính đồng tiền đó thì phép quy đổi là đồng nhất theo đơn vị; nếu utility dùng điểm chủ quan thì λ phải được đặc tả riêng. Cấu trúc chi phí là:

$$
C_{ij}(a,z)=\lambda_i\left[
\sum_l c_l^{asset}(a,z)+F^{trade}_{ij}(a,z)
+F^{net}_{ij}(a,z)+F^{loan}_{ij}(a,z)
+F^{hire}_{ij}(a,z)+F^{coord}_{ij}(a,z)
+O^{own}_{ij}(a,z)\right]+C^{effort}_{ij}(a,z).
\tag{4}
$$

C có đơn vị χ. Công thức dùng để phân loại và cộng các nguồn lực mất ròng sau khi đã xác minh đơn vị. Chưa đủ dữ liệu cho một khoản có thể phát sinh thì phải giữ thiếu, không điền bằng không. Khoản bằng không chỉ hợp lệ khi cấu trúc hành động đã xác định không sử dụng loại hoạt động đó.

Lãi vay được tính theo hợp đồng và dư nợ thực tế, không lấy toàn bộ vốn gốc làm chi phí kinh tế. Chi phí cơ hội chỉ áp cho phần vốn tự có không còn tiếp cận phương án thay thế khả thi. Không tính lãi vay và cùng một chi phí cơ hội lên toàn bộ vốn mà không tách nguồn.

Quy ước cơ sở là ghi dòng tiền danh nghĩa trong chân trời H và tách chi phí sử dụng vốn. Nếu chọn cách chiết khấu sau này, cần xử lý đồng bộ mọi khoản thu, chi, giải ngân và trả nợ. Không vừa chiết khấu theo một suất sinh lời vốn tự có vừa trừ lại toàn bộ khoản cơ hội đã được phản ánh bởi cùng quy ước.

Chi phí có thể chắc chắn phát sinh khi một nghĩa vụ đã được kích hoạt hoặc phụ thuộc vào trạng thái. Phí đã trả và phí cam kết không được nhân với xác suất thắng như thể chỉ trả khi thắng. Giá thu hồi, khoản chuyển giao theo điều kiện hoặc tổn thất rủi ro cần được tính theo trạng thái tương ứng.

## Chuyển giao và tổn thất trong hàm lợi ích

Khoản hối lộ hoặc chuyển giao chiến lược giữa các tác tử được giữ ở T_out của bên trả và T_in của bên nhận theo 3.1.1. Nó không đồng thời trở thành một thành phần C_bribe trong công thức chi phí. Tiền bảo chứng có thể làm tăng nhu cầu vốn trước khi chuyển giao thực sự phát sinh. Phí giao dịch hoặc thiết lập bảo chứng là khoản khác, có thể thuộc C nếu có căn cứ.

Tổn thất D chỉ chứa những khoản chưa được ghi ở C, T hoặc v, chẳng hạn chế tài độc lập hoặc tổn thất danh tiếng có quy tắc định giá. Chưa có dữ liệu để tự khẳng định một hình phạt hoặc xác suất bị phạt tại Decentraland. Việc một khoản có tính rủi ro không tự quyết định nó phải thuộc D; phần mất giá đã nằm trong chi phí tài sản vẫn thuộc C theo quy ước đã chọn.

Những khoản dịch vụ mua từ bên ngoài phạm vi tác tử có thể được ghi trong C. Nếu sau này chính bên cung cấp dịch vụ được đưa thành tác tử chiến lược với chuyển giao nội bộ, sổ hạch toán phải chuyển khoản phù hợp sang T_out/T_in và bỏ bản ghi trùng.

## Khả thi của kênh huy động VP

Khả thi tài chính chỉ là một phần của mặt nạ F_ij(a,t). Hành động còn phải thỏa quyền ký, thời gian, cấu hình strategy và trạng thái tài sản hoặc quyền tại snapshot. Lượng VP mới phải được xác định qua scoring, không bằng số tiền chi nhân một tỷ lệ VP cố định.

Mua MANA cần kiểm số dư trên đúng chuỗi và block. LAND, ESTATE và NAME cần kiểm đúng hợp đồng, quyền sở hữu và đặc điểm tài sản. Ủy quyền cần cạnh có hiệu lực, quyền ghi đè và cách tránh đếm cùng VP hai lần. Strategy thuê trong metadata mang tên decentraland-rental-lessors, nên không thể mặc định người thuê LAND nhận VP.

Không giả định mua hoặc vay sau block snapshot làm tăng VP của một đề xuất đang diễn ra. Với khoản vay nhanh hoàn trả trong cùng giao dịch, trước hết phải kiểm trạng thái mà scoring thực sự đọc, nguồn tài sản, thời điểm hoàn trả và quyền còn hiệu lực. Khái niệm giao dịch tham khảo [hướng dẫn Aave V3](https://aave.com/docs/aave-v3/guides/flash-loans); đây không phải chứng cứ có đường tấn công khả thi trong Decentraland. Phân tích chiến lược chi tiết được để ngoài phạm vi mục này.

## Khả năng sử dụng dữ liệu hiện có

| Dữ liệu | Có thể sử dụng | Phần chưa đủ căn cứ |
|---|---|---|
| Giá MANA lịch sử | Giá theo ngày đúng thời kỳ và đơn vị, với giới hạn thời điểm được biết | Giá thực thi khối lượng lớn, phí và thanh khoản theo thời điểm |
| Sổ lệnh MANA/USDT | Ảnh giá và lượng hiển thị ngày 17/11/2026 | Thanh khoản năm 2021–2023, chuyển đổi USDT/USD và phản ứng thị trường |
| Sales LAND, ESTATE, NAME | Khóa tài sản, thời điểm, giao dịch và giá nguyên gốc trong phạm vi truy vấn | Token/đơn vị thanh toán đầy đủ, chào bán có thể tiếp cận và giá thu hồi |
| Dữ liệu thuê | Người cho thuê, người thuê, thời hạn và giá nguyên gốc | Đơn vị tiền và quyền VP theo hợp đồng/strategy |
| VP theo nguồn | Trọng số phiếu và tham số cấu hình của đề xuất | Chi phí mua quyền, ngân sách tiền và tổng thể ví đủ điều kiện |
| Receipt thực thi | Thông tin phí mạng của đúng giao dịch nếu đầy đủ | Quy thuộc chi phí cho hành động tấn công và quy đổi USD |

Các bảng NFT và thuê vẫn giữ cờ chưa xác minh tiền thanh toán và đơn vị. Vì vậy, không tự chia mọi giá nguyên gốc cho một hệ số rồi gọi là MANA hoặc USD. Dữ liệu members và ủy quyền được lấy ở thời điểm sau cũng không được coi là trạng thái lịch sử tại snapshot.

Chưa đủ dữ liệu để tính một hàm chi phí tấn công tổng thể bằng USD. Những tham số còn thiếu gồm ngân sách riêng, tín dụng có thể tiếp cận, phí lịch sử, thanh khoản, giá trị thu hồi, chi phí phối hợp và cơ hội. Chúng cần có nguồn riêng hoặc được công bố là giả định, không được suy từ lựa chọn bỏ phiếu.

## Liên kết với điều kiện lựa chọn

Giữ phương án a0 và lợi ích tăng thêm ở 3.1.1:

$$
\Delta\bar U_{ij}(a;a_0)
=\bar U_{ij}(a\mid I,m)-\bar U_{ij}(a_0\mid I,m).
\tag{5}
$$

ΔU có đơn vị χ và được tính từ kỳ vọng đúng theo từng hành động, bao gồm giá trị tài sản, chuyển giao, chi phí và tổn thất. Hai phương án phải có cùng trạng thái ban đầu, thông tin và cách xử lý thời gian. a0 vẫn có thể bao gồm hành vi bỏ phiếu cơ sở.

Để được xem xét lựa chọn, hành động phải hợp lệ trong F và có ΔU vượt mức cải thiện ε_i trong tập cân nhắc của tác tử. Điều kiện vốn K≤b không tương đương điều kiện lợi ích. Một hành động có lợi ích kỳ vọng tăng thêm vẫn có thể thiếu tiền ban đầu; một hành động đủ vốn vẫn có thể không đáng thực hiện.

Khi các yếu tố khác cố định, tăng b mở rộng hoặc giữ nguyên tập khả thi, nhưng không bắt buộc tăng động cơ của cùng hành động. Tăng phí chắc phải trả có thể vừa làm thiếu vốn vừa giảm lợi ích tăng thêm. Tăng chi phí cơ hội có thể giảm động cơ mà không làm tăng tiền phải trả ngay. Giảm giá trị thu hồi có thể gây thiếu tiền trả nợ muộn dù vốn mở hành động không đổi. Các nhận định này là quan hệ có điều kiện của mô hình, chưa phải kết quả mô phỏng.

Khung ngân sách và chi phí hiện đủ để chuyển sang đặc tả trò chơi hối lộ công khai ở mục 3.2.1. Trước khi giải hoặc lập trình, cần hoàn thiện người chơi, thông tin, điều kiện cam kết và thanh toán, payoff, dữ liệu ngân sách, quyền VP và chi phí. Khi những yếu tố đó chỉ là giả định, kết luận tiếp theo phải được trình bày như kết quả lý thuyết có điều kiện, không phải bằng chứng hành vi thực nghiệm của Decentraland.
