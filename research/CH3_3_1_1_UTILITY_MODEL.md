# Mục 3.1.1: Hàm lợi ích và điều kiện quyết định

Đây là đặc tả lý thuyết phục vụ RQ2, nối với trạng thái động cho RQ3 và giao diện cơ chế cho RQ4. Chưa ước lượng utility, chưa gán lợi ích riêng hoặc xác suất hối lộ, chưa chạy mô phỏng. Các biểu thức dưới đây là đề xuất mô hình, không phải quy tắc kinh tế được quan sát trực tiếp tại Decentraland.

## 1. Đánh giá công thức khởi đầu

$$
U_i(a)=p_i(a)B_i(a)-C_i(a)-q_i(a)L_i(a).
$$

Công thức có thể dùng như một mô hình kỳ vọng rút gọn nếu xác định một sự kiện thành công rõ ràng, B là lợi ích gộp có điều kiện khi sự kiện đó xảy ra, C là chi phí kỳ vọng, q là xác suất của sự kiện tổn thất và L là tổn thất kỳ vọng có điều kiện. Nó ngầm chuẩn hóa lợi ích của các trạng thái ngoài thành công về 0 hoặc đã đưa chúng vào phần nền. Khi trạng thái thất bại cũng đem lại lợi ích/tổn thất khác, công thức chưa đủ.

| Biến | Ý nghĩa được phép dùng | Miền và đơn vị |
|---|---|---|
| a | Hành động trong tập cân nhắc và đã kiểm khả thi | Hữu hạn ở mỗi lượt; không có đơn vị |
| p | Xác suất chủ quan của sự kiện tạo lợi ích, có điều kiện theo thông tin tại t và hành động | [0,1], vô hướng |
| B | Lợi ích gộp kỳ vọng có điều kiện thành công, chưa trừ chi phí/tổn thất ghi riêng | Không âm trong bản rút gọn; đơn vị tiền quy đổi hoặc điểm lợi ích nhất quán |
| C | Chi phí kỳ vọng của hành động, gồm cả chi phí khi thất bại nếu phải chịu | Không âm, cùng đơn vị với B |
| q | Xác suất chủ quan của sự kiện làm phát sinh L, không mặc định bằng 1−p | [0,1], vô hướng |
| L | Tổn thất kỳ vọng có điều kiện sự kiện rủi ro, không gồm khoản đã hạch toán trong C | Không âm, cùng đơn vị với B |
| U | Lợi ích kỳ vọng ròng | Số thực hữu hạn, cùng đơn vị với B |

Nếu chi phí hoặc tổn thất phụ thuộc trạng thái, phải lấy kỳ vọng theo đúng trạng thái. p và q có thể tương quan; không cần giả định độc lập để cộng các thành phần kỳ vọng. q không nhất thiết là xác suất bị phát hiện: nếu L chỉ xảy ra khi bị chế tài, q phải là xác suất chế tài, hoặc tách chuỗi phát hiện và chế tài có điều kiện. Không tự gán chế tài hoặc mức phạt cho DAO khi chưa có thẩm quyền và bằng chứng.

Đối với người biểu quyết thường, B có thể là giá trị chủ quan của chính sách được thực hiện, không phải tiền nhận được. Đối với vai trò thao túng, B có thể là lợi ích riêng từ outcome mục tiêu, nhưng số tiền xin grant không bằng lợi ích riêng. Với giám sát, lợi ích có thể là tổn thất quản trị tránh được; không mặc nhiên có tiền thưởng.

## 2. Mô hình tổng quát đề xuất

Đặt z là trạng thái cuối trong một tập trạng thái hữu hạn Ω_j. Trạng thái bao gồm kết quả phiếu y, kết quả thực thi x và các sự kiện rủi ro cần thiết. K_j là tập lựa chọn; y có thể có winner và trạng thái ACCEPTED, REJECTED, FINISHED. x phải được định nghĩa theo loại proposal, không đồng nhất với y.

$$
\bar U_{ij}(a\mid I_{ij}(t),m)
=\sum_{z\in\Omega_j}\mu_{ij}(z\mid a,I_{ij}(t),m)
\left[v_{ij}(z)+T^{in}_{ij}(a,z)-T^{out}_{ij}(a,z)
-C_{ij}(a,z)-D_{ij}(a,z)\right].
\tag{1}
$$

* μ là phân phối niềm tin chủ quan, không âm và có tổng bằng 1. Nó bao gồm niềm tin về hành động của bên khác và quá trình thực thi, chưa được hiệu chỉnh.
* v là giá trị gộp mà tác tử gán cho trạng thái quản trị, có thể âm. Nó loại các khoản chuyển giao, chi phí và tổn thất đã ghi riêng.
* T_in và T_out là chuyển giao nhận/trả, không âm. Chỉ đưa vào khi có một quan hệ chuyển giao cụ thể được mô hình hóa. Mục này không tạo giao dịch hoặc xác suất chấp nhận hối lộ.
* C là chi phí nguồn lực không thuộc chuyển giao, chẳng hạn công sức, phí giao dịch hợp lệ, chi phí cơ hội hoặc chi phí tài trợ ròng khi được đặc tả.
* D là tổn thất rủi ro còn lại, chẳng hạn chế tài hoặc tổn thất danh tiếng quy đổi nếu giả định có căn cứ. Không đặt giá trị số.
* m là nhãn cơ chế, tác động đến tính khả thi và phân phối kết quả, không tự thay sở thích v khi so sánh cơ chế.

Lợi ích thực tế sau khi trạng thái z* xảy ra là:

$$
u^{real}_{ij}(a,z^*)=v_{ij}(z^*)+T^{in}_{ij}(a,z^*)-T^{out}_{ij}(a,z^*)
-C_{ij}(a,z^*)-D_{ij}(a,z^*).
\tag{2}
$$

Một lần thắng hoặc thua không phải ước lượng xác suất thành công. Công thức kỳ vọng không phải kết quả tiền tệ đã thực nhận. μ là đánh giá của tác tử; phân phối khách quan của mô phỏng sau này, nếu có, phải được khai báo riêng, không đồng nhất với μ.

### Đơn vị và giả định về rủi ro

Chọn một đơn vị χ cho mỗi lần so sánh của tác tử. Có thể là USD quy đổi tại thời điểm xác định nếu mọi khoản có căn cứ, hoặc điểm lợi ích chủ quan với quy tắc quy đổi chi phí được công bố. Không cộng trực tiếp VP, MANA, USD, USDT, thời gian và điểm danh tiếng. VP chỉ đi vào tính khả thi/ảnh hưởng biểu quyết, không trực tiếp là khoản tiền trong (1).

Khi mọi khoản là giá trị tiền tương đương và kỳ vọng tuyến tính, mô hình giả định trung lập rủi ro trên thước đo đó. Đây là giả định cấu trúc, chưa được dữ liệu chứng minh. Nếu sau này cần ác cảm rủi ro, có thể áp hàm lõm lên tài sản ròng theo trạng thái rồi lấy kỳ vọng; khi ấy không tiếp tục coi pB−C−qL là công thức tương đương. Chưa chọn dạng hoặc hệ số.

Điểm lợi ích giữa hai tác tử không mặc nhiên so sánh hoặc cộng được. Không lấy tổng utility làm phúc lợi cộng đồng nếu chưa có đơn vị chung và quy tắc quy đổi được giải thích.

## 3. Phân biệt thắng phiếu và thực thi

Với một mục tiêu cần thắng phiếu rồi được thực thi, gọi:

$$
p^{vote}_{ij}(a)=P_i(Y^{target}_j\mid a,I,m),
$$

$$
p^{exec|vote}_{ij}(a)=P_i(X^{target}_j\mid Y^{target}_j,a,I,m).
$$

Khi lợi ích B chỉ xuất hiện nếu cả hai sự kiện xảy ra:

$$
\bar U_{ij}(a)=p^{vote}_{ij}(a)p^{exec|vote}_{ij}(a)B_{ij}(a)
-\bar C_{ij}(a)-q_{ij}(a)\bar L_{ij}(a).
\tag{3}
$$

Đây là quy tắc xác suất có điều kiện, không giả định hai sự kiện độc lập. Nếu p_vote=0 thì xác suất giao bằng 0; p_exec|vote không cần suy từ trạng thái điều kiện chưa xảy ra. Cách an toàn là dùng trực tiếp xác suất giao.

(3) chỉ là một trường hợp của (1), bỏ qua chuyển giao hoặc đã gộp ròng một cách có sổ hạch toán. Không áp (3) máy móc cho mục tiêu ngăn chặn đề xuất, lợi ích tín hiệu của một poll, lợi ích biểu đạt từ việc bỏ phiếu hoặc lợi ích phát sinh dù không thực thi. Những trường hợp đó dùng v(z) và các sự kiện phù hợp trong (1).

Status enacted hoặc receipt thành công không tự chứng minh hoàn thành mục tiêu kinh tế. Dữ liệu hiện có chưa cho phân phối queue/cancel/thực thi đủ để ước lượng p_exec. Tỷ lệ khớp Governance 76,54% của Baseline đo sự phù hợp của quy tắc ứng viên với nhãn lưu, không phải xác suất thực thi, xác suất thắng của tác tử hoặc mức tin cậy để nhân vào utility.

## 4. Áp dụng theo vai trò

| Vai trò | Nội dung v/B | Chi phí và rủi ro cần giữ riêng | Kết luận |
|---|---|---|---|
| Biểu quyết cơ sở | Giá trị của chính sách hoặc duy trì hiện trạng; có thể có lợi ích biểu đạt | Công sức, chi phí cơ hội, phí có thực; không mặc định phạt vì bỏ phiếu khác số đông | (1) phù hợp; pB chỉ đủ khi thật sự có một sự kiện hưởng lợi |
| VP lớn | Cùng cấu trúc với cơ sở; w lớn có thể đổi phân phối kết quả | Không giả định chi phí bằng VP hoặc sở thích khác | Không cần hàm utility riêng chỉ do w lớn |
| Có động cơ thao túng | Lợi ích riêng của trạng thái mục tiêu, giữ riêng lợi ích chính sách nền | Chuyển giao trả/nhận, chi phí huy động ròng và rủi ro có căn cứ | Dùng ΔU để quyết định, không chỉ dùng B hoặc khoảng cách VP |
| Giám sát tự chủ nếu bổ sung | Giá trị quản trị của trạng thái an toàn hoặc thiệt hại tránh được | Chi phí kiểm tra/can thiệp, tổn thất báo sai nếu có | Dùng (1) theo lợi ích gia tăng; không đồng nhất tổn thất tránh được với hai khoản thưởng |

Không định giá toàn bộ grant cho một tác tử. Nếu B chứa phần tiền nhận được từ grant thì khoản đó không đồng thời ghi là T_in. Nếu khoản thanh toán giữa hai tác tử được mô hình hóa, ghi ở T_out của bên trả và T_in của bên nhận với cùng điều kiện sự kiện, đơn vị và thời điểm; không suy phúc lợi xã hội tăng chỉ vì có chuyển tiền.

## 5. Phương án cơ sở và lợi ích tăng thêm

Đối với vai trò thao túng, a0 là **không sử dụng hành vi thao túng đang xét**, nhưng vẫn có thể bỏ phiếu cơ sở bằng VP hợp lệ và sở thích của chính mình. Không đồng nhất a0 với không bỏ phiếu, thất bại hoặc utility bằng 0.

Đối với quyết định tham gia của tác tử chưa vote, a0 là giữ trạng thái chưa vote tại lượt đó. Đối với người đã vote, a0 là giữ phiếu hiện hành. Tại hạn đóng, chờ không còn là hành động khả thi tiếp diễn.

$$
\Delta\bar U_{ij}(a;a_0,I,m)=\bar U_{ij}(a\mid I,m)-\bar U_{ij}(a_0\mid I,m).
\tag{4}
$$

Hai vế phải cùng proposal, thời điểm thông tin, trạng thái ban đầu, đơn vị, phạm vi thời gian và giả định hành vi của bên khác. Sở thích và nguồn lực ban đầu không bị đổi chỉ để làm hành động thao túng hấp dẫn hơn; bên khác vẫn được phản ứng theo cùng quy tắc nếu hành động tạo tín hiệu khác. Chi phí chìm đã phát sinh giống nhau ở hai vế sẽ triệt tiêu, không tính lại như chi phí biên.

Trong trường hợp rút gọn có B và L không đổi giữa a và a0:

$$
\Delta\bar U=(p_a-p_0)B-(\bar C_a-\bar C_0)-(q_a-q_0)L.
\tag{5}
$$

p ở đây là xác suất đúng sự kiện hưởng lợi. Khi B hoặc L thay đổi theo hành động, phải dùng hiệu của từng tích, không dùng (5). (5) làm rõ động lực RQ2: tác tử quan tâm phần xác suất lợi ích tăng thêm so với chi phí và rủi ro tăng thêm. Xác suất thắng chung cao chưa chứng minh một phiếu hoặc một hành động có giá trị biên lớn.

Nếu một phiếu không làm thay đổi phân phối trạng thái, không tạo chuyển giao/lợi ích biểu đạt và có chi phí tăng dương, ΔU của phiếu đó âm. Nếu lợi ích tham gia không phụ thuộc kết quả được đưa vào, phải ghi rõ trong v hoặc thành phần riêng, không che trong p_vote.

## 6. Lựa chọn hợp lý trong thông tin hạn chế

Mô hình chính dùng quy tắc của AGENT_MODEL: xét một tập hành động hữu hạn mà tác tử có thể cân nhắc, chấm ΔU bằng niềm tin chủ quan, hành động chỉ khi giá trị lớn nhất vượt ε_i. Đây là điều kiện đủ cho quyết định trong mô hình, không phải khẳng định một cân bằng Nash hoặc quy luật đã được nhận diện từ dữ liệu.

Với một a đã biết đầy đủ, điều kiện chọn là:

$$
a\in A^{consider}_{ij}(t),\quad F_{ij}(a,t)=\text{hợp lệ},
\quad \Delta\bar U_{ij}(a)>\epsilon_i,
\tag{6}
$$

đồng thời a đạt điểm lớn nhất trong tập đang xét. ε_i là ngưỡng cải thiện cảm nhận, không phải một khoản chi được trừ lần hai. Quy tắc hòa và giữ a0 xem AGENT_MODEL.

Nếu chỉ có khoảng giá trị được chứng minh hoặc giả định công bố, có thể xác định khoảng ΔU thay vì một số. Chỉ kết luận có lợi chắc chắn khi cận dưới vượt ε; chỉ kết luận không đạt khi cận trên không vượt ε. Trường hợp khoảng cắt ngưỡng ghi chưa xác định. Phải bảo toàn quan hệ phụ thuộc giữa xác suất/chi phí khi lấy cận, không ghép tùy ý các cực trị bất khả thi.

Nếu không có cả giá trị lẫn khoảng có căn cứ, kết quả là thiếu thông tin. Không đặt μ đều, p=0,5, q=0, chi phí=0 hoặc ε=0 làm mặc định ẩn. Chưa có quy tắc ngẫu nhiên, nhiệt độ lựa chọn hoặc hệ số học. Công thức (1) vẫn xác định rõ đầu vào cần có trước khi lập trình.

## 7. Sổ hạch toán tránh tính trùng

| Khoản | Cách ghi | Điều không được làm |
|---|---|---|
| Tổng VP và components | Nguồn lực/tally, ngoài các khoản tiền utility | Cộng delegated VP thêm hoặc coi VP là tiền |
| Chuyển giao giữa tác tử | T_in/T_out theo cùng sự kiện thanh toán | Đưa cùng khoản vừa vào T_out vừa vào C |
| Tiền mua tài sản còn giá trị | Chi phí nguồn lực ròng theo chân trời đánh giá, sau phần giá trị thu hồi có căn cứ | Coi toàn bộ giá mua là mất hẳn rồi lại trừ tài sản mất trong D |
| Vốn gốc khoản vay hoàn trả | Ràng buộc dòng tiền/ngân sách; chi phí kinh tế tách lãi, phí và tổn thất ròng | Trừ vốn gốc hai lần hoặc mặc định vay tạo VP hợp lệ |
| Phí giao dịch/công sức | C nếu phát sinh và được định giá | Mặc định vote off-chain luôn có gas on-chain |
| Chế tài/rủi ro danh tiếng | D có điều kiện sự kiện, chưa có số | Ghi cả kỳ vọng qL trong C và trừ qL lần nữa |
| Chi phí chìm | Giữ trong mô tả trạng thái, triệt tiêu nếu giống nhau trong ΔU | Đếm lại ở mỗi vòng ra quyết định |
| Lợi ích ngăn thiệt hại của giám sát | Hiệu v giữa trạng thái hoặc lợi ích tránh tổn thất có định nghĩa | Cộng đồng thời giá trị an toàn và toàn bộ tổn thất tránh được cho cùng hiệu |

Mọi khoản tương lai cần cùng chân trời và quy ước chiết khấu nếu có. Chưa chọn lãi suất hoặc chân trời số. Ngân sách tiền để thực hiện hành động khác với chi phí ròng trong utility; một hành động có ΔU dương vẫn có thể không đủ thanh khoản để làm.

## 8. Điều kiện sử dụng và nguồn phương pháp

Mô hình có thể giải thích RQ2 bằng các bất đẳng thức có điều kiện; trạng thái thông tin và phản ứng nối sang RQ3; nhãn m cho phép giữ tiêu chí lợi ích nhất quán khi sau này nghiên cứu RQ4. Chưa có kết quả về tác động quy mô lớn, hiệu quả phòng thủ hoặc tham số utility thực nghiệm.

Tư tưởng phân biệt lựa chọn, dị biệt tác tử và phần không quan sát tham khảo [McFadden, 2000, Economic Choices](https://www.nobelprize.org/uploads/2018/06/mcfadden-lecture.pdf). Các phương trình (1)–(6) là đặc tả của nghiên cứu này, không sao chép một mô hình Decentraland đã được tác giả đó kiểm định. Không áp một mô hình logit hoặc giả định phân phối nhiễu chỉ từ trích dẫn này.
