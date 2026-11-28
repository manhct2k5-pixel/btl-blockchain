# 3.2.1. Lợi ích từng bên và điều kiện chấp nhận

Các ký hiệu và ba chế độ E, P, U được định nghĩa trong GAME_MODEL. Mọi biểu thức là lý thuyết có điều kiện, chưa nhận diện payoff hoặc giao dịch hối lộ thực tế.

## 1. Tách giá trị nền và chuyển giao mới

Với người chơi k∈{A}∪N, đặt:

$$
V_k(h,x)=
\sum_z\mu_k(z\mid h,x,I,m)
\left[v_k(z)+\widehat T_k^{in}(z)-\widehat T_k^{out}(z)
-C_k(h,x,z)-D_k(h,x,z)\right].
\tag{P1}
$$

V_k có đơn vị χ_k và là payoff kỳ vọng chưa gồm **khoản hối lộ mới đang xét**. Dấu mũ trên T chỉ các chuyển giao nền nếu đã có trong a0, không phải khoản η. C và D giữ nghĩa 3.1; v gồm thành phần giá trị tài sản đã tách ở 3.1.2 khi có. μ_k không âm và có tổng bằng 1; giá trị của từng người có thể khác nhau và không cộng được như tiền.

Công thức không dùng chung B cho hai bên. A có lợi ích mục tiêu riêng, còn người nhận có giá trị chính sách, chi phí và tổn thất riêng. Lựa chọn giống nhau hoặc VP lớn không xác định những giá trị này.

η_i≥0 là tiền danh nghĩa cùng đồng thanh toán, λ_i>0 là χ_i/tiền. Với E lý tưởng, xác minh và thực thi thanh toán đúng theo hợp đồng:

$$
U_i(h,x)=V_i(h,x)+\lambda_i\eta_i x_i,\qquad
U_A(h,x)=V_A(h,x)-\lambda_A\sum_{i\in N}\eta_i x_i.
\tag{P2}
$$

Khoản tiền đi từ A sang i đúng một lần; T_out của A và T_in của i là cùng số tiền, nhưng giá trị utility quy đổi khác nhau do λ. Không thêm “chi phí hối lộ” vào C. Phí bảo chứng, phối hợp và huy động vốn vẫn trong C, không nằm trong η. Chi phí cơ hội khoản bị khóa nằm trong C theo quy ước 3.1.2; số tiền khóa không tự là một khoản mất ròng thứ hai.

(P2) trả theo hành động, kể cả khi outcome chung không đạt mục tiêu. Nếu ràng buộc thanh toán khác, phải thay quy tắc T, không giữ nguyên kết luận của trò chơi E.

## 2. Người nhận so với phương án từ chối

Giữ h và hành động x_-i của người khác cố định. Đặt phần utility phi chuyển giao phải đánh đổi:

$$
d_i(h,x_{-i})=
V_i(h,0,x_{-i})-V_i(h,1,x_{-i}).
\tag{P3}
$$

d_i có đơn vị χ_i, có thể dương, bằng 0 hoặc âm. Nó gộp chênh giá trị chính sách, thực thi, cơ hội và rủi ro đã hạch toán; không trừ lại chúng như các khoản “chi phí đạo đức” mới nếu đã nằm trong V. Không có một d_i thực nghiệm được suy từ choice hoặc số tiền xin grant.

Với E:

$$
\Delta U_i(1;0\mid h,x_{-i})=
\lambda_i\eta_i-d_i(h,x_{-i}).
\tag{P4}
$$

Đây là lợi ích lệch đơn phương trong cùng lịch sử công khai, khác với so cả trò chơi với không có đề nghị. Trong cân bằng chính xác:

* x_i=1 là phản ứng tối ưu nếu λ_iη_i≥d_i.
* x_i=0 là phản ứng tối ưu nếu λ_iη_i≤d_i.
* Tại bằng nhau, cả hai là tối ưu; một hỗn hợp cũng có thể tối ưu.

Nếu V_i không phụ thuộc η_i trong phạm vi đang xét và λ cố định, d_i/λ_i là ngưỡng tiền có điều kiện trên x_-i. Với d_i>0, cần bù ít nhất phần đánh đổi đó trong tiêu chuẩn chấp nhận yếu. Với d_i<0, người này vốn đã thích hành động mục tiêu trong bối cảnh đó, không chứng minh chuyển giao làm thay đổi hành vi.

V có thể thay đổi khi mức tiền làm thay đổi tổn thất, thuế, tín hiệu hoặc phản ứng. Khi đó (P4) vẫn là điều kiện đúng theo h, nhưng không được coi d_i là một ngưỡng cố định độc lập η. Khi người khác trộn chiến lược, thay d_i bằng kỳ vọng theo hỗn hợp của họ; không gán xác suất chấp nhận tùy ý.

### Liên hệ ε và hành vi cơ sở

Nếu áp quy tắc hành vi 3.1.1, tác tử chuyển khi λ_iη_i−d_i>ε_i và giữ cơ sở khi không vượt. Đây là quy tắc khác với quan hệ phản ứng tối ưu yếu của Nash. Tại ε=0, giữ cơ sở lúc hòa là một cách chọn trong tập phản ứng tối ưu. Tại ε>0, từ chối khi vẫn có lợi ích dương nhỏ có thể vi phạm Nash chính xác; chỉ đánh giá xấp xỉ nếu chênh lệch tốt nhất được kiểm.

F hợp lệ là điều kiện trước (P4): người không có quyền vote hoặc không thể thay phiếu đúng hạn không trở thành người nhận có thể thực hiện chỉ vì η cao. Chi phí tiền của người nhận cũng cần đủ vốn theo lịch.

## 3. Rủi ro không được trả tiền

Gọi π_i(h,x_-i) là xác suất có điều kiện nhận đủ η_i nếu i thực hiện hành động 1, theo niềm tin và điều kiện thanh toán đã đặc tả. Với quy đổi tuyến tính, nếu không thanh toán thì nhận 0:

$$
\Delta\bar U_i=\lambda_i\pi_i\eta_i-d_i.
\tag{P5}
$$

π vô hướng thuộc [0,1]; d phải bao gồm tác động rủi ro khác chưa nằm trong chuyển giao. (P5) đòi điều kiện này về trả đủ hoặc không trả; với thanh toán một phần, dùng kỳ vọng số tiền thực nhận. Không trả khoản hứa không tự tạo thêm tổn thất D bằng đúng khoản tiền chưa nhận, vì khoản đó đã không nằm trong T_in.

Nếu π>0 và d>0, ngưỡng chấp nhận yếu là η_i≥d_i/(λ_iπ_i), khi d và π không đổi theo η. Nếu π=0 và d>0, không mức η hữu hạn nào bù được qua lời hứa đó. Nếu d=0, không trả tạo trạng thái hòa, không tự bảo đảm đổi phiếu.

π không phải xác suất chấp nhận và không phải tỷ lệ khớp Baseline. Trong trò chơi P có lượt A chọn trả, π phải được suy từ hành vi tối ưu ở lượt đó dưới giả định thông tin đầy đủ. Trong trò chơi E lý tưởng, π=1 là thuộc tính định nghĩa của cơ chế giả định. Khi chất lượng cam kết không rõ, không tự lấy π=1; cần trò chơi niềm tin riêng.

Nếu hợp đồng trả chỉ khi outcome đạt, π còn phụ thuộc khả năng đạt outcome khi các bên khác phản ứng. Đó là một trò chơi khác so với trả theo hành động cá nhân, có thêm vấn đề phối hợp.

## 4. Bên đề nghị và lợi ích tăng thêm

Gọi σ(h) là cấu hình chiến lược tiếp diễn sau h, có thể hỗn hợp. Chọn σ0 là cân bằng của trò chơi không đề nghị để định nghĩa a0 trong phân tích cân bằng. Utility cơ sở của A không mặc định bằng 0.

$$
G_A(h;\sigma)=
\mathbb E_{\sigma(h)}
\left[V_A(h,x)-\lambda_A\sum_i\eta_i x_i\right]
-\mathbb E_{\sigma_0}\left[V_A(\varnothing,x)\right].
\tag{P6}
$$

G_A có đơn vị χ_A, chính là ΔU_A của cả hành động đưa đề nghị so với a0. Phí tạo hợp đồng, phối hợp, tài trợ và tổn thất thuộc V_A qua C/D; không trừ lại ngoài (P6). Các khoản sunk cost giống nhau ở hai nhánh triệt tiêu.

Ở trường hợp rút gọn có một mục tiêu chỉ tạo lợi ích khi thắng phiếu rồi thực thi, phần tăng lợi ích mục tiêu là:

$$
\left[p_A^{vote}(h)p_A^{exec\mid vote}(h)
-p_A^{vote}(a_0)p_A^{exec\mid vote}(a_0)\right]B_A.
\tag{P7}
$$

B_A có đơn vị χ_A, các p là xác suất có điều kiện được định nghĩa, không phải số mặc định. Nếu p_vote=0, dùng xác suất giao để tránh xác suất điều kiện không xác định. Trừ khỏi (P7) chênh chi phí, chuyển giao thực trả và tổn thất đúng như (P6). Trường hợp lợi ích ngăn chặn hoặc poll tín hiệu phải dùng V tổng quát.

Người nhận có thể chấp nhận mà outcome không đổi, và A vẫn phải trả trong E. Vì vậy chấp nhận riêng lẻ không chứng minh G_A>0 hoặc thành công. Ngược lại, một người có thể nhận tiền cho điều vốn định làm; phải giữ phản thực tế không trả tiền để xác định ảnh hưởng tăng thêm.

## 5. Ngân sách và tiền phải khóa

Trong E, A khóa nghĩa vụ lớn nhất có thể phát sinh. Trong mô hình cùng một đồng, không có dòng tài trợ khác và phí thiết lập f_cash phải trả tại lúc mở, một điều kiện tại thời điểm đó là:

$$
f^{cash}(h)+\sum_i\eta_i\le b_A(t).
\tag{P8}
$$

f_cash, η và b cùng đơn vị tiền. Đây là trường hợp đơn giản tại một thời điểm, chưa thay toàn bộ lịch K_A(h,z)≤b_A(t) của 3.1.2. Phí mạng bằng đồng khác phải kiểm riêng. Không dùng Ση_iP(x_i=1) làm khoản bảo chứng đủ tiền; nghĩa vụ có thể đồng thời lớn hơn kỳ vọng.

Nếu một khoản η không chi vì người nhận không làm đúng, tiền mở khóa không phải lợi nhuận mới. Trong sổ ngân sách giảm E; trong utility không phát sinh T_out tương ứng. Chi phí cơ hội khi tiền đã bị khóa vẫn có thể phát sinh.

## 6. Ba chế độ tạo chênh lệch payoff khác nhau

| Chế độ | Lợi ích lệch của người nhận khi chọn 1 thay 0 | Lượt cần kiểm ở A |
|---|---|---|
| E, trả theo hành động có bảo chứng lý tưởng | λ_iη_i−d_i | Chọn h trước khi người nhận phản ứng, sau khi đã lọc ngân sách |
| P, còn quyền bội ước | λ_iπ_iη_i−d_i, với π suy từ lượt trả tiền | Quyết định trả hay không tại mọi lịch sử sau phiếu |
| U, tiền trả trước không ràng buộc | −d_i nếu tiền đã nhận giống nhau ở cả hai hành động | Chọn trả trước khi biết hành động, không thu hồi theo choice |

Với P, nếu trả tiền không đổi kết quả đã có, không có chế tài, giá trị uy tín/tương lai hoặc lợi ích trả tiền khác, và η_i>0, trả làm A mất λ_Aη_i. Không trả là tối ưu nghiêm ngặt. Đây là kết quả của mô hình không cam kết, không phải nhận xét về đạo đức người thật.

Nếu có chế tài bội ước hoặc lợi ích giữ uy tín, điều kiện trả phải so phần giá trị tránh mất với tiền trả. Không tự đưa chế tài vào D chỉ để làm lời hứa đáng tin. Với U, nếu nhận tiền làm thay đổi sở thích vì nghĩa vụ có đi có lại hoặc rủi ro bị trả đũa, d_i thay đổi; không áp kết luận tiền tự triệt tiêu cho mô hình có những thành phần mới đó.

## 7. Sổ hạch toán

η chỉ nằm trong T_out/T_in; f_coord, phí xác minh, gas và cơ hội vốn chỉ nằm trong C; tổn thất độc lập có căn cứ nằm D; lợi ích chính sách/tài sản ở v. Công khai đề nghị có thể thay phản ứng của người ngoài và vì vậy V, nhưng không tự tạo một khoản “lợi ích công khai” không được định nghĩa.

Không cộng utility của các bên thành phúc lợi khi χ_i khác nhau. Bằng nhau về tiền chuyển giao không làm utility hai bên đối xứng.
