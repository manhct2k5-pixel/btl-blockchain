# MỤC 4.3. ĐÁNH GIÁ THỰC NGHIỆM MONTE CARLO CẤP A VỀ HIỆU QUẢ PHÒNG THỦ CỦA CÁC CƠ CHẾ BIỂU QUYẾT

---

## 4.3.1. Đặt vấn đề và Mục tiêu Thí nghiệm

Trong các tổ chức tự trị phi tập trung, cơ chế biểu quyết theo trọng số token tuyến tính truyền thống (Token-Weighted) thường xuyên đối mặt với sự chỉ trích về tình trạng tập trung quyền lực biểu quyết vào các nhóm cá voi, dẫn đến nguy cơ thao túng kết quả quản trị và làm suy giảm tính đại diện của cộng đồng. Nhằm khắc phục khiếm khuyết này, nhiều cơ chế cải tiến đã được đề xuất trong lý thuyết và thực tiễn, tiêu biểu là biểu quyết bậc hai có giới hạn (Quadratic Voting), cơ chế áp trần quyền biểu quyết (Capping), và cơ chế cam kết khóa tài sản theo thời gian (Vote-Escrow).

Tuy nhiên, các tranh luận học thuật và chính sách quản trị hiện nay thường dừng lại ở mức phân tích tĩnh hoặc giả định một cách giản đơn rằng bất kỳ cơ chế nào làm giảm mức độ tập trung quyền biểu quyết trên sổ cái cũng sẽ đương nhiên nâng cao năng lực phòng thủ trước các hành vi thao túng. Mục 4.3 thực hiện một đợt thí nghiệm mô phỏng Monte Carlo quy mô lớn cấp độ A (Level-A Monte Carlo) nhằm kiểm định thực nghiệm câu hỏi khoa học trọng tâm:

> *Trong các điều kiện giả định được chuẩn hóa, cơ chế biểu quyết có tác động như thế nào đến khả năng một hành vi thao túng làm thay đổi kết quả biểu quyết, cấu trúc chi phí thực hiện và mức độ tập trung quyền lực của tổ chức tự trị phi tập trung?*

Thí nghiệm được triển khai với tư cách là một cuộc kiểm chứng quy trình mô hình hóa và phân tích cơ chế trò chơi có đối chứng. Tất cả các phân phối xác suất về ngân sách, hàm thỏa dụng cá nhân và kỳ vọng niềm tin đều được đóng băng trước khi thực hiện dưới nhãn giả định tổng hợp (`SYNTHETIC_ASSUMPTION`). Nghiên cứu không ngoại suy kết quả mô phỏng thành xác suất thao túng tuyệt đối ngoài đời thực của Decentraland DAO, mà tập trung làm sáng tỏ các tương tác chiến lược giữa luật tính điểm và hành vi của tác tử.

---

## 4.3.2. Thiết kế Thí nghiệm và Khung Đo lường Thống kê

Để bảo đảm tính hợp lý về mặt kinh tế học và toán học, thí nghiệm được phân tách thành hai nhóm độc lập:

**Nhóm so sánh ghép cặp (Nhóm MAIN):** Khảo sát 1.000 thế giới độc lập được sinh ngẫu nhiên từ Master Seed `4302027`. Trên mỗi thế giới, ba cơ chế biểu quyết gồm Token-Weighted (TW), Quadratic Voting (QV) và Capping với ngưỡng 100.000 quyền biểu quyết (CAP) được thực thi trên cùng một cấu hình nền tảng. Thiết kế này bảo đảm sự đồng nhất tuyệt đối về danh sách ví, số dư tài sản gốc, cấu trúc chủ thể kiểm soát thực tế, ngân sách tiền mặt, hàm thỏa dụng, niềm tin ngoại sinh và đề xuất biểu quyết. Việc ghép cặp hoàn hảo cho phép triệt tiêu phương sai ngoại cảnh giữa các thế giới, giúp cô lập tác động thuần túy của luật biểu quyết.

**Nhóm Vote-Escrow riêng biệt (Nhóm VE):** Khảo sát 200 thế giới độc lập sở hữu tài sản gốc là đồng MANA và lịch trình khóa tài sản có kỳ hạn từ 1 ngày đến 1 năm. Nhóm này không bị ép buộc vào cùng phân phối tài nguyên hay xếp hạng trực tiếp với nhóm MAIN, nhằm tôn trọng bản chất khác biệt của cơ chế chuyển đổi tài sản khóa thành quyền biểu quyết phụ thuộc thời gian.

Mô hình phân loại toàn diện kết quả mô phỏng thành bốn chỉ tiêu đo lường với các mẫu số rõ ràng, khắc phục triệt để hiện tượng lẫn lộn giữa trường hợp tác tử tự từ chối kinh tế với trường hợp tấn công thất bại:

1. **Chỉ tiêu 1 (Tỷ lệ thành công chính sách trên mọi cơ hội đủ điều kiện - Eligible Policy Success Rate):** Tỷ lệ các thế giới có hành động can thiệp thành công làm lật ngược kết quả từ chối sang chấp thuận trên tổng số thế giới khả thi về mặt cấu trúc và đủ ngân sách đỉnh ($k_1 / n_{\text{eligible}}$). Đây là chỉ tiêu chính cho phân tích so sánh và chính sách quản trị vì mẫu số được xác định ngoại sinh và đồng nhất giữa các cơ chế.
2. **Chỉ tiêu 2 (Tỷ lệ thành công trên các lượt thực sự tấn công - Attempted Success Rate):** Tỷ lệ đảo ngược kết quả thành công tính trên mẫu số các lượt tác tử thực sự kích hoạt hành vi can thiệp sau khi tính toán thỏa dụng ($k_1 / n_{\text{attempted}}$).
3. **Chỉ tiêu 3 (Tỷ lệ thành công có điều kiện khi đề xuất ban đầu bị từ chối - Conditional Flip Success Rate):** Tỷ lệ thành công chỉ tính trên tập con các lượt tấn công mà ở nhánh đối chứng không can thiệp, đề xuất đang bị cộng đồng từ chối ($k_1 / n_{\text{baseline\_rejected}}$).
4. **Chỉ tiêu 4 (Tần suất mục tiêu đã đạt sẵn - Target Already Satisfied Rate):** Tỷ lệ các đề xuất đã được chấp thuận ngay ở nhánh đối chứng mà không cần bất kỳ tác động thao túng nào ($k_{\text{satisfied}} / n_{\text{attempted}}$). Các trường hợp này được ghi nhận riêng biệt và tuyệt đối không tính là chiến công của hành vi tấn công.

Toàn bộ các tỷ lệ nhị phân được ước lượng kèm theo khoảng tin cậy 95% bất đối xứng Wilson (Wilson Score Interval). Các so sánh chênh lệch ghép cặp được ước lượng thông qua phương pháp Bootstrap cụm theo thế giới với 10.000 lần lặp.

---

## 4.3.3. Kết quả Thực nghiệm Bốn Chỉ tiêu Đo lường

Trong 1.000 thế giới của nhóm MAIN, hệ thống ghi nhận 291 thế giới không khả thi do thiếu ngân sách bảo chứng hoặc vi phạm ràng buộc cấu trúc, và 709 thế giới đủ điều kiện khả thi ($70,9\%$). Trong 709 cơ hội khả thi này, có 321 trường hợp ($45,3\%$) tác tử attacker chủ động tự từ chối can thiệp do chi phí vượt quá lợi ích kỳ vọng, và 388 trường hợp ($54,7\%$) tác tử thực sự kích hoạt hành vi tấn công.

Trong 200 thế giới của nhóm Vote-Escrow, có 72 thế giới không khả thi ($36,0\%$) và 128 thế giới đủ điều kiện khả thi ($64,0\%$). Tác tử tự từ chối ở 67 thế giới và thực sự tấn công ở 61 thế giới.

Bảng tổng hợp kết quả bốn chỉ tiêu và khoảng tin cậy 95% Wilson được trình bày dưới đây:

| Cơ chế biểu quyết | Chỉ tiêu 1: Policy Success trên Eligible ($k_1 / n_{\text{elig}}$) | KTC 95% Wilson (Chỉ tiêu 1) | Chỉ tiêu 2: Success trên Attempted ($k_1 / n_{\text{att}}$) | KTC 95% Wilson (Chỉ tiêu 2) | Chỉ tiêu 3: Conditional Flip ($k_1 / n_{\text{flip}}$) | KTC 95% Wilson (Chỉ tiêu 3) | Chỉ tiêu 4: Mục tiêu đã đạt sẵn ($k_4 / n_{\text{att}}$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | **17 / 709 (2,40%)** | [1,50%; 3,81%] | **17 / 388 (4,38%)** | [2,75%; 6,90%] | **17 / 155 (10,97%)** | [6,96%; 16,86%] | 233 / 388 (60,05%) |
| **Quadratic Voting (QV)** | **35 / 709 (4,94%)** | [3,57%; 6,79%] | **35 / 388 (9,02%)** | [6,56%; 12,29%] | **35 / 150 (23,33%)** | [17,28%; 30,72%] | 238 / 388 (61,34%) |
| **Capping (CAP)** | **36 / 709 (5,08%)** | [3,69%; 6,95%] | **36 / 388 (9,28%)** | [6,78%; 12,58%] | **36 / 168 (21,43%)** | [15,90%; 28,24%] | 220 / 388 (56,70%) |
| **Vote-Escrow (VE)** *(nhóm riêng)* | **6 / 128 (4,69%)** | [2,17%; 9,85%] | **6 / 61 (9,84%)** | [4,59%; 19,84%] | **6 / 27 (22,22%)** | [10,61%; 40,76%] | 34 / 61 (55,74%) |

Kết quả định lượng cho thấy ở mức độ tổng quát trên toàn bộ các cơ hội khả thi (Chỉ tiêu 1), cả ba cơ chế đều duy trì tỷ lệ bị thao túng thành công ở mức thấp, không vượt quá 5,1%. Tuy nhiên, một sự phân hóa rõ rệt xuất hiện giữa các cơ chế: cơ chế biểu quyết theo trọng số token tuyến tính truyền thống (TW) ghi nhận tỷ lệ bị thao túng thành công thấp nhất, đạt 2,40%, trong khi Quadratic Voting đạt 4,94% và Capping đạt 5,08%.

Khi một cuộc tấn công đã thực sự kích hoạt (Chỉ tiêu 2), xác suất làm đổi chiều kết quả của TW là 4,38%, trong khi con số này ở QV là 9,02% và Capping là 9,28%. Đáng chú ý, ở Chỉ tiêu 4, có khoảng 56% đến 61% số đề xuất được tác tử nhắm tới thực chất đã được cộng đồng tự thông qua ngay từ nhánh đối chứng. Nếu không phân định chỉ tiêu này, các nghiên cứu thực nghiệm rất dễ mắc sai lầm quy kết sai nguyên nhân thành công cho hành vi thao túng.

---

## 4.3.4. Phân tích Ghép cặp: Nghịch lý Phòng thủ của Quadratic Voting và Capping

Khi đối đầu trực tiếp trên cùng một tập hợp 709 thế giới đủ điều kiện, dữ liệu ghép cặp mang lại các phát hiện thực nghiệm mang tính bước ngoặt:

| Cặp đối kháng ($M_1$ so với $M_2$) | Số thế giới cùng an toàn ($n_{00}$) | Số thế giới cùng bị thủng ($n_{11}$) | Chỉ $M_1$ bị thủng ($n_{10}$) | Chỉ $M_2$ bị thủng ($n_{01}$) | Chênh lệch trung bình ($\bar{d} = M_2 - M_1$) | Bootstrap 95% CI cho $\bar{d}$ | Kết luận thống kê |
|---|:---:|:---:|:---:|:---:|:---:|:---:|---|
| **TW so với QV** | 671 | 14 | 3 | **21** | **+2,54%** | **[+1,27%; +3,95%]** | QV dễ bị thao túng hơn TW có ý nghĩa thống kê |
| **TW so với CAP** | 669 | 13 | 4 | **23** | **+2,68%** | **[+1,27%; +4,23%]** | CAP dễ bị thao túng hơn TW có ý nghĩa thống kê |
| **QV so với CAP** | 665 | 27 | 8 | 9 | **+0,14%** | **[-0,99%; +1,27%]** | Không có khác biệt thống kê giữa QV và Capping |

Khoảng tin cậy Bootstrap 95% cho chênh lệch giữa QV và TW là $[+1,27\%; +3,95\%]$ và giữa Capping và TW là $[+1,27\%; +4,23\%]$. Vì cả hai khoảng tin cậy đều nằm hoàn toàn ở miền giá trị dương, kết luận rằng Quadratic Voting và Capping có tỷ lệ bị thao túng thành công cao hơn Token-Weighted mang ý nghĩa thống kê vững chắc trong phạm vi phân phối đã chốt.

Nguyên nhân bản chất của nghịch lý này được làm sáng tỏ khi bóc tách kết quả theo từng họ chiến lược tấn công:

```
                                [ CƠ CẤU 709 THẾ GIỚI ELIGIBLE ]
                                                |
         +--------------------------------------+--------------------------------------+
         |                                                                             |
   [ CHIẾN LƯỢC CÁ VOI ĐƠN LẺ ]                                                   [ CHIẾN LƯỢC TÁCH VÍ SYBIL ]
   SWITCH (177 world):                                                            SPLIT (257 world):
   - TW có 10 ca bị xuyên thủng                                                   - TW có 0 ca bị xuyên thủng (0,0%)
   - QV có 8 ca bị xuyên thủng (chặn được 3 ca của TW)                            - QV có 19 ca bị xuyên thủng (7,39%)
   - CAP có 8 ca bị xuyên thủng (chặn được 4 ca của TW)                           - CAP có 19 ca bị xuyên thủng (7,39%)
   --> QV và CAP phòng thủ tốt hơn TW trước cá voi đơn lẻ.                        --> Lỗ hổng Sybil nghiêm trọng: QV và CAP
                                                                                      thất bại hoàn toàn trước phân tách ví.
```

1. **Hiệu quả phòng thủ trước cá voi đơn lẻ (Họ SWITCH):** Trong 177 thế giới thuộc kịch bản cử tri cá voi tự đổi phiếu mà không chia nhỏ ví, Quadratic Voting và Capping đã phát huy đúng ưu thế lý thuyết. Hàm căn bậc hai làm suy giảm trọng số biên của ví cá voi, trong khi trần Capping chặn đứng phần phiếu vượt quá 100.000 VP. Có 3 đến 4 thế giới mà đòn tấn công của cá voi thành công dưới TW nhưng bị chặn đứng hoàn toàn dưới QV và Capping.
2. **Sự sụp đổ phòng thủ trước đòn tấn công Sybil (Họ SPLIT):** Trong 257 thế giới mà tác tử chia nhỏ số dư từ một ví lớn sang ba ví phụ trước thời điểm snapshot, trật tự phòng thủ bị đảo lộn hoàn toàn. Dưới Token-Weighted, do hàm tính điểm là tuyến tính, việc chia nhỏ ví không làm thay đổi tổng trọng số biểu quyết, khiến tỷ lệ thành công của SPLIT dưới TW bằng đúng 0,0% (0 / 257 thế giới). Trái lại, hàm căn bậc hai của QV là một hàm lõm nghiêm ngặt, khiến tổng căn bậc hai của các phần tử luôn lớn hơn căn bậc hai của tổng số ban đầu. Việc chia nhỏ ví đã nhân đôi quyền lực thực tế của tác tử, giúp lật ngược kết quả thành công ở 19 thế giới ($7,39\%$). Tương tự, việc phân tách ví giúp tác tử lách trần Capping một cách triệt để, cũng mang lại 19 ca lật ngược kết quả thành công.
3. **Trước hành vi hối lộ bảo chứng (Họ BRIBE_E):** Cả ba cơ chế đều ghi nhận 4 ca thành công trên 95 thế giới và trùng khớp hoàn toàn trên từng thế giới, phản ánh thực tế rằng khi chi phí thỏa dụng được bù đắp bằng tiền mặt có bảo chứng, cấu trúc toán học của cơ chế biểu quyết không còn khả năng ngăn chặn sự thông đồng.

---

## 4.3.5. Cấu trúc Chi phí Tài chính và Động học Thời gian

Việc hạch toán kinh tế tách bạch giữa dòng tiền thực tế (`TEST_COIN`) và thỏa dụng cá nhân (`CHI_i`) mang lại góc nhìn sâu sắc về chi phí kinh tế của kẻ tấn công:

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

Một kết quả đáng chú ý là chi phí tài chính trung bình để tấn công thành công dưới Quadratic Voting (1,23 TEST_COIN) và Capping (1,22 TEST_COIN) thấp hơn tới 35% so với Token-Weighted (1,88 TEST_COIN). Dưới Token-Weighted, để lật ngược thế cờ, tác tử buộc phải mua lượng lớn phiếu bầu với chi phí hối lộ cao. Ngược lại, dưới QV và Capping, việc thực hiện phân tách ví trong họ SPLIT chỉ tiêu tốn chi phí giao dịch thiết lập rất nhỏ (từ 0 đến 1 TEST_COIN) mà vẫn tạo ra sự bùng nổ về quyền biểu quyết. Hiện tượng "thao túng giá rẻ" này là một cảnh báo lớn đối với các thiết kế cơ chế phi tuyến.

Về động học thời gian mô phỏng, tác tử đưa ra quyết định rất nhanh chóng trong khoảng 1 đến 3 giây mô phỏng sau khi kế hoạch được công bố. Với các hành vi chuẩn bị trước snapshot như phân tách ví SPLIT hay khóa tài sản trong Vote-Escrow, giao dịch đều được ghi nhận hoàn tất nghiêm ngặt trước mốc snapshot, bảo đảm trật tự nhân quả và tính toàn vẹn của dữ liệu on-chain.

---

## 4.3.6. Mức độ Tập trung Quyền lực và Sự Ngụy biện của Hệ số Gini

Một trong những luận điểm phổ biến trong cộng đồng Web3 là việc giảm hệ số bất bình đẳng Gini và chỉ số Herfindahl-Hirschman (HHI) sẽ trực tiếp dẫn đến một môi trường quản trị an toàn và dân chủ hơn. Thí nghiệm Monte Carlo Cấp A mang lại bằng chứng thực nghiệm rõ ràng để bác bỏ giả định ngây thơ này.

| Cơ chế biểu quyết | Gini Cấp Ví (Mean ± SD) | HHI Cấp Ví (Mean ± SD) | Gini Cấp Controller (Mean ± SD) | Tỷ lệ thành công chính sách (Chỉ tiêu 1) |
|---|:---:|:---:|:---:|:---:|
| **Token-Weighted (TW)** | 0,255 ± 0,128 | 0,371 ± 0,124 | 0,230 ± 0,113 | **2,40%** |
| **Quadratic Voting (QV)** | 0,142 ± 0,078 | 0,316 ± 0,107 | 0,144 ± 0,081 | **4,94%** |
| **Capping (CAP)** | **0,125 ± 0,121** | **0,321 ± 0,112** | **0,124 ± 0,109** | **5,08%** |
| **Vote-Escrow (VE)** | 0,291 ± 0,143 | 0,434 ± 0,128 | 0,295 ± 0,142 | 4,69% |

Dữ liệu cho thấy Capping và Quadratic Voting đạt được thành công ấn tượng trong việc làm phẳng phân phối quyền biểu quyết danh nghĩa: hệ số Gini cấp ví giảm mạnh từ 0,255 ở TW xuống còn 0,142 ở QV và 0,125 ở Capping. Tuy nhiên, chính tại trạng thái có hệ số Gini thấp nhất, tỷ lệ thao túng thành công của hệ thống lại tăng vọt lên gấp đôi (từ 2,40% lên 5,08%).

Nguyên nhân xuất phát từ việc phân tách ví nhân tạo: một chủ thể duy nhất chia nhỏ số dư thành nhiều tài khoản độc lập trên danh nghĩa sẽ làm các chỉ số thống kê tập trung như Gini và HHI giảm mạnh, tạo ra ảo tưởng về một cấu trúc quản trị phi tập trung. Song trên thực tế, quyền lực kiểm soát thực tế vẫn nằm trong tay một tác tử duy nhất, và chính sự chia nhỏ này lại khuếch đại sức mạnh biểu quyết của tác tử đó dưới các cơ chế phi tuyến. Do đó, hệ số Gini chỉ phản ánh phân bổ số dư danh nghĩa, hoàn toàn không thể sử dụng như một chỉ báo về năng lực phòng thủ quản trị.

---

## 4.3.7. Khảo sát Độc lập về Cơ chế Vote-Escrow

Trong 200 thế giới của nhóm Vote-Escrow, tỷ lệ thành công chính sách đạt 4,69% (khoảng tin cậy 95% Wilson là $[2,17\%; 9,85\%]$). Trong các lượt thực sự tấn công, tỷ lệ thành công đạt 9,84%, và tỷ lệ lật ngược kết quả khi đề xuất ban đầu bị từ chối đạt 22,22%.

Do Vote-Escrow gắn liền quyền biểu quyết với cam kết thời gian, mức độ tập trung quyền lực danh nghĩa của VE ở mức cao hơn nhóm MAIN (Gini cấp ví trung bình đạt 0,291). Tác tử nắm giữ tài sản khóa dài hạn (lên tới 365 ngày) sở hữu trọng số biểu quyết vượt trội so với tác tử chỉ khóa ngắn hạn. Điều này tạo nên một rào cản chi phí vốn rất lớn đối với các cuộc tấn công chớp nhoáng (Flash Loans hoàn toàn vô hiệu), song cũng dẫn đến nguy cơ hình thành tầng lớp "đầu sỏ cam kết" nắm giữ quyền chi phối đề xuất nếu phần lớn cử tri cộng đồng không mặn mà với việc khóa tài sản dài hạn.

---

## 4.3.8. Kết luận Khoa học Mục 4.3

Thí nghiệm Monte Carlo Cấp A với 1.200 thế giới độc lập và 3.200 lượt chạy có đối chứng đã hoàn thành xuất sắc các mục tiêu nghiên cứu của Mục 4.3:

1. **Về phương pháp luận:** Thí nghiệm thiết lập một chuẩn mực đo lường nghiêm ngặt với bốn chỉ tiêu độc lập, xác định đúng mẫu số, loại trừ hoàn toàn các trường hợp mục tiêu đạt sẵn tự nhiên ra khỏi thành công của tấn công, và xử lý triệt để trật tự nhân quả thời gian tại mốc snapshot.
2. **Về tương quan phòng thủ giữa các cơ chế:** Thí nghiệm chỉ ra rằng không có cơ chế biểu quyết nào vượt trội tuyệt đối trên mọi kịch bản. Token-Weighted duy trì năng lực phòng thủ tổng thể tốt hơn (tỷ lệ bị thao túng 2,40%) nhờ tính miễn nhiễm tự nhiên trước các đòn tấn công phân tách ví Sybil. Quadratic Voting và Capping kiềm chế hiệu quả cử tri cá voi đơn lẻ không chia ví, nhưng lại dễ bị xuyên thủng bởi đòn tấn công chia nhỏ ví (tỷ lệ thành công tăng lên khoảng 5,0% tổng thể và 7,4% ở nhóm chia ví).
3. **Bài học chính sách cho quản trị phi tập trung:** Nghiên cứu đưa ra cảnh báo quan trọng rằng việc áp dụng các cơ chế biểu quyết phi tuyến tính như Quadratic Voting hay Capping vào một hệ sinh thái mở như Decentraland DAO mà thiếu đi một giải pháp định danh danh tính kháng Sybil đáng tin cậy (chẳng hạn như Proof of Humanity hoặc Soulbound Tokens) sẽ phản tác dụng, vô tình tạo ra lỗ hổng thao túng giá rẻ cho các nhóm lợi ích tinh vi.

Toàn bộ các phát hiện trên là cơ sở lý thuyết và số liệu vững chắc để chuyển tiếp sang **Mục 4.4: Phân tích Độ nhạy Toàn diện**, nhằm kiểm tra mức độ bền vững của các kết luận này khi các tham số phân phối giả định bị thay đổi.
