# 3.1.1. Không gian tác tử

Ngày đặc tả: 17/11/2026. Trạng thái: đề xuất khoa học, chưa phải mô hình hành vi được kiểm chứng. Các hành động dưới đây là hợp đồng đặc tả, chưa có chương trình mô phỏng.

## 1. Mục đích và căn cứ

Sử dụng đúng câu hỏi nghiên cứu do nhóm cung cấp:

> RQ2: Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?
>
> RQ3: Hệ quả động lực học (dynamics) của các cuộc tấn công thao túng khi mô phỏng trên quy mô lớn là gì?
>
> RQ4: Hiệu năng của các cơ chế phòng thủ trong việc giảm thiểu rủi ro thao túng trên không gian ABM ra sao?

Mục 3.1.1 cung cấp đơn vị quyết định, trạng thái, thông tin, tập hành động và tiêu chí lợi ích. RQ2 được phục vụ trực tiếp bằng lợi ích tăng thêm so với không tấn công. RQ3 cần trạng thái có thời gian và phản hồi giữa các quyết định. RQ4 cần tách đặc điểm tác tử khỏi quy tắc của cơ chế để có thể so sánh sau này. Chưa kết luận về động lực học hoặc hiệu năng phòng thủ.

Nguồn cục bộ đã đọc: ba tài liệu thiết kế/kết quả/đầu vào của Baseline; toàn bộ 2.852 dòng BASELINE_VALIDATION; sáu CSV trong baseline/abm_inputs; mã nguồn và kiểm thử Baseline; hai báo cáo kiểm tra, bổ sung dữ liệu trước đó. Baseline xử lý 177.729 phiếu, khớp Snapshot trong dung sai, nhưng Governance chỉ khớp 1.276/1.667 trường hợp B. Đây là bằng chứng cho lõi kiểm phiếu có phạm vi, không phải kiểm định hành vi.

Phân biệt hai cách dùng:

* **Phát lại quan sát:** giữ VP, lựa chọn và thời điểm thực tế của ví để kiểm tra lõi biểu quyết. Không suy ra động cơ.
* **Hành vi giả định:** thay quyết định bằng quy tắc ở mục 6. Những giá trị không quan sát phải có nguồn hoặc được khai báo là giả định. Không tự điền vào các CSV.

## 2. Đơn vị, thực thể và vai trò tối thiểu

Ký hiệu i là một đơn vị quyết định mô hình, j là đề xuất, t là thời gian UTC. Khi gắn dữ liệu, mã i là địa chỉ ví chữ thường. Một ví không mặc nhiên tương ứng một con người; nhiều ví cùng chủ hoặc một ví do tổ chức quản lý chưa được nhận diện.

Giữ một lớp tác tử biểu quyết với hai chế độ mục tiêu: cơ sở và thao túng giả định. VP lớn là thuộc tính của lớp này. Giám sát mặc định là một quy trình của môi trường; chỉ cần tác tử giám sát riêng khi câu hỏi sau này đòi hỏi quyết định giám sát có chi phí và nguồn lực hữu hạn.

| Thành phần | Quyết định giữ | Lý do đối với RQ |
|---|---|---|
| Tác tử biểu quyết cơ sở | Giữ | Là đối chứng cho lợi ích và hành vi; cần cho cả ba RQ |
| Tác tử có VP lớn | Không tạo lớp riêng | Có thể có cùng mục tiêu với ví khác; chỉ khác nguồn lực và mức ảnh hưởng |
| Vai trò có động cơ thao túng | Giữ như nhãn kịch bản chưa gán ví thật | Cần trực tiếp cho RQ2 và làm đầu vào động lực cho RQ3, RQ4 |
| Tác tử giám sát tự chủ | Không bắt buộc ở mô hình tối thiểu | RQ4 trước hết cần giao diện cơ chế; không phải mọi phòng thủ đều cần người giám sát |
| Sàn, bên cho vay, người môi giới, tác tử Sybil | Chưa tạo | Chưa cần cho 3.1.1; dữ liệu không đủ nhận diện hoặc hiệu chỉnh |

Không có quy tắc suy nhãn thao túng từ VP lớn, lựa chọn thiểu số, delegated VP, thắng sát nút hoặc status mismatch. Một tác tử giả định có mục tiêu thao túng cũng có thể chọn không tấn công. Ranh giới thao túng phải do thiết kế nghiên cứu xác định theo hành động và mục tiêu, không theo mức độ không đồng ý với đa số.

### 2.1. Tác tử biểu quyết cơ sở

* Vai trò: thể hiện ưu tiên đối với phương án quản trị bằng hành động được cơ chế cho phép.
* Mục tiêu: đạt trạng thái quản trị mong muốn với chi phí tham gia và rủi ro phù hợp.
* Trạng thái: mã ví, VP tại snapshot của j, lựa chọn đang có hoặc chưa có phiếu, thông tin đã nhận, mức đánh giá lợi ích và chi phí nếu đã đặc tả.
* Nguồn lực: VP quan sát của phiếu chỉ dùng trong replay; tài sản, ngân sách và VP tối đa có thể sử dụng chưa được biết cho toàn bộ quần thể.
* Thông tin: nội dung và cấu hình proposal nếu công khai tại t; thông tin riêng của mình; tín hiệu đã nhận trước t theo chế độ thông tin công bố.
* Hành động: chưa tham gia, chờ, bỏ một choice hợp lệ; thay phiếu chỉ khi xác minh đúng quyền và cách scoring. Không tham gia khác với bỏ choice abstain.
* Quyết định: so lợi ích tăng thêm của hành động với phương án giữ nguyên. Chi tiết quy tắc hữu trí có giới hạn ở mục 6.
* Tương tác: các phiếu cùng tạo tổng option; truyền thông và ủy quyền chỉ có khi được đặc tả, không tự sinh mạng quan hệ.

### 2.2. Tác tử có VP lớn

Vai trò, mục tiêu và thông tin như tác tử cơ sở. Nguồn lực biểu quyết lớn hơn có thể làm một hành động thay đổi tổng phiếu nhiều hơn, nhưng không chứng minh xác suất quyết định kết quả hoặc động cơ đặc biệt.

Trạng thái bổ sung chỉ là w_ij và cờ mô tả H_ij. Nếu cần phân nhóm trước quyết định, định nghĩa H_ij = 1[w_ij ≥ h] với h là ngưỡng VP cố định từ development hoặc ngưỡng lý thuyết có lý do công bố trước. Chưa chọn h trong nhiệm vụ này. Quantile VP hiện có là theo phiếu tham gia gộp, không phải ngưỡng tài sản của con người. Không dùng top-k, tỷ phần hoặc Gini cuối proposal để gán loại tác tử biết trước. Phân nhóm sau đóng được phép cho mô tả, phải ghi thời điểm.

### 2.3. Vai trò có động cơ thao túng giả định

* Vai trò: tìm hành động làm tăng lợi ích riêng bằng cách tác động quá trình biểu quyết theo mục tiêu kịch bản.
* Mục tiêu: tối đa hóa hoặc tìm mức tăng lợi ích chấp nhận được so với cùng tác tử khi không sử dụng hành vi thao túng.
* Trạng thái bổ sung: outcome mục tiêu, ngân sách khả dụng chưa định giá, quyền điều khiển các đơn vị trong kịch bản nếu có, tập hành động thao túng đã được cho phép và niềm tin chủ quan.
* Nguồn lực: không đồng nhất ngân sách tiền, VP sẵn có, VP có thể huy động và VP đã bỏ. Không tự nhận quyền kiểm soát ví ngoài bằng chứng.
* Thông tin: cùng quy tắc thời gian với tác tử cơ sở. Thông tin ưu thế chỉ xuất hiện nếu được khai báo thành giả định riêng.
* Hành động: chọn không tấn công; yêu cầu đánh giá một hành động thao túng trừu tượng được mô tả ở mục sau; bỏ phiếu hợp lệ. Mục này chưa xây cách mua, vay, hối lộ hoặc chia ví.
* Quyết định: chỉ xét hành động khả thi và có lợi ích tăng thêm đủ vượt ngưỡng chủ quan; chưa biết lợi ích hoặc chi phí thì ghi chưa xác định, không tự kết luận tấn công có lãi.
* Tương tác: phụ thuộc phản ứng của tác tử khác và quy tắc cơ chế; chưa giả định mọi ví khác chấp nhận hợp tác hoặc giữ nguyên phiếu.

Nếu sau này mô hình hóa một bên điều phối nhiều ví, cần thực thể chủ thể giả định riêng liên kết với ví bằng quan hệ có nguồn hoặc nhãn tổng hợp. Không cộng cùng một ngân sách cho từng ví và không tạo cụm ví thật bằng suy đoán.

### 2.4. Giám sát và môi trường

Môi trường giữ thời gian, proposal, strategy/snapshot, tập choice, rule ứng viên, trạng thái phiếu và giao diện thực thi. Hàm kiểm phiếu là quy tắc, không phải tác tử hữu trí có sở thích. Giám sát mặc định chỉ chuyển các sự kiện quan sát được vào tín hiệu; không tự phát hiện ý định riêng tư và không có quyền thay outcome.

Nếu cần tác tử giám sát tự chủ ở nghiên cứu sau:

| Thuộc tính | Đặc tả có điều kiện |
|---|---|
| Vai trò và mục tiêu | Thu thập/đánh giá tín hiệu nhằm giảm tổn thất quản trị, cân bằng chi phí kiểm tra và can thiệp |
| Trạng thái, nguồn lực | Thông tin được nhận, năng lực kiểm tra, ngân sách, độ trễ và thẩm quyền có nguồn; đều chưa định giá |
| Hành động | Theo dõi, kiểm tra, báo cáo hoặc yêu cầu can thiệp theo quyền đã xác minh; không mặc nhiên phủ quyết |
| Điều kiện quyết định | So phần tổn thất kỳ vọng tránh được với chi phí và rủi ro báo sai |
| Tương tác | Gửi tín hiệu cho tác tử/môi trường; quyết định thực thi vẫn thuộc quy trình được đặc tả |

Mục 3.1.1 chỉ giữ giao diện này. Không thêm cơ chế phát hiện, lịch kiểm tra hoặc khả năng hủy vào Baseline hiện có.

## 3. Trạng thái và tính khả thi

Trạng thái mô hình:

$$
s_{ij}(t)=(w_{ij},c_{ij}(t),I_{ij}(t),\theta_{ij},b_i(t),r_{ij}).
$$

w là VP có hiệu lực tại snapshot; c là choice hiện hành hoặc chưa có phiếu; I là thông tin được phép biết; θ là tham số đánh giá lợi ích/niềm tin chưa quan sát; b là ngân sách tiền nếu mô hình sau cần; r là vai trò kịch bản. Thiếu θ hoặc b là thiếu đầu vào, không phải bằng 0.

Mỗi hành động a có mặt nạ khả thi F_ij(a,t). Giá trị gồm hợp lệ, không hợp lệ hoặc chưa xác minh. Chỉ trạng thái hợp lệ mới được đưa vào so sánh lợi ích có thể thực thi. Tập khả thi phải đồng thời thỏa thời gian, choice, quyền ký/điều khiển, quyền scoring, ràng buộc nguồn lực và quyền cơ chế. Chưa đủ bằng chứng không đồng nghĩa hành động bị cấm trong thực tế; chỉ không được mô hình khẳng định khả thi.

Đối với replay, w lấy từ phiếu quan sát, gồm delegated VP. Không cộng component ủy quyền thêm lần nữa. Đối với hành vi giả định, w của ví không bỏ phiếu và VP tối đa của ví đã bỏ chưa được suy từ dữ liệu.

Huy động tài sản sau block snapshot không tự làm tăng w của proposal hiện tại. Δw chỉ được chấp nhận nếu kênh, thời điểm, trạng thái từng chuỗi và strategy cho phép. Khi snapshot cố định và không có quyền thay đổi VP đã xác minh, hành động tăng VP của cuộc bỏ phiếu hiện tại không được kích hoạt. Đây không phải kết luận chung về mọi loại ủy quyền hoặc mọi phiên bản scoring.

## 4. Thông tin và thời gian

Phân biệt thời điểm hiệu lực của sự kiện với thời điểm tác tử có thể nhận nó. Dữ liệu được tải năm 2026 không tự chứng minh một biến đã công khai cho tác tử năm 2021.

I_ij(t) chỉ chứa dữ liệu proposal được công bố trước t, thông tin riêng được giả định minh bạch, và tín hiệu có thời điểm nhận nhỏ hơn t. Không chứa nhãn cuối, lựa chọn tương lai, tập ví sẽ tham gia, tổng VP cuối, Gini cuối hoặc trạng thái thực thi chưa xảy ra.

Phiếu đang công khai chỉ được xem là tín hiệu nếu nguồn và thời điểm công khai đã được xác minh hoặc được ghi là giả định. Retained votes thiếu toàn bộ lịch sử thay phiếu, nên không dùng chúng để khẳng định đã tái dựng chính xác bảng điểm tạm thời lịch sử. Số phiếu quá khứ trong CSV chỉ là lịch sử bản còn lưu.

Thời gian là giây UTC theo cửa sổ start/end. Sự kiện cùng giây được xử lý theo lô: mọi tác tử dùng trạng thái trước lô; chỉ cập nhật chung sau khi quyết định của lô được chốt. Không dùng thứ tự dòng CSV làm lợi thế thông tin. Nếu sau này cần thứ tự trong giây, phải có bằng chứng chi tiết hơn.

## 5. Lựa chọn và cơ chế

Gọi K_j là tập choice đúng theo metadata; chỉ số bắt đầu từ 1. Abstain và invalid chỉ tồn tại khi có trong K_j. Không tham gia là trạng thái ngoài K_j. FINISHED của Governance không phải một choice hoặc bằng chứng thực thi.

Lõi môi trường tiếp tục dùng govern của Baseline với candidate rule, threshold và phép chiếu nhãn đúng phiên bản. Khi thay phiếu được phép, xóa đóng góp phiếu hiện hành trước khi thêm phiên bản mới; không tích lũy nhiều phiếu của cùng ví. Chưa có mô hình thay phiếu lịch sử đầy đủ.

Trong thiết kế tương lai, ký hiệu m là nhãn cơ chế. Nó thay tập hành động hợp lệ hoặc ánh xạ trọng số/outcome theo đặc tả riêng. Mục này chưa gán công thức phòng thủ. Khi so cơ chế, ưu tiên so trên cùng trạng thái, sở thích và nguồn lực ban đầu; cho phép phản ứng hành vi thay đổi vì động cơ thay đổi, không chỉ giữ phiếu cố định. Đây là điều kiện phục vụ RQ4, chưa phải thiết kế thí nghiệm.

## 6. Quy tắc hành vi tối thiểu

Mô hình đề xuất là **hữu trí có giới hạn theo tập hành động cân nhắc**, không giả định biết mọi chiến lược hoặc xác suất thật.

Gọi A^consider_ij(t) là tập hữu hạn hành động tác tử cân nhắc, luôn chứa phương án cơ sở a0. Tập này là đầu vào thiết kế chưa được nhận diện từ phiếu. Với hành động có thông tin đủ, tính ΔU kỳ vọng chủ quan theo tài liệu UTILITY_MODEL. Tác tử chọn hành động có ΔU lớn nhất trong tập cân nhắc nếu giá trị đó lớn hơn ε_i ≥ 0. Nếu hòa hoặc không vượt ε_i, giữ a0; nếu nhiều hành động cùng đạt mức tốt nhất vượt ngưỡng, ưu tiên giữ choice hiện hành, rồi thứ tự choice metadata. Thứ tự thao tác ngoài vote phải được công bố trước, không chọn theo outcome chính thức.

ε là mức cải thiện tối thiểu cảm nhận được, cùng đơn vị lợi ích. Nó là giả định hành vi, không phải khoản chi phí hạch toán thêm vào C. Quy tắc này tối ưu trong tập hạn chế, không phải chứng cứ tất cả tác tử thực tế tối ưu tuyệt đối.

| Quyết định | So sánh và đầu vào | Khi thiếu thông tin |
|---|---|---|
| Tham gia | Vote/chờ so với chưa có phiếu; VP hợp lệ, K_j, lợi ích và chi phí chủ quan, thời gian | Không suy turnout từ retained voters; ghi quyết định chưa xác định hoặc giữ sự kiện trong chế độ replay |
| Choice | Các k trong K_j so với choice hiện hành/chưa vote; đánh giá trạng thái cuối và phần lợi ích tăng thêm | Không suy toàn bộ sở thích từ choice đã quan sát; chưa có utility thì không sinh choice giả |
| Huy động VP | Chỉ hành động F hợp lệ; so ΔU có tính chi phí và Δw được strategy công nhận | Không biết quyền/scoring/giá thì chưa khả thi để tính; không lấy VP × giá MANA |
| Thao túng | Hành động đã đặc tả ở mục sau so với a0 không tấn công trong cùng bối cảnh | Không đặt xác suất thành công/hợp tác; ghi chưa xác định |
| Vòng tiếp theo | Cập nhật sự kiện đã nhận, choice hiện hành, ngân sách đã hạch toán và đánh giá hành động | Không có mô hình học xác suất được kiểm định; không tự điều chỉnh niềm tin theo nhãn tương lai |

Không chọn không tham gia một cách tự động chỉ vì thiếu utility: đó là quyết định chưa được mô hình xác định. Nếu chương trình sau cần đầu ra, phải dừng lượt đánh giá hoặc sử dụng một chế độ giả định được khai báo riêng. Replay có thể phát lại phiếu thật nhưng không được gọi là dự báo hành vi.

Quy tắc cập nhật tối thiểu là tích lũy thông tin hợp lệ và tính lại lợi ích với cùng tham số θ. Không có tốc độ học số mặc định. Chỉ khi có mô hình niềm tin riêng mới cập nhật xác suất; quan sát tally mới không tự xác định xác suất thực thi hay bị chế tài. Đây là nơi nối động lực cho RQ3 mà không mô phỏng trong nhiệm vụ này.

## 7. Phạm vi quần thể và điều kiện chuyển tiếp

agents.csv chứa 5.921 ví đã xuất hiện trong C, không phải tổng thể tác tử biết trước. C gồm 1.006 proposal/60.804 phiếu, chọn theo outcome. Chỉ dùng để phát lại/phân tích trường hợp có điều kiện. Không đánh giá độc lập quyết định tham gia hoặc hành vi bằng cách chọn sẵn C.

Các lượng mô tả hiện được ước lượng từ B-development gồm 487 proposal/15.216 phiếu. Nếu xây mô hình hành vi sau, cần mẫu phát triển theo tiêu chí không dùng outcome và phạm vi loại đề xuất công bố trước; không lấy các quantile này làm mô hình hoàn chỉnh. Năm 2022 là validation; từ 2023 trong bộ lịch sử là final hồi cứu. Bộ recent chưa có rule Governance lịch sử phù hợp.

Đủ để chuyển sang đặc tả 3.1.2 với các đầu vào còn thiếu được giữ mở. Chưa đủ để chạy ABM hành vi hiệu chỉnh thực nghiệm. Xem VARIABLES, UTILITY_MODEL và REVIEW cùng thư mục.

## Tài liệu phương pháp

Cách tách thực thể, trạng thái, lịch cập nhật và đầu vào tham khảo định hướng mô tả minh bạch của [Grimm và cộng sự, 2020, ODD](https://www.jasss.org/23/2/7.html). Đây là định hướng trình bày, không phải chứng nhận mô hình đã hoàn thành một hồ sơ ODD hay đã kiểm chứng thực nghiệm.
