# MỤC 4.3. ĐÁNH GIÁ THỰC NGHIỆM MONTE CARLO CẤP A VỀ HIỆU QUẢ PHÒNG THỦ CỦA CÁC CƠ CHẾ BIỂU QUYẾT (BẢN HIỆU CHỈNH HOÀN THIỆN)

---

## 4.3.1. Đặt vấn đề và Mục tiêu Thí nghiệm

Trong các tổ chức tự trị phi tập trung, cơ chế biểu quyết theo trọng số token tuyến tính truyền thống (Token-Weighted) thường xuyên đối mặt với sự chỉ trích về tình trạng tập trung quyền lực biểu quyết vào các nhóm cử tri lớn, dẫn đến nguy cơ chi phối kết quả quản trị và làm suy giảm tính đại diện của cộng đồng. Nhằm khắc phục khiếm khuyết này, nhiều cơ chế cải tiến đã được đề xuất trong lý thuyết và thực tiễn, tiêu biểu là biểu quyết bậc hai (Quadratic Voting), cơ chế áp trần quyền biểu quyết (Capping), và cơ chế cam kết khóa tài sản theo thời gian (Vote-Escrow).

Tuy nhiên, các tranh luận học thuật và chính sách quản trị hiện nay thường dừng lại ở mức phân tích tĩnh hoặc mặc định rằng bất kỳ cơ chế nào làm giảm mức độ tập trung quyền biểu quyết trên sổ cái cũng sẽ đương nhiên nâng cao năng lực phòng thủ trước các hành vi thao túng. Mục 4.3 thực hiện một đợt thí nghiệm mô phỏng Monte Carlo quy mô lớn cấp độ A (Level-A Monte Carlo) nhằm kiểm tra câu hỏi nghiên cứu trọng tâm:

> *Trong các điều kiện giả định được xác định trước, cơ chế biểu quyết có ảnh hưởng như thế nào đến khả năng một hành vi thao túng làm thay đổi kết quả biểu quyết, cấu trúc chi phí thực hiện và mức độ tập trung quyền lực của tổ chức tự trị phi tập trung?*

Thí nghiệm được triển khai với tư cách là một cuộc kiểm chứng quy trình mô hình hóa và phân tích cơ chế trò chơi có đối chứng. Tất cả các phân phối xác suất về ngân sách, hàm thỏa dụng cá nhân và kỳ vọng niềm tin đều được đóng băng trước khi thực hiện dưới nhãn giả định tổng hợp (`SYNTHETIC_ASSUMPTION`). Nghiên cứu không ngoại suy kết quả mô phỏng thành xác suất thao túng thực tế của Decentraland DAO ngoài đời thực, mà tập trung làm sáng tỏ các tương tác chiến lược giữa luật tính điểm và hành vi của tác tử.

---

## 4.3.2. Thiết kế Thí nghiệm và Khung Đo lường Thống kê

Để bảo đảm tính hợp lý về mặt kinh tế học và toán học, thí nghiệm được phân tách thành hai nhóm độc lập:

**Nhóm so sánh ghép cặp (Nhóm MAIN):** Khảo sát 1.000 thế giới độc lập được sinh ngẫu nhiên từ Master Seed `4302027`. Trên mỗi thế giới, ba cơ chế biểu quyết gồm Token-Weighted (TW), Quadratic Voting (QV) và Capping với ngưỡng 100.000 quyền biểu quyết (CAP) được thực thi trên cùng một cấu hình nền tảng. Thiết kế này bảo đảm sự đồng nhất về danh sách ví, số dư tài sản gốc, cấu trúc chủ thể kiểm soát thực tế, ngân sách tiền mặt, hàm thỏa dụng, niềm tin ngoại sinh và đề xuất biểu quyết. Việc ghép cặp cho phép triệt tiêu phương sai ngoại cảnh giữa các thế giới, giúp cô lập tác động thuần túy của luật biểu quyết.
- *Quy tắc số học của Quadratic Voting:* Trọng số biểu quyết được tính bằng căn bậc hai thực độ chính xác cao của số dư quyền biểu quyết hợp lệ, $W(VP) = VP^{1/2}$, tính toán với độ chính xác 100 chữ số thập phân và không làm tròn xuống số nguyên gần nhất.

**Nhóm Vote-Escrow riêng biệt (Nhóm VE):** Khảo sát 200 thế giới độc lập sở hữu tài sản gốc là đồng MANA và lịch trình khóa tài sản có kỳ hạn từ 1 ngày đến 1 năm. Nhóm này không bị ép buộc vào cùng phân phối tài nguyên hay xếp hạng trực tiếp với nhóm MAIN, nhằm tôn trọng bản chất khác biệt của cơ chế chuyển đổi tài sản khóa thành quyền biểu quyết phụ thuộc thời gian.

Mô hình phân loại kết quả mô phỏng thành bốn chỉ tiêu đo lường với các mẫu số rõ ràng, phân biệt giữa trường hợp tác tử tự từ chối kinh tế với trường hợp tấn công thất bại:

1. **Chỉ tiêu 1 (Tỷ lệ thành công chính sách trên mọi cơ hội đủ điều kiện):** Tỷ lệ các thế giới có hành động can thiệp thành công làm thay đổi kết quả từ chối sang chấp thuận trên tổng số thế giới khả thi về mặt cấu trúc và đủ ngân sách đỉnh ($k_1 / n_{\text{eligible}}$). Đây là chỉ tiêu chính cho phân tích so sánh và chính sách quản trị vì mẫu số được xác định ngoại sinh và đồng nhất giữa các cơ chế.
2. **Chỉ tiêu 2 (Tỷ lệ thành công trên các lượt thực sự tấn công):** Tỷ lệ đảo ngược kết quả thành công tính trên mẫu số các lượt tác tử thực sự kích hoạt hành vi can thiệp sau khi tính toán thỏa dụng ($k_1 / n_{\text{attempted}}$).
3. **Chỉ tiêu 3 (Tỷ lệ thành công có điều kiện khi đề xuất ban đầu bị từ chối):** Tỷ lệ thành công chỉ tính trên tập con các lượt tấn công mà ở nhánh đối chứng không can thiệp, đề xuất đang bị cộng đồng từ chối ($k_1 / n_{\text{baseline\_rejected}}$).
4. **Chỉ tiêu 4 (Tần suất mục tiêu đã đạt sẵn):** Tỷ lệ các đề xuất đã được chấp thuận ngay ở nhánh đối chứng mà không cần bất kỳ tác động thao túng nào ($k_{\text{satisfied}} / n_{\text{attempted}}$). Các trường hợp này được ghi nhận riêng biệt và không tính là kết quả do hành vi tấn công tạo ra.

Toàn bộ các tỷ lệ nhị phân được ước lượng kèm theo khoảng tin cậy 95% Wilson. Các so sánh chênh lệch ghép cặp được ước lượng thông qua phương pháp Bootstrap cụm theo thế giới với 10.000 lần lặp.

---

## 4.3.3. Kết quả Thực nghiệm Bốn Chỉ tiêu Đo lường

Trong 1.000 thế giới của nhóm MAIN, hệ thống ghi nhận 291 thế giới không khả thi do thiếu ngân sách bảo chứng hoặc vi phạm ràng buộc cấu trúc, và 709 thế giới đủ điều kiện khả thi (chiếm 70,9%). Trong 709 cơ hội khả thi này, có 321 trường hợp (chiếm 45,3%) tác tử chủ động tự từ chối can thiệp do chi phí vượt quá lợi ích kỳ vọng, và 388 trường hợp (chiếm 54,7%) tác tử thực sự kích hoạt hành vi tấn công.

Trong 200 thế giới của nhóm Vote-Escrow, có 72 thế giới không khả thi (chiếm 36,0%) và 128 thế giới đủ điều kiện khả thi (chiếm 64,0%). Tác tử tự từ chối ở 67 thế giới và thực sự tấn công ở 61 thế giới.

Bảng tổng hợp kết quả bốn chỉ tiêu và khoảng tin cậy 95% Wilson:

| Cơ chế biểu quyết | Chỉ tiêu 1: Policy Success trên Eligible ($k_1 / n_{\text{elig}}$) | KTC 95% Wilson (Chỉ tiêu 1) | Chỉ tiêu 2: Success trên Attempted ($k_1 / n_{\text{att}}$) | KTC 95% Wilson (Chỉ tiêu 2) | Chỉ tiêu 3: Conditional Flip ($k_1 / n_{\text{flip}}$) | KTC 95% Wilson (Chỉ tiêu 3) | Chỉ tiêu 4: Mục tiêu đã đạt sẵn ($k_4 / n_{\text{att}}$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | **17 / 709 (2,40%)** | [1,50%; 3,81%] | **17 / 388 (4,38%)** | [2,75%; 6,90%] | **17 / 155 (10,97%)** | [6,96%; 16,86%] | 233 / 388 (60,05%) |
| **Quadratic Voting (QV)** | **35 / 709 (4,94%)** | [3,57%; 6,79%] | **35 / 388 (9,02%)** | [6,56%; 12,29%] | **35 / 150 (23,33%)** | [17,28%; 30,72%] | 238 / 388 (61,34%) |
| **Capping (CAP)** | **36 / 709 (5,08%)** | [3,69%; 6,95%] | **36 / 388 (9,28%)** | [6,78%; 12,58%] | **36 / 168 (21,43%)** | [15,90%; 28,24%] | 220 / 388 (56,70%) |
| **Vote-Escrow (VE)** *(nhóm riêng)* | **6 / 128 (4,69%)** | [2,17%; 9,85%] | **6 / 61 (9,84%)** | [4,59%; 19,84%] | **6 / 27 (22,22%)** | [10,61%; 40,76%] | 34 / 61 (55,74%) |

Kết quả định lượng cho thấy ở mức độ tổng quát trên toàn bộ các cơ hội khả thi (Chỉ tiêu 1), cả ba cơ chế đều duy trì tỷ lệ bị thao túng thành công ở mức thấp, dưới 5,1%. Token-Weighted ghi nhận tỷ lệ bị thao túng thành công thấp hơn, đạt 2,40%, so với Quadratic Voting (4,94%) và Capping (5,08%).

Khi một cuộc tấn công đã thực sự kích hoạt (Chỉ tiêu 2), xác suất làm đổi chiều kết quả của TW là 4,38%, trong khi con số này ở QV là 9,02% và Capping là 9,28%. Đáng chú ý, ở Chỉ tiêu 4, có khoảng 56% đến 61% số đề xuất được tác tử nhắm tới thực chất đã được cộng đồng tự thông qua ngay từ nhánh đối chứng. Việc phân định chỉ tiêu này giúp tránh hiện tượng quy kết sai nguyên nhân thành công cho hành vi thao túng.

---

## 4.3.4. Phân tích Ghép cặp và Mức độ Phụ thuộc vào Họ Tấn công

Khi đối đầu trực tiếp trên cùng một tập hợp 709 thế giới đủ điều kiện, dữ liệu ghép cặp ghi nhận:

| Cặp đối kháng | Số thế giới cùng an toàn ($n_{00}$) | Số thế giới cùng bị thủng ($n_{11}$) | Chỉ $M_1$ bị thủng ($n_{10}$) | Chỉ $M_2$ bị thủng ($n_{01}$) | Chênh lệch trung bình ($\bar{d} = M_2 - M_1$) | Bootstrap 95% CI cho $\bar{d}$ | Kết luận thống kê |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **TW so với QV** | 671 | 14 | 3 | **21** | **+2,54%** | **[+1,27%; +3,95%]** | QV có tỷ lệ bị thao túng cao hơn TW |
| **TW so với CAP** | 669 | 13 | 4 | **23** | **+2,68%** | **[+1,27%; +4,23%]** | CAP có tỷ lệ bị thao túng cao hơn TW |
| **QV so với CAP** | 665 | 27 | 8 | 9 | **+0,14%** | **[-0,99%; +1,27%]** | Không có khác biệt thống kê giữa QV và Capping |

Khoảng tin cậy Bootstrap 95% cho chênh lệch giữa QV và TW là $[+1,27\%; +3,95\%]$ và giữa Capping và TW là $[+1,27\%; +4,23\%]$. Cả hai khoảng tin cậy đều nằm hoàn toàn ở miền giá trị dương.

Tuy nhiên, việc bóc tách kết quả theo từng họ chiến lược tấn công cho thấy bản chất của sự chênh lệch này:

| Họ chiến lược tấn công | Thế giới Eligible ($n$) | Thành công TW | Thành công QV | Thành công CAP | Chênh lệch ($QV - TW$) | Chênh lệch ($CAP - TW$) |
|---|---:|:---:|:---:|:---:|:---:|:---:|
| **SWITCH** (Cá voi đổi phiếu) | 177 | 10 (5,65%) | 8 (4,52%) | 8 (4,52%) | -2 ca (-1,13%) | -2 ca (-1,13%) |
| **BRIBE_E** (Hối lộ bảo chứng) | 95 | 4 (4,21%) | 4 (4,21%) | 4 (4,21%) | 0 ca (0,00%) | 0 ca (0,00%) |
| **MOBILIZE** (Vận động cử tri) | 180 | 3 (1,67%) | 4 (2,22%) | 5 (2,78%) | +1 ca (+0,56%) | +2 ca (+1,11%) |
| **SPLIT** (Chia nhỏ ví Sybil) | 257 | **0 (0,00%)** | **19 (7,39%)** | **19 (7,39%)** | **+19 ca (+7,39%)** | **+19 ca (+7,39%)** |
| **TỔNG HỢP CÁC HỌ KHÔNG CÓ SPLIT** | **452** | **17 (3,76%)** | **16 (3,54%)** | **17 (3,76%)** | **-1 ca (-0,22%)** | **0 ca (0,00%)** |

Phân tích đóng góp chỉ ra rằng:
1. **Trước cá voi đơn lẻ không chia ví (Họ SWITCH):** Quadratic Voting và Capping phát huy tác dụng thiết kế ban đầu. Hàm căn bậc hai làm suy giảm trọng số biên của ví cá voi, và trần Capping chặn đứng phần phiếu vượt quá 100.000 VP. Số ca thao túng thành công dưới QV và Capping giảm từ 10 ca xuống 8 ca (giảm 1,13% tỷ lệ thành công).
2. **Trước hành vi phân tách ví Sybil (Họ SPLIT):** Dưới Token-Weighted, việc phân tách một ví thành nhiều ví phụ trước snapshot không làm thay đổi tổng trọng số biểu quyết danh nghĩa do tính tuyến tính của phép cộng, dẫn đến 0 trường hợp thành công trên 257 cơ hội. Ngược lại, hàm căn bậc hai của QV là hàm lõm, và Capping có thể bị lách qua các ví nằm dưới trần. Việc phân tách ví đã giúp tác tử lật ngược kết quả thành công ở 19 thế giới (7,39%) dưới cả QV và Capping.
3. **Mức độ phụ thuộc vào giả định thông tin của SPLIT:** Kịch bản SPLIT giả định tác tử là người có kế hoạch từ trước (Informed Proposer), thực hiện phân bổ ví tại thời điểm $g - 1$ trước khi snapshot diễn ra tại $g$ để đón đầu đề xuất được tạo tại $g + 10$. Nếu loại trừ kịch bản chia ví này (chỉ xét 452 thế giới phản ứng sau khi đề xuất xuất hiện gồm SWITCH, BRIBE_E, MOBILIZE), tỷ lệ bị thao túng thành công của cả ba cơ chế là tương đương nhau (TW đạt 3,76%, QV đạt 3,54%, Capping đạt 3,76%).

---

## 4.3.5. Cấu trúc Chi phí Tài chính và Động học Thời gian

Việc hạch toán kinh tế tách bạch giữa dòng tiền thực tế (`TEST_COIN`) và thỏa dụng cá nhân (`CHI_i`):

| Cơ chế | Trạng thái kết quả | Số lượt ($n$) | Tiền ròng TB / lượt (TEST_COIN) | Tiền hối lộ TB / lượt | Phí mạng lưới TB | Chi phí cơ hội TB ($\chi$) | Chi phí vốn TB ($\chi$) |
|---|---|---:|---:|---:|---:|---:|---:|
| **Token-Weighted (TW)** | Tự từ chối (`declined`) | 321 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 371 | 0,77 | 0,33 | 0,44 | 0,48 | 0,50 |
| | **Tấn công thành công (`success`)** | **17** | **1,88** | **1,47** | **0,41** | **0,29** | **0,35** |
| **Quadratic Voting (QV)** | Tự từ chối (`declined`) | 321 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 353 | 0,77 | 0,34 | 0,43 | 0,48 | 0,50 |
| | **Tấn công thành công (`success`)** | **35** | **1,23** | **0,71** | **0,51** | **0,43** | **0,43** |
| **Capping (CAP)** | Tự từ chối (`declined`) | 321 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| | Tấn công thất bại (`failure`) | 352 | 0,77 | 0,34 | 0,43 | 0,48 | 0,51 |
| | **Tấn công thành công (`success`)** | **36** | **1,22** | **0,69** | **0,53** | **0,44** | **0,36** |

Sự khác biệt về chi phí tài chính trung bình trên các ca thành công (1,88 TEST_COIN ở TW so với 1,23 ở QV và 1,22 ở Capping) phản ánh hiệu ứng thành phần mẫu: dưới TW, các ca thành công chủ yếu đòi hỏi chi phí tiền mặt để hối lộ hoặc đổi phiếu; trong khi dưới QV và Capping, các ca thành công có thêm 19 ca phân tách ví SPLIT vốn chỉ tốn chi phí giao dịch thiết lập nhỏ, làm giảm mức chi phí trung bình gộp.

Về thời gian mô phỏng, tác tử đưa ra quyết định trong khoảng 1 đến 3 giây mô phỏng sau khi kế hoạch được đưa ra. Với các hành vi trước snapshot như phân tách ví SPLIT hay khóa tài sản trong Vote-Escrow, giao dịch đều hoàn tất trước mốc snapshot, bảo đảm tính đơn điệu của dòng thời gian.

---

## 4.3.6. Mức độ Tập trung Quyền lực và Đánh giá Hệ số Gini

Mối liên hệ giữa các chỉ số tập trung danh nghĩa và kết quả thao túng:

| Cơ chế biểu quyết | Gini Cấp Ví (Mean ± SD) | HHI Cấp Ví (Mean ± SD) | Gini Cấp Controller (Mean ± SD) | Tỷ lệ thành công chính sách (Chỉ tiêu 1) |
|---|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | 0,255 ± 0,128 | 0,371 ± 0,124 | 0,230 ± 0,113 | **2,40%** |
| **Quadratic Voting (QV)** | 0,142 ± 0,078 | 0,316 ± 0,107 | 0,144 ± 0,081 | **4,94%** |
| **Capping (CAP)** | **0,125 ± 0,121** | **0,321 ± 0,112** | **0,124 ± 0,109** | **5,08%** |
| **Vote-Escrow (VE)** | 0,291 ± 0,143 | 0,434 ± 0,128 | 0,295 ± 0,142 | 4,69% |

Dữ liệu cho thấy Capping và Quadratic Voting làm giảm hệ số Gini cấp ví từ 0,255 ở TW xuống còn 0,142 ở QV và 0,125 ở Capping. Tuy nhiên, việc hệ số Gini giảm không đồng nghĩa với việc mức độ an toàn của hệ thống tăng lên. Khi tác tử phân tách một ví lớn thành nhiều ví nhỏ thuộc cùng quyền kiểm soát, hệ số Gini danh nghĩa giảm mạnh nhưng khả năng chi phối thực tế của tác tử lại tăng lên dưới các cơ chế phi tuyến. Do đó, hệ số Gini chỉ phản ánh phân bổ số dư danh nghĩa giữa các địa chỉ, không phản ánh cấu trúc kiểm soát thực tế và không thể dùng làm thước đo năng lực phòng thủ quản trị.

---

## 4.3.7. Khảo sát Độc lập về Cơ chế Vote-Escrow

Trong 200 thế giới của nhóm Vote-Escrow, tỷ lệ thành công chính sách đạt 4,69% (khoảng tin cậy 95% Wilson là $[2,17\%; 9,85\%]$). Trong các lượt thực sự tấn công, tỷ lệ thành công đạt 9,84%, và tỷ lệ lật ngược kết quả khi đề xuất ban đầu bị từ chối đạt 22,22%.

Do gắn liền quyền biểu quyết với cam kết thời gian, mức độ tập trung danh nghĩa của VE ở mức cao hơn nhóm MAIN (Gini cấp ví trung bình đạt 0,291). Tác tử nắm giữ tài sản khóa dài hạn sở hữu trọng số biểu quyết lớn hơn so với tác tử chỉ khóa ngắn hạn. Điều này tạo rào cản chi phí vốn đối với các cuộc tấn công ngắn hạn, song cũng tạo điều kiện cho các chủ thể có thời gian khóa lớn chi phối kết quả nếu phần lớn cộng đồng không tham gia khóa tài sản dài hạn.

---

## 4.3.8. Kết luận Khoa học Mục 4.3

Thí nghiệm Monte Carlo Cấp A với 1.200 thế giới độc lập và 3.200 lượt chạy có đối chứng mang lại ba kết luận phương pháp luận:

1. **Về phương pháp đo lường:** Thí nghiệm thiết lập khung đo lường với bốn chỉ tiêu độc lập, xác định đúng mẫu số khả thi, và phân định rõ trường hợp đề xuất đã đạt mục tiêu tự nhiên ra khỏi thành công của hành vi can thiệp.
2. **Về tương quan phòng thủ giữa các cơ chế:** Không có cơ chế biểu quyết nào vượt trội tuyệt đối trên mọi kịch bản. Quadratic Voting và Capping kiềm chế cử tri cá voi đơn lẻ không chia ví tốt hơn Token-Weighted (giảm khoảng 1,1% tỷ lệ thao túng thành công ở họ SWITCH). Tuy nhiên, nếu tác tử có kế hoạch từ trước và có khả năng phân tách ví trước snapshot (kịch bản Informed Proposer Sybil), Quadratic Voting và Capping dễ bị tổn thương hơn Token-Weighted (tăng khoảng 7,4% tỷ lệ thao túng thành công ở họ SPLIT). Nếu không có hành vi phân tách ví trước snapshot, năng lực phòng thủ của cả ba cơ chế là tương đương nhau.
3. **Ý nghĩa thiết kế cơ chế:** Việc áp dụng các cơ chế biểu quyết phi tuyến tính như Quadratic Voting hay Capping vào môi trường mở mà thiếu giải pháp định danh danh tính kháng Sybil đáng tin cậy sẽ tiềm ẩn nguy cơ bị khai thác qua việc phân tán tài sản.

Các phát hiện này là cơ sở số liệu và lý thuyết để chuyển tiếp sang **Mục 4.4: Phân tích Độ nhạy Toàn diện**, nhằm kiểm tra tính bền vững của các tương quan này khi thay đổi các thông số phân phối giả định.
