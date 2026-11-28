# 3.1.2. Ràng buộc ngân sách và điều kiện khả thi

Ngày đặc tả: 18/11/2026, Asia/Saigon. Kế thừa năm tài liệu 3.1.1, không sửa mô hình tác tử hoặc Baseline. Đây là đặc tả khoa học, chưa định giá một cuộc tấn công và chưa lập trình ABM.

## 1. Những đại lượng phải tách

Giữ i là đơn vị quyết định mô hình, j là đề xuất Snapshot, a là hành động, a0 là phương án không dùng hành vi thao túng đang xét, t là thời điểm đánh giá và z là trạng thái tương lai. Một ví là đơn vị quan sát, chưa phải người đã định danh.

| Đại lượng | Ký hiệu và đơn vị | Ý nghĩa |
|---|---|---|
| Ngân sách sử dụng được | b_i(t)≥0, một đồng tiền/token xác định | Tiền thanh khoản thực sự có thể phân bổ tại t, sau nghĩa vụ và cam kết khác |
| Tiền cần chi | O_i(u;a,z)≥0, tiền lũy kế tới u | Dòng tiền mua, đặt cọc, phí, chuyển giao, trả nợ theo lịch |
| Vốn cần sẵn có lớn nhất | K_i(a,z)≥0, tiền | Mức thiếu vốn đỉnh sau dòng vào đúng hạn và tài trợ đã xác minh |
| Chi phí kinh tế ròng | C_ij(a,z)≥0, χ theo 3.1.1 | Nguồn lực mất ròng sau thu hồi, chưa gồm T_out và D; không bằng tổng O |
| VP hiện có hiệu lực | w_ij≥0, VP | Trọng số được strategy công nhận ở snapshot; dữ liệu phiếu không chứng minh toàn tài sản hoặc nguồn lực tối đa |
| VP huy động hợp lệ | Δw_ij(a)≥0, VP | Phần tăng được scoring công nhận sau kiểm quyền, thời điểm và chống đếm trùng |
| Lợi ích thành công | B_ij≥0, χ | Biến lợi ích của 3.1.1, hoàn toàn khác b_i(t) |

χ là đơn vị lợi ích thống nhất, có thể là tiền tương đương hoặc điểm lợi ích theo quy tắc quy đổi công bố. Điều kiện ngân sách luôn xét bằng đồng tiền/token phải thanh toán, không bằng điểm lợi ích. Tài sản NFT, VP và hạn mức tín dụng chưa rút không được tự coi là b_i(t).

b_i(t) được hiểu là tiền tự có khả dụng, chưa gồm khoản vay mới của a. Nếu một mô hình sau dùng định nghĩa ngân sách bao gồm hạn mức tín dụng, phải bỏ phần tài trợ đó khỏi dòng vào vay trong công thức dưới, tránh đếm hai lần. Ngân sách của cùng tác tử dùng chung qua các đề xuất, không cấp lại nguyên b cho mỗi ví hoặc mỗi proposal.

## 2. Ràng buộc dòng tiền theo thời điểm

Xét chân trời từ t đến H, đủ để ghi các nghĩa vụ thanh toán và xử lý tài sản/nợ còn lại. H được chọn theo hành động và điều kiện hợp đồng, chưa có số mặc định. Tiền trong phần này là giá trị danh nghĩa tại lúc thanh toán; không dùng giá trị hiện tại đã chiết khấu để kiểm trả nợ.

Định nghĩa O_i là các khoản đã trả ra ngoài lũy kế, I_i là tiền vào không phải khoản vay, L_i là tiền vay đã giải ngân lũy kế, E_i là tiền vẫn thuộc tác tử nhưng đang bị khóa, ký quỹ hoặc giữ trong tài khoản không thể dùng cho nghĩa vụ đang xét. Tất cả cùng một đơn vị tiền, không âm. Tiền mở khóa làm E giảm; không đồng thời được cộng vào I. Trả vốn và lãi nằm trong O. Vốn vay được ghi vào L một lần và trở thành nghĩa vụ, không phải lợi ích kinh tế.

Tiền còn tự do tại u:

$$
\ell_i(u;a,z)=b_i(t)+I_i(u;a,z)+L_i(u;a,z)-O_i(u;a,z)-E_i(u;a,z).
\tag{B1}
$$

Đơn vị của ℓ là tiền. Công thức theo dõi khả năng thanh toán ngay sau từng sự kiện; lý do dùng nó là tổng thu cuối kỳ không bảo đảm đủ tiền tại thời điểm phải chi. Mọi khoản phải có chủ thể trả/nhận, thời điểm, trạng thái điều kiện và bằng chứng.

Đặt vốn tự có cần thiết:

$$
K_i(a,z)=\max_{u\in[t,H]}
\left[O_i(u;a,z)+E_i(u;a,z)-I_i(u;a,z)-L_i(u;a,z)\right]_+,
\qquad [x]_+=\max(x,0).
\tag{B2}
$$

K có đơn vị tiền và không âm. Trong một đường diễn biến đã xác định, điều kiện không âm của mọi ℓ tương đương K_i(a,z)≤b_i(t). K là nhu cầu vốn đỉnh, không phải chi phí mất ròng.

Một khoản hối lộ trả ngay thuộc O khi trả. Tiền chỉ khóa trong tài khoản bảo chứng thuộc E cho tới khi thanh toán hoặc mở khóa. Khi thanh toán từ tài khoản khóa, E giảm và O tăng cùng số tiền; không ghi cả hai như hai khoản chi. Việc khóa trước vẫn làm tăng K dù chuyển giao cuối cùng phụ thuộc kết quả.

Tiền bán tài sản, tiền thưởng hoặc B kỳ vọng chỉ được dùng sau khi thực sự sẵn có. Không dùng tiền bán sau H hoặc khoản xin grant chưa nhận để tài trợ một khoản mua trước snapshot. Tín dụng L cần bằng chứng hạn mức, điều kiện giải ngân, tài sản bảo đảm, kỳ hạn và khả năng tiếp cận; không tự giả định bên tấn công vay không giới hạn.

## 3. Bất định và ý nghĩa của khả thi

Tại t chưa biết z. Giữ một tập đường diễn biến Z_check được công bố, không lấy dữ liệu tương lai để chọn đường thuận lợi. Điều kiện tài chính có bảo đảm trong phạm vi tập này là:

$$
F^{fin}_i(a,t)=\text{hợp lệ}
\quad\Longleftrightarrow\quad
K_i(a,z)\le b_i(t)\ \text{với mọi }z\in Z_{check},
\tag{B3}
$$

đồng thời mọi điều kiện tài trợ, nghĩa vụ nợ và bảo đảm đều được thỏa. Đây là tiêu chuẩn khả thi theo đường diễn biến, không khẳng định chắc chắn ngoài phạm vi Z_check. Không gán phân phối hoặc mức xác suất an toàn trong nhiệm vụ này.

Nếu kiểm mỗi đường cho kết quả khác nhau, ghi “khả thi có điều kiện theo đường diễn biến”, không gọi là khả thi bảo đảm. Nếu thiếu b, lịch tiền, tín dụng hoặc giá thanh lý, kết quả là “chưa xác minh”. Kỳ vọng dòng tiền không âm chưa bảo đảm không vỡ thanh khoản ở một đường khác.

Hành động có điều chỉnh theo thông tin mới sau này phải có quy tắc điều chỉnh chỉ dựa thông tin lúc đó; không được chọn cách xoay vốn riêng cho từng z bằng cách biết trước tương lai. 3.1.2 chưa thiết kế chính sách điều chỉnh này.

Không cần giữ giả định mọi mất mát tương lai có thể được tài trợ. Nếu mô hình chỉ xét giai đoạn mở hành động, phải gọi là “đủ vốn mở”, không gọi là đủ khả năng hoàn thành nghĩa vụ. Một khoản vay chưa tất toán tại H phải kéo dài chân trời hoặc có tài sản/nghĩa vụ cuối kỳ được ghi rõ, không tự xóa nợ.

## 4. Nhiều đồng tiền và tài sản

Khi có MANA, ETH trả phí, USDT hoặc đồng thanh toán NFT khác, (B1)–(B3) phải kiểm riêng theo từng đồng c. Dùng b_i^c, O_i^c, I_i^c, L_i^c, E_i^c và ℓ_i^c; mọi ℓ_i^c phải không âm đúng hạn. b_i^c là chi tiết theo đồng của cùng khái niệm b_i(t), không phải ngân sách mới được tạo.

Có thể tổng hợp sang đơn vị chung chỉ khi mô hình có chuyển đổi khả thi, tỷ giá, phí, độ trễ và thanh khoản tại lúc chuyển. Tương đương USD không tự bảo đảm có ETH trả gas đúng hạn. USDT không mặc định bằng USD, và biết MANA decimals=18 không xác định đồng thanh toán của NFT.

Tài sản bảo đảm đã sở hữu không phải một khoản tiền ra mới, nhưng bị ràng buộc về sử dụng và phải ghi vào sổ tài sản. Nếu phải mua tài sản bảo đảm, tiền mua thuộc O; không cộng giá trị tài sản đó vào E tiền một lần nữa. Bảo đảm bằng tiền mới nằm trong E. Không cho một tài sản đã khóa đồng thời bảo đảm nhiều khoản vay vượt quyền.

Vay trực tiếp token hoặc NFT còn cần sổ số lượng tài sản và nghĩa vụ hoàn trả đúng loại. Không biến toàn bộ giá trị tài sản vay thành tiền ngân sách nếu chưa có một giao dịch chuyển đổi khả thi. Nếu bán tài sản vay, tiền bán có thể vào I nhưng nghĩa vụ mua lại/hoàn trả vẫn phải kiểm theo lịch và đơn vị tài sản; không được ghi doanh thu đó như vốn tự có miễn phí.

## 5. Khả thi về VP và kết nối mặt nạ F

Giữ F_ij(a,t) có ba trạng thái hợp lệ, không hợp lệ, chưa xác minh như 3.1.1. Một hành động chỉ đi qua khi cả tính khả thi tài chính và kỹ thuật/quyền đều hợp lệ. Nếu một điều kiện đã sai, kết quả không hợp lệ; nếu chưa có điều kiện sai nhưng còn dữ liệu thiếu, kết quả chưa xác minh.

Biểu thức khái niệm cho lượng tăng:

$$
\Delta w_{ij}(a)=
\mathcal S_j(\mathcal A_i^{a},\mathcal R^{a};b_j^{snap})
-\mathcal S_j(\mathcal A_i^{a_0},\mathcal R^{a_0};b_j^{snap}).
\tag{B4}
$$

S_j là ánh xạ scoring đúng strategy, chain/block và tham số của j; A là trạng thái tài sản; R là trạng thái quyền như ủy quyền; b_j^snap là block snapshot, khác ngân sách b_i. Kết quả có đơn vị VP. Đối với hành động gọi là tăng VP cần hiệu không âm, nhưng không mặc định mọi hành động đều tăng. (B4) là giao diện cần xác minh, chưa tái thực thi strategy và không dùng để tính một con số VP mới ở đây.

Không thay (B4) bằng tổng VP mua được từng kênh nếu các quyền trùng nhau. Chuyển phiếu của một người khác sang choice mục tiêu là thay phân bổ phiếu, chưa chắc tạo Δw mới. Một khoản chuyển giao hoặc thuê tài sản không tự tạo quyền bỏ phiếu.

## 6. Điều kiện cần kiểm tra theo kênh

| Kênh | Quyền/strategy đã thấy trong metadata lịch sử | Thời gian và kiểm tra bắt buộc | Khả năng định giá hiện tại |
|---|---|---|---|
| MANA tự có/mua thêm | erc20-balance-of và multichain; metadata có MANA Ethereum/Polygon | Số dư hữu hiệu tại block thích hợp, bridge/mapping từng chuỗi, quyền của đúng ví; mua trước snapshot cũng chưa đủ nếu chưa ghi nhận | Có giá ngày, chưa có đường giá thực thi và thanh khoản lịch sử đủ quy mô |
| LAND/ESTATE/NAME | erc721-with-multiplier; decentraland-estate-size; tham số LAND/estateSize 2.000, NAMES 100 có trong cấu hình quan sát | Sở hữu/quyền tại snapshot, kích thước estate, nhận diện token và phần đất không đếm đôi | Có giao dịch chọn lọc; chưa xác minh đồng/đơn vị thanh toán đầy đủ |
| Wearables | decentraland-wearable-rarity với collection/rarity multipliers | Collection, độ hiếm, quyền và số dư tại block; không suy giá từ multiplier | Chưa có mẫu giá wearables phù hợp trong bảng sales đang lọc parcel/estate/ens |
| Ủy quyền | delegation và strategies lồng nhau | Cạnh có hiệu lực, quyền ghi đè/tự vote, scoring version, chống đếm hai lần và thời điểm áp dụng | Cạnh hiện tại không phải mạng lịch sử; không có giá nhận ủy quyền |
| Thuê/quyền liên quan rental | Tên strategy quan sát là decentraland-rental-lessors | Kiểm lessor/tenant, hợp đồng và code lịch sử; không mặc định người thuê nhận VP; kiểm overlap VP sở hữu | 251 bản ghi thuê, tiền/đơn vị và quyền tạo VP chưa được xác minh đủ |
| Vay giữ qua snapshot | Chỉ là kênh tài trợ giả định, không phải strategy riêng đã chứng minh | Tài sản vay phải tạo quyền tại snapshot, kỳ hạn/thu hồi/bảo đảm, phí và đủ thanh khoản | Chưa có dữ liệu thị trường vay gắn proposal để định giá |
| Chuyển giao cho bên đang có VP | Tác động hành động của bên khác, không phải tự tăng tài sản của i | Quyền vote hợp lệ của bên nhận, điều kiện thanh toán và khả năng cam kết | Chưa có dữ liệu hối lộ gắn sự kiện; chỉ là giao diện cho mục sau |
| Flash loan | Chưa có đường huy động VP hợp lệ được chứng minh | Chỉ kiểm điều kiện ở mục 7 | Chưa có mức phí/lợi nhuận hoặc kết luận khả thi |

Các hệ số trong metadata là cấu hình quan sát, không phải giá thị trường, tỷ lệ đổi VP thành USD hoặc chứng nhận version scoring đã triển khai. Candidate Governance rule của Baseline cũng không thay việc xác minh scoring.

## 7. Flash loan: giới hạn kiểm tra

Đối với khoản vay nhanh thuần túy được hoàn trả trong cùng giao dịch, cần kiểm xem trạng thái tạm thời có thực sự đi vào dữ liệu mà scoring đọc ở block lịch sử hay không. Phải biết call path, trạng thái được đọc, thời điểm snapshot, chuỗi, nguồn vay, tài sản và việc hoàn trả. Nếu trạng thái đọc là số dư sau khi đã trả và không có quyền khác còn hiệu lực, không suy khoản vay đó tăng VP.

Mô tả hoàn trả trong cùng giao dịch tham khảo [Aave V3, hướng dẫn flash loans](https://aave.com/docs/aave-v3/guides/flash-loans). Đây chỉ là nguồn giải thích loại giao dịch, không phải chứng cứ Decentraland sử dụng nó, không áp mức phí hiện tại cho 2021–2023, không gộp trường hợp mở vị thế nợ dài hơn thành khoản vay nhanh thuần túy.

Cần kiểm cả nguồn trả vốn/phí, gas khi thành công hoặc revert và tính hợp lệ của quyền giữ qua snapshot. Chưa viết đường giao dịch tấn công, cân bằng hoặc kết quả thuộc 3.2.2.

## 8. Liên kết với quyết định và chiều tác động

Khả thi tài chính là điều kiện phải có của hành động, còn ΔU_ij(a;a0)>ε_i là điều kiện động cơ của 3.1.1. Hai điều kiện không tương đương. Giá trị thu hồi cao có thể làm chi phí ròng thấp nhưng khoản mua ban đầu vẫn đòi b đủ lớn. Ngược lại, đủ tiền không làm hành động có lợi.

Giữ lịch tiền, giá, tín dụng và các biến khác cố định, tăng b_i(t) mở rộng hoặc giữ nguyên tập khả thi. Điều đó không bắt buộc làm tác tử tấn công, không trực tiếp tăng utility của cùng một hành động và không bảo đảm tác động đơn điệu khi giá/đối thủ phản ứng nội sinh.

Tăng phí hay chuyển giao chắc phải trả, giữ mọi thành phần khác cố định, có thể làm tăng K và giảm ΔU. Tăng chi phí cơ hội làm giảm ΔU nhưng không nhất thiết tăng nhu cầu tiền ngay. Giảm giá trị thu hồi có thể giảm lợi ích và làm thiếu tiền trả nợ muộn, dù vốn mở không đổi. Chưa tìm chiến lược tối ưu hoặc giải cân bằng.

## 9. Đầu vào còn thiếu

Cần b theo đồng tiền, nghĩa vụ đã cam kết, lịch chi/khóa/mở khóa, tín dụng có thể tiếp cận, quyền tài sản tại snapshot, chi phí thực thi giao dịch, chân trời thu hồi và giá thanh lý có điều kiện. Chưa có dữ liệu đủ để gán một ngân sách tác tử thật. Không lấy treasury DAO, khoản xin grant, VP hoặc tổng giá tài sản làm b_i(t).

Đặc tả đủ làm hợp đồng cho các mô-đun sau. Mọi tính toán thực thi còn phải phân biệt hợp lệ, không hợp lệ và thiếu dữ liệu; không mặc định unknown là 0.
