# 3.2.2. Điều kiện kinh tế của các kịch bản được phép xét

Ngày: 18/11/2026. Kế thừa mô hình 3.1.1 và 3.1.2; không định giá một đường tấn công chưa khả thi, không tìm mức vay/VP tối ưu hoặc tính chi phí lật proposal lịch sử.

## 1. Điều kiện kỹ thuật đứng trước tính số

Hiện chưa có đường flash-loan governance attack được xác minh khả thi. Vì vậy không có kết quả chi phí, lợi nhuận, xác suất thành công hay mức vay thực nghiệm được tính ở đây.

Tách ba loại:

| Loại | Cách xử lý kinh tế |
|---|---|
| a_FL,VP chỉ dùng số dư vay tạm, dữ liệu scoring chốt không đổi | Loại khỏi hành động có thể tạo VP mới theo kết luận mức 2; không giải chi phí “tấn công thành công tối ưu” |
| Một đường để lại quyền/dữ liệu scoring khác nhưng chưa xác minh | Giữ F=chưa xác minh; các biểu thức dưới là giao diện giả định có điều kiện, không phải kết quả khả thi |
| Khoản vay giữ tài sản qua snapshot | Có thể đặc tả nguồn vốn/quyền/chi phí riêng khi có bằng chứng; gọi đúng là vay kéo dài, không gọi flash loan thuần túy |

Một giao dịch vay có thể hợp lệ về tài chính nhưng không tạo VP. Ngược lại, có thể giữ được tài sản hợp lệ tại snapshot nhưng không đủ nguồn hoàn trả, hoặc chi phí khiến ΔU không đạt. Không gộp ba câu hỏi thành một cờ “có thể vay”.

## 2. Tài sản vay, thanh khoản và hoàn trả

Với kịch bản giả định được khai báo, đặt Q_c≥0 là số đơn vị tài sản c vay; Λ_c(τ)≥0 là lượng thanh khoản có thể tiếp cận thực sự ở thời điểm τ; Φ_c(Q_c,τ)≥0 là phí khoản vay theo hợp đồng. Chưa có giá trị hoặc hàm cụ thể được chọn.

Điều kiện cần:

$$
Q_c\le\Lambda_c(\tau),\qquad
A_c^{available}(\tau_{repay}^{-};a,z)\ge Q_c+\Phi_c(Q_c,\tau).
\tag{F1}
$$

Q, Λ, Φ và A_available cùng đơn vị token/tài sản c; không phải VP. A_available là lượng có thể dùng ngay trước khi thu nợ, không tính tài sản đang bị khóa hoặc khoản thu chưa đến. F1 cần thêm các điều kiện reserve, quyền gọi, chấp thuận và kiểm tra hợp đồng, không phải điều kiện đủ duy nhất.

Trong flash loan thuần túy, τ_repay vẫn nằm trong cùng giao dịch. Không dùng lợi ích B từ một quyết định DAO được thực thi sau đó làm nguồn tiền sẵn có tại τ_repay. Nếu chọn một nhánh mở nợ hoặc hoàn trả ở block sau, phải chuyển sang mô hình khoản vay kéo dài.

Đối với nhiều tài sản, kiểm từng c. Không cộng MANA và ETH như cùng đơn vị. Một pool ERC20 có tài sản nào phải được xác minh; không mặc định nó cho vay LAND, ESTATE, NAME hoặc wearables. Chưa có dữ liệu reserve/khả dụng vay lịch sử để gán Λ.

## 3. Quyền VP phải được ghi nhận tại snapshot

Với mỗi chuỗi c, giữ block b_{j,c}, tài sản A và quyền R của tác tử như 3.1.2. Phần tăng cần kiểm là:

$$
\Delta w_{ij}(a)=
\mathcal S_j\!\left(\Pi_j(\{S_c^a(b_{j,c})\}_c)\right)
-\mathcal S_j\!\left(\Pi_j(\{S_c^{a_0}(b_{j,c})\}_c)\right).
\tag{F2}
$$

Đơn vị kết quả là VP. S_j phải đúng strategy/version/params; Π phải gồm cả quyền và entity mà scoring dùng, không chỉ số dư token.

Nếu dữ liệu scoring không đổi, F2 bằng 0. Khi mục tiêu hành động là tạo VP bằng số dư tạm, việc tăng Q không làm điều kiện đó biến mất. Không đặt Δw=Q hoặc Δw=Q×một hệ số tiền chung.

Nếu một giao dịch thành công để lại tài sản thật, phải giải thích nguồn chi trả và quyền còn lại sau hoàn trả. Sở hữu tài sản lâu dài từ vốn tự có, giao dịch có lãi hoặc nguồn tài trợ khác không đồng nhất với việc giữ toàn gốc flash loan làm VP miễn phí. Chưa có đường giao dịch cụ thể được xác minh trong nghiên cứu này.

## 4. Ngân sách theo dòng tiền

Giữ nguyên lịch của 3.1.2:

$$
\ell_i(u;a,z)=b_i(t)+I_i(u;a,z)+L_i(u;a,z)
-O_i(u;a,z)-E_i(u;a,z).
\tag{F3}
$$

Các biến là tiền theo một đồng xác định. b là tiền tự có khả dụng, L là tiền vay đã giải ngân, O gồm tiền trả, E là khoản bị khóa, I là tiền vào không phải vay. Kiểm ℓ≥0 và mọi quyền/tài sản bảo đảm tại đúng thời điểm; nếu nhiều đồng thì kiểm riêng.

Vốn gốc Q làm phát sinh dòng giải ngân và hoàn trả, không trở thành lợi ích hoặc chi phí mất ròng hai lần. Phí và nguồn trả phí vẫn cần vốn thật. Không giả flash loan không yêu cầu tài sản bảo đảm đồng nghĩa người vay không cần bất kỳ tiền riêng, quyền hoặc giới hạn nào.

Trong khoản vay kéo dài, cần lịch trả gốc/lãi, hạn mức, bảo đảm, thu hồi nợ, nguy cơ thanh lý và giá trị tài sản cuối kỳ theo 3.1.2. Chưa có nguồn để định giá các trường này; không lấy sổ lệnh ngày 17/11/2026 làm chi phí huy động lịch sử.

## 5. Chi phí của kịch bản giả định

Chỉ khi hành động có quyền hợp lệ hoặc đã được nêu rõ là giả định kỹ thuật, có thể phân rã phần chi phí phát sinh thêm:

$$
C_i^{loan}(a,z)=
\lambda_i\left[
F^{premium,*}(a,z)+F^{network,*}(a,z)
+F^{coord,*}(a,z)+F^{funding,*}(a,z)
\right]+C_i^{opp}(a,z)+C_i^{other}(a,z).
\tag{F4}
$$

Các F* không âm, đã được quy đổi sang cùng đồng tiền và mốc đánh giá theo nguồn tỷ giá có căn cứ; λ_i là χ_i/đơn vị tiền. C_opp và C_other có đơn vị χ_i, chỉ chứa phần chưa nằm trong các F hoặc mô hình nguồn lực trước đó. F4 là một phần của C tổng, không được trừ thêm một lần ngoài C trong utility.

Phí premium theo hợp đồng thực có, phí mạng theo giao dịch và phí phối hợp/tài trợ phải tách. Không lấy một tỷ lệ Aave hiện tại cho mọi pool, asset hoặc thời kỳ. Chi phí cơ hội chỉ xét phần vốn tự có bị dùng và thời gian thật sự liên quan; không tính lãi nhiều ngày cho khoản thuần túy trong một giao dịch.

Nếu giao dịch nguyên tử revert, vốn vay và phần premium chuyển trong giao dịch đó bị hoàn tác theo nhánh giao thức đang xét. Gas đã dùng và chi phí ngoài giao dịch có thể vẫn phát sinh. Nếu giao dịch vay thành công nhưng mục tiêu biểu quyết thất bại, phí giao dịch và premium đã phát sinh vẫn phải ghi nhận. Không nhân mọi chi phí với xác suất proposal được thông qua.

Tài sản mua mới còn thu hồi phải theo P/R của 3.1.2: phần lỗ trong C, phần lãi tài sản trong v. Không ghi toàn bộ P như mất hẳn rồi trừ thêm cùng tài sản ở D. Chuyển giao cho người vote nếu có vẫn thuộc T, không phải một loại phí flash loan mới.

## 6. Khả năng đổi outcome và lợi ích tăng thêm

Một Δw dương nếu có vẫn chưa đủ để kết luận đổi outcome. Phải đưa quyền hợp lệ vào tổng choice theo đúng hành động, tránh cộng delegated VP hai lần, rồi áp Gov_j với K_j, threshold, tie và rule ứng viên của Baseline. Không mặc định Yes>No là đủ; chưa tính VP biên hay tối ưu lượng vay ở đây.

Giữ:

$$
\Delta\bar U_i(a;a_0)=
\bar U_i(a\mid I,m)-\bar U_i(a_0\mid I,m).
\tag{F5}
$$

U là kỳ vọng của v+T_in−T_out−C−D theo 3.1.1. Phần lợi ích từ thực thi cần xác suất có điều kiện riêng khi mục tiêu đòi thực thi. Không dùng tỷ lệ khớp Governance hoặc khả năng giao dịch vay hoàn tất làm xác suất tấn công thành công.

Quy tắc xem xét hành động vẫn cần F hợp lệ và ΔU>ε_i trong tập cân nhắc. F=chưa xác minh không được biến thành một xác suất thuận lợi. F=không hợp lệ cho việc tạo VP không được khắc phục bằng cách tăng lợi ích riêng B.

Nếu chỉ xét kịch bản thuần túy có dữ liệu scoring và mọi giá trị quản trị/tài sản khác không đổi so với a0, không có chuyển giao mới và phát sinh chi phí/tổn thất tăng không âm, thì ΔU≤0; nghiêm ngặt nếu có khoản tăng dương. Đây là kết luận có điều kiện. Không suy rằng mọi giao dịch flash loan hoặc arbitrage đều thua lỗ; lợi nhuận ngoài mục tiêu quản trị là một hiện tượng khác.

## 7. Cách đưa vào thiết kế ABM về sau

Hướng phù hợp hiện tại là **đối chứng lý thuyết kiểm quy tắc snapshot**, không phải kịch bản flash-loan attack đã xác minh:

* Dùng cùng dữ liệu chốt Π_j ở a và a0, chỉ thêm trạng thái vay tạm trong giao dịch. Kết quả cần thỏa phần VP mới bằng 0.
* Ghi rõ đây là kiểm bất biến của mô hình, không phải chạy giao dịch khai thác hoặc đo tỷ lệ thành công thực tế.
* Đường quyền bền vững chưa xác minh giữ ngoài tập hành động được xác nhận, với trạng thái thiếu.
* Nếu sau này có một kịch bản bỏ quy tắc snapshot, đó là cơ chế giả định mới, không phải Baseline Decentraland đã xác minh.

Không tạo tác tử vay hoặc tạo VP vô hạn. Mọi nguồn vay, quyền và tiền trả cần miền hữu hạn có căn cứ. Chưa lập trình hoặc thực hiện bất kỳ đối chứng nào trong nhiệm vụ này.
