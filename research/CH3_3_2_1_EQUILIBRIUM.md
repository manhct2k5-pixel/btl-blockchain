# 3.2.1. Điều kiện cân bằng và chứng minh

Mọi kết quả là của trò chơi được định nghĩa trong GAME_MODEL, với payoff ở PAYOFF_MODEL. Chưa có kiểm định hành vi thực nghiệm. Ký hiệu η là tiền, λ_k là χ_k/tiền; các d, payoff và lợi ích g có đơn vị utility của đúng người chơi, không phải VP.

## 1. Tiêu chuẩn nghiệm

Với một h đã công bố, cấu hình x* là cân bằng Nash thuần của trò chơi tiếp diễn Γ_h nếu:

$$
U_i(h,x_i^*,x_{-i}^*)\ge U_i(h,x_i,x_{-i}^*),
\quad \forall i,\ \forall x_i\text{ hợp lệ}.
\tag{E1}
$$

Đây là điều kiện không ai được lợi khi đơn phương thay đổi hành động, giữ hành động người khác cố định. Nó không chứng minh chống lệch tập thể hoặc ngăn phối hợp giữa các người chơi.

SPNE của toàn trò chơi gồm một lựa chọn h* của A và chiến lược tiếp diễn σ(h) cho **mọi h**, sao cho:

1. σ(h) là Nash của Γ_h, kể cả h không xảy ra ở đường cân bằng và ∅.
2. A không cải thiện payoff bằng cách chuyển sang h khác khi các chiến lược tiếp diễn đó được giữ.

Định nghĩa và phương pháp giải các trò chơi con tham khảo [MIT, Chapter 11](https://ocw.mit.edu/courses/14-12-economic-applications-of-game-theory-fall-2025/mit14_12f12_chapter11_f12.pdf). Không chỉ kiểm riêng việc người nhận đồng ý rồi gọi toàn bộ cấu hình là SPNE.

## 2. Mệnh đề 1: phản ứng người nhận trong E

Với h và x_-i cho trước, hành động hợp lệ, hợp đồng trả η_i khi x_i=1 và không trả khi x_i=0, người nhận có:

$$
U_i(h,1,x_{-i})-U_i(h,0,x_{-i})
=\lambda_i\eta_i-d_i(h,x_{-i}).
\tag{E2}
$$

Do đó 1 tối ưu khi λ_iη_i≥d_i; 0 tối ưu khi λ_iη_i≤d_i. Tại bằng nhau có nhiều phản ứng tối ưu.

**Chứng minh.** Thay hai hành động vào P2. Các chuyển giao nền đã ở V; phần chuyển giao mới chỉ xuất hiện ở hành động 1. Lấy hiệu cho (E2). Trong tập hai hành động, dấu của hiệu xác định toàn bộ quan hệ phản ứng tối ưu. Với hỗn hợp của người khác, lấy kỳ vọng hiệu này. □

Lập luận không giả định một xác suất chấp nhận ngoại sinh. Một điều kiện chấp nhận cá nhân chưa nói cấu hình của tất cả người nhận là Nash, chưa nói outcome đạt mục tiêu và chưa nói A có lợi.

## 3. Định lý 2: một người nhận, menu hữu hạn

### Giả định đủ cho trường hợp giải được tường minh

1. Một người nhận R, hai hành động hợp lệ 0 và 1; người ngoài giữ cố định. Không có lợi ích công khai hoặc phản ứng ẩn chưa tính.
2. E thực thi chắc theo định nghĩa mô hình; trả theo hành động cá nhân, không theo outcome.
3. Người nhận mất d>0 đơn vị χ_R khi chọn 1 thay 0 trước chuyển giao. d không phụ thuộc η. Vì d>0, nhánh không đề nghị có hành vi 0 là tối ưu.
4. M_A là menu hữu hạn các khoản η≥0 đã qua đầy đủ F và lịch ngân sách. ∅ luôn khả thi.
5. So với a0, A có phần tăng giá trị phi chuyển giao g khi R chọn 1; công khai h tốn f(η)≥0, đơn vị χ_A. Nếu R giữ 0, không có lợi ích mới ngoài phí đã mất. g không phụ thuộc η trong trường hợp này.

Theo đó, payoff tăng thêm của A khi đưa η là g−f(η)−λ_Aη nếu R chọn 1, hoặc −f(η) nếu R chọn 0. Đây là chuẩn hóa hiệu so với a0, không đặt utility tuyệt đối của a0 bằng 0.

Chọn cách xử lý hòa phù hợp quy tắc giữ cơ sở ở 3.1.1:

$$
\rho_R(\eta)=
\begin{cases}
1,&\lambda_R\eta>d,\\
0,&\lambda_R\eta\le d.
\end{cases}
\tag{E3}
$$

Đây là một lựa chọn trong tập phản ứng tối ưu ở mốc ε=0. Đặt:

$$
\Gamma_A(\eta)=
\begin{cases}
g-f(\eta)-\lambda_A\eta,&\rho_R(\eta)=1,\\
-f(\eta),&\rho_R(\eta)=0,
\end{cases}
\qquad \Gamma_A(\varnothing)=0.
\tag{E4}
$$

### Kết luận

Mọi η* hoặc ∅ đạt giá trị lớn nhất của Γ_A trên M_A∪{∅}, cùng chiến lược phản ứng (E3) sau mọi đề nghị, tạo một SPNE thuần. Tập hữu hạn không rỗng bảo đảm có ít nhất một phần tử đạt lớn nhất.

**Chứng minh.** Giải ngược. Sau bất kỳ η, (E3) là phản ứng tối ưu của R theo E2, kể cả lúc hòa. Sau ∅, hành động 0 tối ưu vì d>0. Ở bước đầu, A so toàn bộ payoff tiếp diễn và chọn phần tử đạt cực đại, nên không có lệch đơn phương sinh lợi. Cam kết E không có lượt lựa chọn trả/không trả tiếp theo. Mọi trò chơi con đều thỏa tối ưu cần thiết; do đó cấu hình là SPNE. □

### Khi nào có thỏa thuận?

Nếu có đề nghị được chấp nhận với g−f(η)−λ_Aη>0, giá trị tốt nhất dương và mọi lựa chọn tối ưu của A theo (E3) phải là một đề nghị được chấp nhận. Nếu mọi đề nghị được chấp nhận đều có payoff âm, ∅ là một lựa chọn cân bằng, có thể cùng các đề nghị bị từ chối không tốn phí.

Nếu giá trị cao nhất của các đề nghị được chấp nhận bằng 0, có thể có cả thỏa thuận và không thỏa thuận do A hòa. Nếu áp thêm quy tắc giữ a0 khi hòa, A chọn ∅; đó là cách chọn cân bằng, không phải chứng minh nghiệm Nash duy nhất.

Nếu f(η) không giảm theo η, thì g−f(η)−λ_Aη giảm nghiêm ngặt trên các mức được chấp nhận. Khi tập đó không rỗng, mức nhỏ nhất **trong menu hữu hạn** vượt d/λ_R là đề nghị được chấp nhận tốt nhất cho A. A vẫn có thể chọn ∅ nếu mức đó không tạo lợi ích tăng thêm dương.

Không suy một mức tiền số từ kết luận này. Chưa có d, g, f, ngân sách hoặc bước menu được ước lượng từ Decentraland.

### Tồn tại và duy nhất là hai vấn đề khác nhau

Tại λ_Rη=d, R có thể chọn cả 0 hoặc 1 trong Nash thông thường. Những cách phản ứng khác nhau ở đề nghị ngoài đường cân bằng có thể tạo SPNE khác nhau. A cũng có thể hòa giữa ∅ và một đề nghị hoặc giữa nhiều hợp đồng.

Điều kiện đủ cho SPNE thuần duy nhất trong trường hợp song phương hữu hạn là: phản ứng R duy nhất tại mọi η của menu và ∅, cùng một lựa chọn đầu của A tối ưu nghiêm ngặt duy nhất. Chỉ duy nhất outcome trên đường đi không đủ để duy nhất toàn bộ chiến lược.

## 4. Vì sao không tự mở rộng sang mức tiền liên tục?

Giữ trường hợp song phương d>0, cho η chạy liên tục đến giới hạn ngân sách, giả định minh họa f=0 và g>λ_A d/λ_R, với trần tiền lớn hơn d/λ_R. Đây là trường hợp toán học có điều kiện, không phải số liệu thực.

Nếu bắt buộc R từ chối tại hòa, các mức được chấp nhận là η>d/λ_R. Mỗi mức như vậy đều có một mức nhỏ hơn nhưng vẫn được chấp nhận, làm A tốt hơn; còn mọi mức bị từ chối hoặc ∅ bị một mức được chấp nhận có lợi nhuận dương lấn át. Vì thế **không có SPNE tuân quy tắc hòa-từ chối đó** trong trường hợp này.

Không kết luận toàn trò chơi liên tục không có SPNE: nếu R chọn chấp nhận tại hòa, η=d/λ_R có thể hỗ trợ SPNE. Vấn đề là quy tắc chọn lúc hòa và không đạt cận dưới, không phải bằng chứng trò chơi hữu hạn thiếu cân bằng. Menu hữu hạn trong mô hình chính tránh việc tùy tiện giả một “mức nhỏ hơn vô cùng” như giá thực tế.

## 5. Định lý 3: nhiều người nhận, hữu hạn

Giả sử H_F hữu hạn, số người nhận và tập hành động tại mỗi h hữu hạn không rỗng, các payoff hữu hạn, được biết theo giả định mô hình. Sau mỗi h, Γ_h có ít nhất một Nash hỗn hợp theo định lý trò chơi hữu hạn của [Nash, 1950](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129/).

Chọn một σ(h)∈NE(Γ_h) cho từng h, bao gồm một σ0 ở ∅ để định nghĩa a0. Khi đã cố định toàn bộ bản đồ tiếp diễn đó, A có một h* tối ưu vì H_F hữu hạn. Cấu hình h*,σ tạo SPNE, có thể cần chiến lược hỗn hợp ở người nhận.

**Chứng minh.** Nash bảo đảm tập tiếp diễn không rỗng ở mỗi nhánh hữu hạn. Chọn một phần tử tại mỗi nhánh. A chọn giá trị tiếp diễn cao nhất; không ai được lợi khi lệch đơn phương trong trò chơi con hoặc ở gốc. Không áp giải ngược từng cá nhân trong bước đồng thời. □

Nếu mỗi Γ_h có ít nhất một cân bằng thuần, có thể chọn thuần ở mọi nhánh và thu được SPNE thuần. Nếu một nhánh khả thi không có Nash thuần, toàn trò chơi không có SPNE hoàn toàn thuần, dù nhánh đó không xảy ra ở đường đi. Có thể vẫn có Nash thuần không hoàn hảo theo trò chơi con; mệnh đề này chỉ loại SPNE thuần.

Nash hỗn hợp mô tả xác suất chiến lược trong trò chơi đã đặc tả, không phải xác suất hối lộ hoặc lựa chọn được ước lượng từ blockchain.

## 6. Minh họa ký hiệu: nhiều cân bằng do phối hợp

Đây là trò chơi giả định trên giấy, không phải proposal hoặc ví thật. Hai người được **giả định** có quyền w>0 ở snapshot; họ chưa vote ở hành vi cơ sở, hành động 1 là vote Yes. Đề nghị h được giả định đã đủ tài trợ và qua F. Rule nhận diện Yes/No với điều kiện Yes>No và VP của Yes đạt ngưỡng 2w; người ngoài không góp phiếu. Do vậy proposal chỉ được chấp nhận khi cả hai chọn 1. Chưa tính VP lật kết quả lịch sử.

Đặt Y=x_1x_2. Sau chuyển giao và chi phí riêng, payoff tăng thêm của mỗi người là:

$$
u_i(x)=v_iY-k_i x_i,\qquad 0<k_i<v_i.
\tag{E5}
$$

v_i và k_i có đơn vị χ_i; k_i là chi phí thực hiện trừ giá trị tiền nhận, dương theo điều kiện minh họa. Khi người kia không tham gia, tham gia mất k_i mà chưa đổi outcome; khi người kia tham gia, tham gia đem v_i−k_i>0.

Vì vậy (0,0) và (1,1) đều là cân bằng Nash thuần của Γ_h: tại (0,0) đơn phương tham gia lỗ; tại (1,1) đơn phương rút làm mất lợi ích ròng. Cùng đề nghị có thể dẫn đến không thỏa thuận hoặc cùng thực hiện. Không cho phép A mặc định chọn được cân bằng có lợi nhất mà không đặc tả quy tắc lựa chọn tiếp diễn.

## 7. Minh họa ký hiệu: trò chơi con không có Nash thuần

Giữ cùng cấu trúc phiếu giả định Y=x_1x_2. Người 1 ưa outcome được chấp nhận nhưng chi phí hành động sau chuyển giao còn k_1>0; người 2 không ưa outcome đó nhưng khoản chuyển giao sau chi phí đem k_2>0 khi họ vote.

$$
u_1(x)=v_1x_1x_2-k_1x_1,\qquad
u_2(x)=-L_2x_1x_2+k_2x_2,
\quad 0<k_1<v_1,\quad 0<k_2<L_2.
\tag{E6}
$$

v_1,k_1 có đơn vị χ_1; L_2,k_2 có đơn vị χ_2. Có thể có cấu trúc này từ c_1−λ_1η_1=k_1 và λ_2η_2−c_2=k_2, với c_i là chi phí thực hiện có điều kiện, chưa gán số. Mọi khoản vẫn được ghi riêng C và T trong payoff gốc; đây chỉ là viết gọn.

| x_1, x_2 | 0 | 1 |
|---|---|---|
| 0 | (0,0) | (0,k_2) |
| 1 | (−k_1,0) | (v_1−k_1,k_2−L_2) |

**Không có cân bằng thuần.** Ở (0,0), người 2 muốn chọn 1; ở (0,1), người 1 muốn chọn 1; ở (1,1), người 2 muốn chọn 0; ở (1,0), người 1 muốn chọn 0. Bốn profile đều có lệch sinh lợi.

Đặt α_i là xác suất chiến lược i chọn 1. Điều kiện thờ ơ là α_2v_1−k_1=0 và k_2−α_1L_2=0. Do đó:

$$
\alpha_1^*=\frac{k_2}{L_2},\qquad
\alpha_2^*=\frac{k_1}{v_1}.
\tag{E7}
$$

Cả hai nằm nghiêm ngặt trong (0,1); mỗi người thờ ơ giữa hai hành động khi người kia dùng xác suất này. Đây là Nash hỗn hợp của trò chơi con. Vì phản ứng tại các góc là nghiêm ngặt, không có cân bằng biên khác trong ví dụ hai hành động này.

Kết quả (E7) là hàm của tham số giả định, không phải gán một xác suất nhận hối lộ cho ví thật. Một SPNE của toàn trò chơi còn phải kiểm lựa chọn A trước đó; không gọi riêng (E7) là toàn bộ cân bằng của bên đưa tiền.

## 8. Lựa chọn cân bằng tiếp diễn và độ tin cậy cam kết

Với nhiều NE tại h, có thể báo khoảng payoff của A:

$$
\underline W_A(h)=\min_{\sigma\in NE(\Gamma_h)}U_A(h,\sigma),
\qquad
\overline W_A(h)=\max_{\sigma\in NE(\Gamma_h)}U_A(h,\sigma).
\tag{E8}
$$

U_A là kỳ vọng theo hỗn hợp, đơn vị χ_A. Trong trò chơi hữu hạn, tập NE hỗn hợp không rỗng, đóng trong miền chiến lược compact, nên hai biên tồn tại. Khoảng này mô tả phụ thuộc lựa chọn cân bằng, không nói A điều khiển lựa chọn của người nhận. Để chỉ ra một SPNE phải cố định σ ở mọi h rồi kiểm tối ưu A.

### P: không cam kết và lượt trả tiền

Giả sử sau khi phiếu đã chốt, A không còn thay được outcome; trả η>0 không tạo lợi ích khác, không có chế tài bội ước hoặc giá trị danh tiếng/tương lai. Payoff trả trừ không trả bằng −λ_Aη<0. Không trả là tối ưu ở mọi lịch sử có khoản phải cân nhắc.

Giải ngược cho π=0; người nhận có d>0 không chuyển chỉ vì lời hứa đó. Nếu không có lợi ích công khai khác và có chi phí mở đề nghị không âm, a0 cùng hành vi cơ sở là một SPNE, có thể cùng những lời hứa vô hiệu không tốn phí. Không dùng kết quả này cho người vốn thích target hoặc cho mô hình có chế tài giữ lời.

Nếu có tổn thất bội ước độc lập, nghĩa vụ pháp lý hoặc lợi ích tương lai, phải so chênh giá trị đó với λ_Aη ngay ở lượt trả. Không dùng một lời hứa “sẽ trả” ngoài đường đi để hỗ trợ cân bằng khi A thực ra muốn bội ước.

### U: trả trước nhưng không ràng buộc hành vi

Sau khi tiền đã được nhận và không thể thu hồi, nó như nhau ở cả x=0 và x=1. Lợi ích lệch của R chỉ còn −d. Với d>0, R giữ cơ sở; nếu việc trả trước không tạo tác động khác, A mất tiền mà không tăng outcome mong muốn, nên chọn a0. Các trường hợp d≤0, quan hệ có đi có lại hoặc nghĩa vụ mới cần phân tích riêng; không kết luận mọi khoản trả trước đều không có tác dụng trong mọi mô hình.

## 9. Độ nhạy lý thuyết

| Thay đổi | Suy ra được khi giữ điều kiện khác cố định | Không được suy rộng |
|---|---|---|
| g hoặc B_A tăng | Trong định lý 2, payoff đề nghị được chấp nhận tăng, có thể vượt a0 | Không xác định B_A từ grant hoặc tăng tiền hối lộ tất yếu |
| b_A tăng | H_F có thể mở rộng; giá trị tốt nhất của A không giảm nếu tập cũ còn nguyên | Không buộc phải có thỏa thuận, không chắc chọn cùng cân bằng khi mọi người phản ứng khác |
| d_i tăng | Với E và V độc lập η, khoản tiền cần bù tại x_-i đó tăng | Không có một ngưỡng cá nhân bất biến trong trò chơi nhiều người |
| π_i tăng | Với d_i>0 và các biến cố định, d_i/(λ_iπ_i) giảm | π là thuộc tính cam kết/niềm tin có cấu trúc, không tự chọn tùy ý |
| VP tập trung hơn | Có thể đổi tính quyết định, payoff và tập tiếp diễn | Không chứng minh chi phí thấp hơn hay luôn dễ thao túng |
| Phản ứng đối lập mạnh hơn | Có thể giảm lợi ích tác động của đề nghị trong V_A | Không suy kết quả từ việc bỏ qua người ngoài |
| Threshold tăng | Với rule nhị phân nhận diện chuẩn và profile cố định, điều kiện chấp nhận không dễ hơn | Không suy đơn điệu tổng payoff hoặc mọi rule lịch sử; người nhận có thể đổi động cơ |

Mục này chứng minh các quan hệ điều kiện và các dạng tồn tại/không duy nhất. Không đưa tham số ước lượng, chi phí lật outcome lịch sử hoặc kết quả mô phỏng.
