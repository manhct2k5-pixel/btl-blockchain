# 3.1.2. Cấu trúc và hàm chi phí tấn công

Ngày: 18/11/2026. Kế thừa C≥0, T_in≥0, T_out≥0 và D≥0 của hàm lợi ích 3.1.1. Chỉ đặc tả kế toán kinh tế và đầu vào cần có; chưa tính chi phí USD, tìm chiến lược tối ưu hoặc giải cân bằng.

## 1. Phạm vi, đơn vị và chân trời

i, j, a, a0, t, z, I và m giữ nghĩa ở 3.1.1. H là chân trời đánh giá hành động và nghĩa vụ, chưa chọn số. Dòng tiền và tài sản cuối H phải được xử lý nhất quán ở a và a0.

Trong các công thức tiền dưới đây, chọn một đồng quy chiếu có đơn vị xác định; không dùng q làm ký hiệu đồng tiền để tránh nhầm với xác suất q_i của 3.1.1. Không gán đồng quy chiếu là USD khi tỷ giá và đơn vị thanh toán chưa được xác minh. Mỗi khoản phải quy đổi đúng thời điểm theo nguồn giá/tỷ giá có căn cứ. Khi chưa làm được, giữ vector theo đồng tiền, chưa tính tổng.

Quy ước cơ sở là cộng dòng tiền danh nghĩa trong cùng chân trời và ghi riêng chi phí sử dụng vốn. Đây là lựa chọn mô hình, không phải hệ số thực nghiệm. Không vừa chiết khấu theo cùng suất sinh lời vốn tự có vừa trừ lại toàn bộ chi phí cơ hội đó. Nếu chuyển sang định giá hiện tại, phải chiết khấu toàn bộ dòng vay/trả vốn/thu hồi và xây lại phần cơ hội tương ứng; không bỏ phần chênh thời gian của vốn gốc.

χ là đơn vị lợi ích của tác tử. Gọi λ_i>0 là số đơn vị χ trên một đơn vị tiền quy chiếu khi dùng phép quy đổi tuyến tính. λ_i chưa được quan sát hoặc gán số. Nếu χ chính là đồng quy chiếu, phép quy đổi là đồng nhất theo định nghĩa đơn vị. Không cộng chi phí bằng tiền vào utility theo điểm khi chưa định nghĩa phép quy đổi.

## 2. Từ tiền mua đến chi phí ròng

Xét tài sản l được mua mới do a. Gọi P_l(a)≥0 là tiền thực trả cho tài sản, R_l(a,z)≥0 là giá trị thu hồi có thể thực hiện ở H trong trạng thái z. Hai khoản cùng đơn vị tiền quy chiếu, chưa gồm các khoản phí được liệt kê riêng. R có thể là tiền bán hoặc giá trị thanh lý có căn cứ nếu còn giữ; giá niêm yết không tự là giá thu hồi. Nếu chưa xác minh khả năng bán, không tự dùng giá mua làm R.

Định nghĩa:

$$
c^{asset}_{l}(a,z)=[P_l(a)-R_l(a,z)]_+,\qquad
g^{asset}_{l}(a,z)=[R_l(a,z)-P_l(a)]_+.
\tag{C1}
$$

c_asset và g_asset không âm, đơn vị tiền. Lý do tách hai phần là giữ C≥0 như 3.1.1 mà vẫn không bỏ qua trường hợp tài sản tăng giá. Đẳng thức hạch toán:

$$
g^{asset}_{l}(a,z)-c^{asset}_{l}(a,z)=R_l(a,z)-P_l(a).
\tag{C2}
$$

Đây là đồng nhất thức kế toán, không phải một ước lượng. Toàn bộ P thuộc dòng tiền mua khi thanh toán trong mô hình ngân sách, nhưng chỉ phần mất ròng c_asset thuộc C. Phần lãi g_asset đi vào thành phần giá trị tài sản của v, không vào T_in và không làm C âm.

Theo quy ước chính, mọi giảm giá/thiếu thu hồi của chính tài sản này đã nằm trong R và c_asset. Không cộng thêm “rủi ro giảm giá” hoặc mất cùng tài sản vào D. C vẫn có thể phụ thuộc z và vì vậy chưa chắc chắn tại t. Tách C và D không có nghĩa C luôn xác định, còn mọi bất định đều thuộc D.

Tài sản đã sở hữu trước t không có tiền mua mới của a. Giá mua quá khứ không phải chi phí biên mới. Phải so cùng tài sản ở a và a0: nếu giá trị thu hồi giống nhau, phần đó triệt tiêu; nếu việc dùng tài sản làm mất khả năng bán/cho thuê hoặc làm thay đổi giá trị cuối kỳ, ghi chênh lệch đó một lần vào giá trị tài sản hoặc chi phí cơ hội theo quy ước đã chọn. Không mặc định VP tự có là nguồn lực không tốn chi phí kinh tế.

Tài sản vay hiện vật không thuộc tài sản mua mới được sở hữu tự do. Phải giữ riêng nghĩa vụ trả đúng token/NFT và mọi khoản mua lại, phí, mất mát có liên quan. Không đưa giá bán toàn bộ tài sản vay vào R như phần thu hồi của mình rồi bỏ nghĩa vụ hoàn trả. Công thức P/R áp trực tiếp cho danh mục mua mới; các quyền vay/thuê cần sổ quyền và nợ tương ứng trước khi quy về chi phí ròng.

Đối với nhiều proposal đồng thời, một tài sản chỉ có một sổ tồn kho, một tiền mua và một giá trị cuối kỳ. Nếu cần phân bổ chi phí cho từng proposal, tỷ lệ phân bổ phải công bố và tổng bằng một; không nhân nguyên chi phí tài sản cho từng j.

## 3. Các nhóm chi phí nguồn lực

Đặt F_trade là phí thị trường mua/bán; F_net là phí mạng/giao dịch phải chịu; F_loan là lãi và phí tài trợ, không gồm vốn gốc hoàn trả; F_hire là phí thuê/quyền sử dụng hợp lệ; F_coord là khoản thuê dịch vụ phối hợp bên ngoài; O_own là chi phí cơ hội của vốn tự có; C_effort là giá trị công sức không trùng với dịch vụ đã trả. Các F và O có đơn vị tiền quy chiếu, không âm. C_effort có đơn vị χ.

$$
C_{ij}(a,z)=\lambda_i\left[
\sum_l c^{asset}_l(a,z)
+F^{trade}_{ij}(a,z)+F^{net}_{ij}(a,z)
+F^{loan}_{ij}(a,z)+F^{hire}_{ij}(a,z)
+F^{coord}_{ij}(a,z)+O^{own}_{ij}(a,z)
\right]+C^{effort}_{ij}(a,z).
\tag{C3}
$$

Phép cộng chỉ hợp lệ khi các nhóm không trùng nhau và cùng quy ước đơn vị, thời gian. Tổng có đơn vị χ và không âm. Nếu không có một loại hoạt động trong hành động đã đặc tả thì khoản tương ứng có thể bằng 0 do cấu trúc hành động; thiếu dữ liệu về khoản có thể phát sinh không được điền 0.

Phần giá trị tài sản tăng thêm được ghi:

$$
v_{ij}(z)=v^{gov}_{ij}(z)+G^{asset}_{ij}(a,z),
\qquad
G^{asset}_{ij}(a,z)=\lambda_i\sum_l g^{asset}_l(a,z).
\tag{C4}
$$

v_gov là giá trị trạng thái quản trị, G_asset là phần lãi tài sản, cùng đơn vị χ. Trong ký hiệu 3.1.1, z được hiểu bao gồm trạng thái danh mục và lịch hành động đã thực hiện, nên giá trị tài sản có thể phụ thuộc a thông qua trạng thái đó. Đây là làm rõ nội dung v, không tạo một khoản thưởng tùy ý. Nếu viết z chỉ gồm outcome quản trị, cần mở rộng z bằng danh mục trước khi dùng (C4).

R trong (C1) chưa trừ phí bán riêng F_trade. Nếu nguồn chỉ có tiền thu ròng sau phí, dùng đúng số thu ròng và loại phí bán đó khỏi F_trade. Tiền đặt cọc còn thu hồi là khoản khóa trong ngân sách; chỉ phần bị mất mới vào c_asset hoặc D theo sổ sự kiện duy nhất, không vào cả hai.

### Chi phí vốn và cơ hội

Nếu hợp đồng cho phép mô tả theo lãi suất tức thời và vốn gốc dư nợ, một thành phần lãi có dạng:

$$
F^{interest}(a,z)=\int_t^H r^{debt}(u,z)\,d^{outstanding}(u,z)\,du.
\tag{C5}
$$

r_debt có đơn vị năm⁻¹, d_outstanding có đơn vị tiền, u tính theo năm; tích phân có đơn vị tiền. d_outstanding là dư nợ, không phải D tổn thất. (C5) chỉ dùng nếu khớp cách tính lãi của hợp đồng; phí cố định và cơ chế vốn hóa phải lấy đúng lịch thực tế. Chưa có r hoặc dữ liệu vay để tính.

Đối với vốn tự có, một cách mô tả phần cơ hội là:

$$
O^{own}(a,z)=\int_t^H r^{alt}(u,z)\,k^{own}_{used}(u,z)\,du.
\tag{C6}
$$

r_alt≥0 là suất sinh lời ròng của phương án thay thế khả thi được dùng làm chuẩn, đơn vị năm⁻¹; k_own_used≥0 là vốn tự có bị sử dụng/khóa và không còn tiếp cận phương án đó, đơn vị tiền; u tính theo năm. O có đơn vị tiền. Nếu phương án thay thế không có lợi suất không âm được chứng minh, không tự điền một mức dương; có thể cần mô hình giá trị so với a0 tổng quát hơn.

(C6) không áp lại lên vốn đã được tính toàn bộ lãi vay trong F_loan. Vốn tự có và vốn vay phải tách theo nguồn. Khi lợi ích cho thuê hoặc thu nhập thay thế đã nằm trong v(a0), không trừ lại cùng lợi ích đó trong O. Không cộng thêm công sức đã được tính vào phí phối hợp trả cho cùng dịch vụ.

## 4. Chuyển giao và tổn thất

Một khoản hối lộ hoặc khoản khuyến khích chiến lược trả cho bên tham gia mô hình được ghi T_out của bên trả và T_in của bên nhận theo cùng điều kiện, đơn vị và thời điểm. Trong ngân sách, nó xuất hiện khi khóa hoặc chi tiền; trong utility, nó chỉ là một khoản chuyển giao. Không gọi T_out thêm lần nữa là C_bribe trong (C3).

Cơ chế thanh toán trả trước, chỉ trả khi điều kiện đạt, hoàn lại hay giữ trong bảo chứng làm lịch dòng tiền khác nhau. Mục này yêu cầu lịch đó như đầu vào, chưa chọn hợp đồng hoặc giả định ai chấp nhận. Phí thiết lập/giao dịch bảo chứng nếu có nằm trong C, khác tiền chuyển giao.

Phí thị trường hoặc phí dịch vụ trả cho bên ngoài ranh giới tác tử được xem là chi phí dịch vụ trong C. Nếu sau này bên cung cấp đó trở thành tác tử chiến lược được mô hình hóa bằng chuyển giao nội bộ, phải chuyển khoản thanh toán tương ứng sang T_out/T_in và bỏ bản ghi trùng trong C. Giá mua tài sản gắn với nhận một tài sản đối ứng vẫn phải xử lý bằng sổ danh mục và giá trị thu hồi.

Đặt:

$$
D_{ij}(a,z)=D^{sanction}_{ij}(a,z)
+D^{reputation}_{ij}(a,z)+D^{other}_{ij}(a,z).
\tag{C7}
$$

Mỗi thành phần không âm, đơn vị χ, chỉ bao gồm tổn thất chưa ghi ở C, T hoặc v. Chế tài cần có thẩm quyền và sự kiện phát sinh; danh tiếng cần quy tắc định giá; D_other không phải ô tự do để cộng thêm rủi ro đã tính. Không tự gán có phạt tại Decentraland.

| Tình trạng khoản | Ghi tại thời điểm t | Khi z được biết |
|---|---|---|
| Phí đã trả hoặc chi phí chìm | Giá trị đã phát sinh có nguồn; không trừ lại mỗi vòng | Triệt tiêu trong ΔU nếu giống nhau ở a và a0 |
| Phí cố định cam kết phải trả nếu mở a | Lịch nghĩa vụ, chỉ chắc có khi điều kiện kích hoạt a thực hiện | Ghi một lần theo hợp đồng |
| Tiền chuyển giao phụ thuộc outcome | Nghĩa vụ có điều kiện và mức khóa nếu có | T_out/T_in theo sự kiện thật |
| Giá thu hồi tài sản | Biến trạng thái hoặc phân phối/ khoảng có nguồn, chưa biết | R thực nhận/giá thanh lý và c_asset, g_asset |
| Chế tài hoặc thiệt hại danh tiếng | Chỉ có nếu quyền/sự kiện và phương pháp định giá được đặc tả | D theo sự kiện, không nhân xác suất lần nữa ở cấp trạng thái |

## 5. Dữ liệu thị trường và biểu thức từng kênh

### MANA và độ sâu thị trường

Nếu có sổ lệnh ask tại đúng thời điểm u, với giá p_l theo tiền/MANA và khối lượng Q_l theo MANA, mô tả một lần khớp mua x MANA theo các mức đang hiển thị:

$$
A^{book}(x,u)=\sum_l p_l(u)y_l,\qquad
y_l=\min\!\left(Q_l(u),\left[x-\sum_{h<l}Q_h(u)\right]_+\right).
\tag{C8}
$$

Giá sắp tăng dần; x và y là MANA, A_book là tiền thanh toán. Chỉ có giá cho toàn x khi tổng Q_l≥x. Ngoài phạm vi độ sâu lưu, kết quả chưa xác định, không ngoại suy tuyến tính. Chưa gồm phí, trễ, lệnh ẩn và việc sổ thay đổi, nên không phải chi phí thực thi bảo đảm.

Sổ hiện có chỉ ngày 17/11/2026, đơn vị USDT/MANA. Không dùng (C8) với ảnh đó để định giá cuộc bỏ phiếu năm 2021–2023. Nếu P đã là tiền mua theo giá thực thi, chênh lệch giá mua so với một giá tham chiếu đã nằm trong P; không cộng lại cùng khoản trượt giá vào C.

### NFT, thuê và ủy quyền

LAND/NAME là tài sản rời rạc; ESTATE có quy mô và đặc điểm riêng. P là tổng giá mua đúng tập tài sản có thể tiếp cận, không phải một giá bình quân nhân VP. Giao dịch đã xảy ra không phải chào bán sẵn cho tác tử. Cần liên kết token ID, loại tài sản, quyền tại snapshot, đồng trả, decimals, phí và giá thu hồi.

Tiền thuê chỉ có thể mô tả từ đơn giá mỗi ngày nhân thời hạn theo đúng hợp đồng khi token và đơn vị đã xác minh. Các kỳ hạn, gia hạn, đặt cọc và phí khác phải kiểm riêng. Bảng hiện chưa đủ căn cứ quy đổi số nguyên pricePerDay hoặc xác nhận tenant có VP.

Ủy quyền không có bảng giá thị trường lịch sử đã xác minh. Chi phí thuyết phục/phối hợp hoặc chuyển giao nếu được đưa vào phải có nguồn hoặc giả định rõ; delegated VP không phải lượng tài sản đã mua. Không gán chi phí bằng 0 chỉ vì không thấy chuyển tiền.

### Phí mạng

Với receipt Ethereum có đầy đủ thông tin, phí thực thi có thể xác định:

$$
F^{gas,ETH}=\frac{gasUsed\times effectiveGasPrice_{wei}}{10^{18}}.
\tag{C9}
$$

gasUsed là số đơn vị gas, effectiveGasPrice có đơn vị wei/gas; kết quả là ETH. Đây là công thức đơn vị từ trường receipt, chưa phải USD. Phải xác định tác tử nào trả và giao dịch nào thuộc a. 22 txHash trong 32 liên kết thực thi đang có không mặc nhiên là giao dịch tấn công hoặc phí bỏ phiếu. Không gán gas on-chain cho mọi phiếu ký off-chain. Phí của giao dịch thất bại cũng cần receipt/lịch mô hình riêng.

## 6. Liên kết với utility và phương án không tấn công

Giữ nguyên:

$$
\bar U_{ij}(a\mid I,m)=
\sum_z\mu_{ij}(z\mid a,I,m)
\left[v_{ij}(z)+T^{in}_{ij}(a,z)-T^{out}_{ij}(a,z)
-C_{ij}(a,z)-D_{ij}(a,z)\right].
\tag{C10}
$$

μ là niềm tin không âm, tổng bằng 1; các hạng trong ngoặc cùng đơn vị χ, U có đơn vị χ. (C10) cần để lấy kỳ vọng các chi phí có điều kiện trạng thái, không nhân xác suất thất bại vào mọi chi phí cố định hoặc nhân xác suất vào D lần hai.

Có thể gọi tổng gánh nặng của bên trả là A_burden(a,z)=C(a,z)+T_out(a,z)+D(a,z), đơn vị χ. Đây chỉ là một số tổng hợp báo cáo, không phải biến thay thế được trừ thêm trong (C10), và chưa trừ T_in hoặc lãi tài sản trong v.

$$
\Delta\bar U_{ij}(a;a_0)=\bar U_{ij}(a\mid I,m)-\bar U_{ij}(a_0\mid I,m).
\tag{C11}
$$

Hai kỳ vọng được tính với đúng phân phối có điều kiện của từng hành động; không tự ép phản ứng đối thủ giống hệt nếu tín hiệu thay đổi. a0 vẫn cho phép vote cơ sở. Chi phí biên không nhất thiết bằng tổng chi phí của a.

Điều kiện xem xét chọn a vẫn là F hợp lệ và ΔU>ε_i trong tập cân nhắc của 3.1.1. Không biết chi phí, ngân sách hay niềm tin thì chưa xác định được lựa chọn. Tăng ngân sách chỉ ảnh hưởng tập khả thi khi các yếu tố khác cố định; tăng một khoản chi phí riêng có thể loại động cơ dù vốn đủ. Chưa suy chiến lược tối ưu hoặc cân bằng Nash.

## 7. Quy tắc chống tính trùng

| Khoản | Ngân sách | Utility |
|---|---|---|
| Mua tài sản mới | O tại lúc mua | c_asset trong C, g_asset trong v; không trừ P toàn phần nữa |
| Bán tài sản | I khi tiền sẵn có | R đã nằm trong c_asset/g_asset; không cộng thêm vào T_in |
| Vay và trả vốn | L khi giải ngân, O khi trả | Không coi vốn vay là lợi ích hoặc vốn trả là chi phí mất ròng; lãi/phí riêng |
| Tiền ký quỹ có thể thu hồi | E khi khóa, giảm E khi mở | Không phải C mất hẳn; phần mất phải gắn một sự kiện duy nhất |
| Hối lộ/chuyển giao | E hoặc O theo lịch | T_out/T_in, không thêm C_bribe |
| Mất giá tài sản đã nằm trong R | Có thể gây thiếu tiền thanh lý | C_asset, không thêm cùng mất giá vào D |
| Tịch thu tài sản mua mới đã giảm R | Giảm tiền có thể thu | Đã trong C_asset, không trừ thêm tài sản đó ở D |
| Phạt độc lập chưa nằm trong khoản khác | O nếu phải trả | D có nguồn; không cộng lại trong C |
| Cơ hội của vốn tự có | Không là tiền ra nếu chưa trả | O_own hoặc chênh giá trị a0, chỉ một cách |

Khi tài sản hoặc nợ còn mở ở H, phải ghi giá trị thanh lý và dư nợ hoặc kéo dài H. Không giữ lợi ích và bỏ nghĩa vụ ở ngoài cửa sổ. Các công thức ở đây đủ xác định dữ liệu cần nhập, chưa đủ để có kết quả tiền tệ thực nghiệm.
