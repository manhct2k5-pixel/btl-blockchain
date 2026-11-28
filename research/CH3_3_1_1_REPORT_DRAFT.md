# 3.1.1. Không gian tác tử và hàm lợi ích

Mục này xác định đơn vị ra quyết định, nguồn lực, thông tin và cách đánh giá lợi ích trong mô hình nghiên cứu Decentraland DAO. Nội dung tập trung vào động lực kinh tế của hành vi thao túng theo RQ2. Các trạng thái và quy tắc cập nhật được xác định để có thể nghiên cứu diễn biến tương tác theo RQ3 và so sánh tác động của cơ chế phòng thủ theo RQ4 ở các bước tiếp theo. Mục này chưa xây dựng chiến lược tấn công, hàm chi phí cụ thể hoặc kết quả mô phỏng.

## Cơ sở dữ liệu và đơn vị tác tử

Baseline đã xử lý 2.852 đề xuất và 177.729 phiếu. Tổng số phiếu, tổng VP và VP từng lựa chọn được tái tính từ phiếu, khớp Snapshot trong dung sai công bố. Trong 1.667 đề xuất đủ điều kiện áp dụng quy tắc Governance lịch sử ứng viên trước khi lọc theo độ khớp, 1.276 đề xuất khớp nhãn Governance lưu trữ. Tỷ lệ 76,54% này đánh giá khả năng tái dựng outcome theo phạm vi bằng chứng hiện có, không phải xác suất thao túng thành công hoặc xác suất thực thi một đề xuất.

Dữ liệu cho phép quan sát địa chỉ ví, VP theo đề xuất, thành phần VP, lựa chọn và thời điểm gửi phiếu còn được lưu. Tuy nhiên, dữ liệu chưa cho biết đầy đủ chủ thể kiểm soát ví, sở thích, lợi ích riêng, ngân sách, thông tin ngoài chuỗi hoặc các hành vi hối lộ. Vì vậy, một ví được sử dụng làm mã đơn vị quan sát, không được coi là một con người đã định danh.

Trong mô hình, i biểu thị đơn vị ra quyết định và j biểu thị đề xuất. Khi kết nối với dữ liệu, mã i được gắn với địa chỉ ví. Nếu cần mô hình hóa một tổ chức hoặc người điều khiển nhiều ví, quan hệ đó phải có bằng chứng riêng hoặc được công bố là một cấu trúc giả định. Không suy quan hệ cùng chủ từ việc các ví bỏ phiếu giống nhau.

Bộ đầu vào phân tích sâu hiện có gồm 1.006 đề xuất, 60.804 phiếu và 5.921 ví. Đây là mẫu C đã được chọn theo điều kiện có liên quan đến outcome. Mẫu phù hợp cho phát lại và phân tích trường hợp có điều kiện, nhưng không phải tập kiểm định độc lập cho hành vi hoặc tổng thể ví đủ điều kiện. Đặc biệt, nghiên cứu chưa suy số người không tham gia từ danh sách ví đã từng bỏ phiếu.

## Vai trò và thuộc tính tác tử

Mô hình sử dụng một lớp tác tử biểu quyết cơ sở. Tác tử có thể có ưu tiên khác nhau đối với kết quả quản trị, lượng VP khác nhau và chi phí tham gia khác nhau. Tác tử có VP lớn được mô tả bằng thuộc tính nguồn lực, thay vì một loại hành vi riêng. Cách tổ chức này tránh suy luận rằng nắm giữ nhiều VP đồng nghĩa với có ý định thao túng.

Vai trò có động cơ thao túng được đưa vào như một giả định kịch bản. Tác tử mang vai trò này cân nhắc hành động tác động đến biểu quyết nhằm tăng lợi ích riêng. Họ vẫn có phương án không tấn công và có thể lựa chọn phương án đó khi hành động thao túng không khả thi hoặc không mang lại lợi ích tăng thêm đủ lớn. Vai trò mô phỏng không được gán thành nhãn cho ví thật chỉ từ dữ liệu phiếu.

| Thành phần | Mục tiêu và nguồn lực | Vai trò trong mô hình |
|---|---|---|
| Tác tử biểu quyết cơ sở | Đạt trạng thái quản trị được ưa thích với VP hợp lệ, cân nhắc chi phí và rủi ro | Là nền đối chứng cho hành vi và kết quả |
| Thuộc tính VP lớn | Cùng loại mục tiêu với tác tử cơ sở, khác mức nguồn lực biểu quyết | Cho phép nghiên cứu dị biệt ảnh hưởng mà không gán động cơ |
| Vai trò thao túng giả định | Tăng lợi ích riêng bằng hành động tác động quá trình biểu quyết, trong giới hạn nguồn lực | Cung cấp đối tượng quyết định phục vụ RQ2 |
| Giám sát nếu cần bổ sung | Cân nhắc tổn thất quản trị tránh được so với chi phí kiểm tra và can thiệp | Chỉ trở thành tác tử riêng khi cần hành vi giám sát tự chủ |

Giám sát mặc định được giữ ở cấp quy trình môi trường. Quy trình này tiếp nhận tín hiệu và áp dụng quyền đã được đặc tả, không tự biết ý định riêng tư hoặc tự có quyền hủy đề xuất. Một cơ chế phòng thủ không nhất thiết cần tác tử giám sát. Vì vậy, mô hình tối thiểu chưa tạo một tổ chức giám sát có ngân sách và hành vi riêng khi chưa cần thiết để giải thích câu hỏi nghiên cứu.

## Trạng thái, thông tin và hành động

Trạng thái tác tử được biểu diễn:

$$
s_{ij}(t)=\left(w_{ij},c_{ij}(t),I_{ij}(t),\theta_{ij},b_i(t),r_{ij}\right).
$$

Trong đó w_ij là VP có hiệu lực cho đề xuất, c_ij là lựa chọn hiện hành hoặc trạng thái chưa có phiếu, I_ij là thông tin được phép biết tại thời điểm t, θ_ij là các tham số đánh giá lợi ích và niềm tin, b_i là ngân sách tiền nếu được sử dụng, còn r_ij là vai trò trong kịch bản. Những tham số chưa quan sát được không được mặc định bằng 0.

VP gắn với đề xuất và snapshot cụ thể. Nó không đồng nhất với tiền, không được cộng qua nhiều đề xuất thành tài sản của một tác tử. VP ủy quyền đã nằm trong tổng VP của phiếu nên không được cộng thêm lần nữa. Trong chế độ phát lại, mô hình sử dụng VP quan sát. Trong chế độ sinh hành vi, nguồn lực của ví chưa bỏ phiếu không thể được suy ra từ VP của người đã bỏ phiếu.

Tập lựa chọn K_j lấy đúng từ metadata của từng đề xuất. Không tham gia là trạng thái khác với việc chọn abstain. Invalid và abstain chỉ là hành động bỏ phiếu khi thực sự có trong danh sách choices. Quy tắc xác định outcome tiếp tục sử dụng phiên bản ứng viên, ngưỡng, cách xử lý hòa và phép ánh xạ nhãn của Baseline, thay vì áp dụng một công thức Yes lớn hơn No cho mọi đề xuất.

Mỗi hành động phải được kiểm tra tính khả thi trước khi so sánh lợi ích. Điều kiện gồm thời gian còn hiệu lực, lựa chọn hợp lệ, quyền điều khiển, nguồn lực và cách strategy công nhận VP. Mua hoặc huy động tài sản sau block snapshot không tự làm tăng trọng số của cuộc bỏ phiếu hiện tại. Khi chưa xác minh được một kênh tăng VP, mô hình ghi chưa xác minh thay vì cho hành động đi qua như một khả năng đã có.

Thông tin của tác tử chỉ gồm dữ liệu proposal và tín hiệu đã có thể nhận trước thời điểm ra quyết định, cùng thông tin riêng được giả định rõ. Tổng VP sau đóng, Gini cuối kỳ, danh sách ví sẽ tham gia và status tương lai không thuộc thông tin ban đầu. Dữ liệu retained thiếu lịch sử đầy đủ của các lần thay phiếu, nên cũng chưa đủ để khẳng định đã khôi phục chính xác bảng điểm tạm thời mà tác tử từng nhìn thấy.

Sự kiện cùng một giây được xử lý theo lô. Mọi quyết định trong lô dùng trạng thái trước lô, sau đó mới cập nhật chung. Quy ước này tránh tạo lợi thế thông tin chỉ vì một ví đứng sau trong CSV.

## Hàm lợi ích kỳ vọng

Công thức khởi đầu của nghiên cứu là:

$$
U_i(a)=p_i(a)B_i(a)-C_i(a)-q_i(a)L_i(a).
$$

Công thức diễn tả lợi ích kỳ vọng từ một hành động sau khi trừ chi phí và tổn thất rủi ro. Để sử dụng nhất quán, p phải gắn với một sự kiện tạo lợi ích rõ ràng; B là lợi ích gộp có điều kiện khi sự kiện xảy ra; C là chi phí kỳ vọng; q và L lần lượt là xác suất sự kiện tổn thất và tổn thất kỳ vọng có điều kiện. Xác suất q không mặc nhiên bằng một trừ p.

Đối với tác tử thông thường, lợi ích có thể đến từ chính sách được ưa thích hoặc từ việc duy trì hiện trạng. Đối với vai trò thao túng, lợi ích có thể bao gồm phần giá trị riêng thu được từ trạng thái mục tiêu. Số tiền xin cấp trong một đề xuất không đủ để xác định phần giá trị riêng này. Tương tự, VP hoặc giá MANA không cho phép suy trực tiếp chi phí hành động.

Để biểu diễn nhiều trạng thái kết quả và tránh gộp thắng phiếu với thực thi, nghiên cứu đề xuất:

$$
\bar U_{ij}(a\mid I,m)=
\sum_{z\in\Omega_j}\mu_{ij}(z\mid a,I,m)
\left[v_{ij}(z)+T^{in}_{ij}(a,z)-T^{out}_{ij}(a,z)
-C_{ij}(a,z)-D_{ij}(a,z)\right].
$$

Trạng thái z bao gồm kết quả biểu quyết, kết quả thực thi và sự kiện rủi ro liên quan. μ là phân phối niềm tin chủ quan có tổng bằng một. v là giá trị gộp của trạng thái quản trị. T_in và T_out là chuyển giao nhận và trả nếu một quan hệ chuyển giao cụ thể được mô hình hóa. C là chi phí nguồn lực ròng không thuộc chuyển giao. D là tổn thất rủi ro chưa được tính ở các khoản khác. m biểu thị cơ chế đang xét.

Mọi khoản trong ngoặc phải dùng cùng đơn vị lợi ích χ. Nếu dùng giá trị tiền tương đương và kỳ vọng tuyến tính, mô hình chấp nhận giả định trung lập rủi ro trên thước đo đó. Nếu dùng điểm lợi ích chủ quan, chi phí tiền cũng cần quy tắc quy đổi được công bố. Không cộng trực tiếp USD, VP và điểm danh tiếng. Các mức utility giữa tác tử chưa được xem là so sánh hoặc cộng được để đo phúc lợi cộng đồng.

Công thức này xác định cách tính kỳ vọng khi đã có đầu vào, chưa tạo ra các giá trị đầu vào còn thiếu. Một phiếu đã quan sát không đủ để suy duy nhất sở thích, chi phí, xác suất thành công hoặc mức sẵn lòng nhận một khoản chuyển giao.

Với mục tiêu chỉ đem lại lợi ích khi vừa thắng phiếu vừa được thực thi, thành phần lợi ích rút gọn có dạng:

$$
p^{vote}_{ij}(a)\,
p^{exec\mid vote}_{ij}(a)\,B_{ij}(a).
$$

Đây là xác suất thắng nhân xác suất thực thi có điều kiện khi thắng, không đòi hỏi hai sự kiện độc lập. Trường hợp lợi ích đến từ việc ngăn thực thi hoặc từ giá trị tín hiệu của poll phải được mô tả bằng trạng thái phù hợp trong công thức tổng quát. Không áp cùng một sự kiện thành công cho mọi mục tiêu.

Lợi ích kỳ vọng được tính trước khi biết trạng thái cuối. Lợi ích thực tế được tính bằng cùng các khoản khi trạng thái cụ thể đã xảy ra. Một lần thắng không chứng minh xác suất chủ quan là đúng; receipt thành công cũng chưa chứng minh mọi mục tiêu kinh tế đã hoàn tất.

## Phương án đối chứng và lựa chọn hành động

Để nghiên cứu quyết định thao túng theo RQ2, lợi ích phải được so với phương án không tấn công:

$$
\Delta\bar U_{ij}(a;a_0)=
\bar U_{ij}(a\mid I,m)-\bar U_{ij}(a_0\mid I,m).
$$

a0 là hành vi của cùng tác tử khi không dùng hành động thao túng đang xét. Phương án đó vẫn có thể bao gồm bỏ phiếu cơ sở bằng VP hợp lệ, không nhất thiết là không bỏ phiếu hoặc lợi ích bằng 0. Hai phương án được đặt trong cùng trạng thái ban đầu, thời điểm thông tin và giả định phản ứng của bên khác.

Khi B và L không đổi giữa hai hành động trong mô hình rút gọn:

$$
\Delta\bar U=(p_a-p_0)B-(C_a-C_0)-(q_a-q_0)L.
$$

Biểu thức cho thấy động lực phụ thuộc phần lợi ích và rủi ro tăng thêm. Xác suất đạt mục tiêu vốn đã cao chưa đủ để làm một hành động thao túng có lợi. Nếu hành động không thay đổi phân phối kết quả hoặc tạo lợi ích tham gia riêng nhưng làm tăng chi phí, phần lợi ích tăng thêm sẽ giảm.

Tác tử được giả định hữu trí có giới hạn. Ở mỗi lượt, họ cân nhắc một tập hành động hữu hạn có chứa a0. Họ chọn hành động khả thi có lợi ích tăng thêm lớn nhất trong tập đó nếu giá trị vượt mức cải thiện tối thiểu ε_i. Khi hòa hoặc không vượt ngưỡng, tác tử giữ phương án cơ sở. ε_i phản ánh mức cải thiện cảm nhận, không phải một khoản chi phí được trừ thêm lần nữa. Tập cân nhắc và ε_i chưa được nhận diện từ dữ liệu.

Quy tắc này áp dụng lần lượt cho tham gia, lựa chọn phiếu, yêu cầu huy động VP hợp lệ và quyết định sử dụng hành động thao túng đã được đặc tả ở bước sau. Nếu thiếu utility, chi phí hoặc niềm tin, mô hình ghi quyết định chưa xác định; không tự coi thiếu dữ liệu là không tham gia. Trong chế độ phát lại, phiếu quan sát vẫn có thể được giữ nguyên nhưng không được gọi là lựa chọn do mô hình lợi ích dự báo.

Thông tin được cập nhật sau mỗi lô sự kiện hợp lệ, sau đó tác tử đánh giá lại hành động với cùng quy tắc. Mục này chưa giả định một tốc độ học hoặc xác suất phản ứng. Cách tách trạng thái, lịch cập nhật và đầu vào nhằm làm đặc tả có thể kiểm tra và chuyển giao, phù hợp định hướng mô tả mô hình của [Grimm và cộng sự, 2020](https://www.jasss.org/23/2/7.html).

## Liên kết tham số và giới hạn

| Nhóm | Thành phần sử dụng | Giới hạn suy luận |
|---|---|---|
| Quan sát và tính trực tiếp | Ví, VP, components, choice, thời gian, cấu hình proposal, candidate rule, tổng option và chỉ số tập trung | Chưa có danh tính người, eligible universe hoặc lịch sử đầy đủ mọi phiên bản phiếu |
| Ước lượng mô tả hiện có | Quantile delay và VP từ 487 proposal, 15.216 phiếu B-development | Chỉ mô tả người đã vote; không phải tham số utility hoặc xác suất tham gia toàn DAO |
| Giả định cần hoàn thiện | Giá trị trạng thái, ngân sách, chi phí, niềm tin, tổn thất, tập cân nhắc và ε | Chưa có giá trị số; cần nguồn riêng hoặc giả định minh bạch |

Các tham số phát triển chỉ sử dụng giai đoạn trước năm 2022 theo phân chia hiện có. Dữ liệu năm 2022 và giai đoạn cuối lịch sử không được dùng để hiệu chỉnh rồi gọi là kiểm định độc lập. Mẫu C chọn theo outcome không được dùng để chứng minh mô hình hành vi đúng. Bản thân các kiểm thử Baseline trước đây cũng chỉ kiểm chứng phép kiểm phiếu và chuyển nghĩa quy tắc, không kiểm chứng động cơ tác tử.

Các khoản chuyển giao, chi phí và tổn thất cần được hạch toán tách biệt. Một khoản trả cho tác tử khác không đồng thời là chi phí nguồn lực cùng tên; tài sản mua còn giá trị không được coi toàn bộ là mất hẳn rồi lại trừ tổn thất lần nữa. Những yêu cầu này xác định giao diện cho bước nghiên cứu ngân sách và chi phí tiếp theo, chưa cung cấp một hàm chi phí tấn công.

Khung hiện tại đủ để chuyển sang đặc tả mục 3.1.2 về mặt khái niệm. Trước khi lập trình ABM hành vi, cần chốt phạm vi quần thể, tính khả thi của hành động, thước đo lợi ích, nguồn tham số, mô hình thông tin và tiêu chí kiểm định. Chưa thể kết luận mô hình đã được kiểm chứng thực nghiệm hoặc đã xác định hiệu quả của hành vi thao túng và cơ chế phòng thủ.
