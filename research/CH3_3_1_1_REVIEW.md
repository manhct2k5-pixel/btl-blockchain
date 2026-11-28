# Rà soát khoa học mục 3.1.1

Ngày rà soát: 17/11/2026. Phạm vi: đặc tả không gian tác tử, lợi ích và quyết định tối thiểu. Không lập trình hoặc chạy mô phỏng tấn công, không xây hàm chi phí 3.1.2, không thiết kế chiến lược 3.2 hoặc trình bày kết quả Chương 4.

## 1. Căn cứ câu hỏi nghiên cứu

Sử dụng đúng nguyên văn người dùng cung cấp:

> RQ2: Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?
>
> RQ3: Hệ quả động lực học (dynamics) của các cuộc tấn công thao túng khi mô phỏng trên quy mô lớn là gì?
>
> RQ4: Hiệu năng của các cơ chế phòng thủ trong việc giảm thiểu rủi ro thao túng trên không gian ABM ra sao?

| Câu hỏi | Nội dung 3.1.1 cung cấp | Chưa được trả lời trong nhiệm vụ này |
|---|---|---|
| RQ2 | Mục tiêu riêng, phương án không tấn công, ΔU, tập cân nhắc, tính khả thi và ngưỡng quyết định | Giá trị payoff, chi phí và niềm tin thực tế; không tuyên bố động cơ của ví thật |
| RQ3 | Trạng thái theo thời gian, thông tin trước quyết định, phản ứng vòng sau, cập nhật theo lô cùng giây | Không có hệ quả quy mô lớn hoặc kết quả động lực; cần hành vi/nguồn lực và thiết kế sau |
| RQ4 | Nhãn cơ chế m, giao diện quyền và tính khả thi, phân biệt thắng phiếu/thực thi, cùng sở thích và nguồn lực ban đầu khi so sánh | Chưa có công thức phòng thủ, hiệu năng hoặc mức giảm rủi ro |

Mô hình phục vụ cả ba câu hỏi ở mức cơ sở. Sự có mặt của công thức không trả lời được câu hỏi thực nghiệm hoặc mô phỏng. Tác tử hữu trí được hiểu là có đánh giá lợi ích chủ quan và lựa chọn có lý do trong tập hành động hạn chế; không bắt buộc biết thông tin hoàn hảo hoặc đạt tối ưu toàn cục.

## 2. Kết quả rà soát nội dung

| Vấn đề | Kết luận | Căn cứ và giới hạn |
|---|---|---|
| Có giữ đúng loại tác tử cần thiết? | Đạt về đặc tả | Một lớp biểu quyết, vai trò thao túng giả định; VP lớn là thuộc tính; giám sát tự chủ không bắt buộc |
| Có coi ví là người hoặc xác nhận kẻ tấn công? | Không | Không gán vai trò thực cho 5.921 ví C; quan hệ chủ thể còn thiếu |
| Utility có phù hợp RQ2? | Phù hợp có điều kiện | Dùng ΔU so với a0; chi phí, niềm tin và lợi ích riêng chưa được nhận diện |
| Công thức có đủ tổng quát? | Có ở cấp định nghĩa | (1) trong UTILITY_MODEL bao gồm trạng thái phiếu, thực thi và rủi ro; pB là trường hợp rút gọn |
| Thắng và thực thi có bị gộp? | Đã tách | p_vote nhân p_exec có điều kiện chỉ cho sự kiện cần cả hai; không dùng tỷ lệ match Baseline làm xác suất |
| Có tính trùng chi phí? | Đã quy định cách tránh | T_in/T_out, C, D có danh mục riêng; cần áp sổ hạch toán khi định giá ở 3.1.2 |
| Có đồng nhất VP với tiền? | Không | VP đi vào scoring/tính khả thi; χ là đơn vị lợi ích nhất quán |
| Có mâu thuẫn snapshot? | Không ở cấp đặc tả | Không kích hoạt tăng VP sau snapshot nếu chưa chứng minh kênh scoring cho phép |
| Có giữ rules của Baseline? | Có | Choices/ngưỡng/tie/invalid/abstain theo proposal và candidate version, không sửa theo utility |
| Có tạo xác suất/giá trị thiếu? | Không | p,q,B,C,L,ε và ngân sách chưa định giá; thiếu thông tin cho kết luận chưa xác định |
| Có dùng thông tin tương lai? | Đã đặt ràng buộc | Information set có thời điểm nhận; giữ cờ rằng retained history chưa đầy đủ |
| Có chọn C để kiểm định hành vi? | Không | C chỉ replay/phân tích có điều kiện; phát triển và kiểm định hành vi sau cần mẫu không lọc độ khớp |
| Có tạo nonvoters? | Không | Không có eligible universe; tham gia toàn DAO chưa hiệu chỉnh được |
| Có đủ chi tiết để lập trình? | Đủ hợp đồng logic, chưa đủ cấu hình thực thi | Đã định nghĩa miền, thiếu, thời gian, tie, utility và a0; chưa đủ tham số, risk set, niềm tin và nguồn lực |
| Có bằng chứng mô hình hành vi đúng thực nghiệm? | Chưa | Tests/parity trước đây chỉ kiểm Baseline; chưa có hiệu chỉnh hoặc kiểm định hành vi |

## 3. Đối chiếu dữ liệu và tính bảo toàn

Đã đọc các báo cáo kiểm tra, bổ sung, BASELINE_RESULTS, BASELINE_DESIGN, ABM_INPUT_SPEC, mã Baseline cùng kiểm thử và toàn bộ bản ghi validation/sáu CSV đầu vào. Các phép kiểm trong nhiệm vụ này là đọc, đếm và kiểm schema/các trường trống; không chạy lại thu thập, không sinh thêm phiếu, không định giá utility.

Số liệu hiện dùng theo Baseline mới nhất: 2.852 proposal/177.729 phiếu; A-final 2.850; B 1.667 với 1.276 khớp; C 1.006 với 60.804 phiếu/5.921 ví. Con số 1.264 trong báo cáo enrichment là tập đã đối soát có điều kiện theo bộ lọc cũ, không thay mẫu số B. Không dùng các kết luận “chưa xây Baseline” của báo cáo cũ như mô tả trạng thái hiện tại.

Nguồn C có 414.718 dòng component; đọc được đủ, không cộng vào Total VP lần hai. Bảng features để trống eligible/turnout ở toàn bộ 1.006 dòng, và có một trường hợp chỉ số tập trung không xác định. Giữ nguyên những giá trị thiếu này.

Baseline trước đó đạt 45 tests, parity source 1.667/1.667 và ca biên 380/380. Những kết quả này chỉ hỗ trợ lõi kiểm phiếu. Không chạy lại các tests nhằm gọi mô hình utility mới đã kiểm chứng. Không thay đổi công thức hoặc dữ liệu Baseline trong nhiệm vụ 3.1.1.

## 4. Những tham số chưa thể nhận diện

Phiếu cuối cho thấy một hành động đã xảy ra, nhưng nhiều bộ sở thích, chi phí, mức thông tin và động cơ khác nhau có thể dẫn đến hành động giống nhau. Vì vậy không thể suy duy nhất B, C, q hoặc mức sẵn lòng nhận chuyển giao từ choice và VP. Ngay cả biết một tác tử đã chọn a cũng chưa suy được toàn bộ tập hành động họ cân nhắc.

Quyết định không tham gia còn thiếu mẫu số đủ điều kiện. Danh sách ví C là một kết quả chọn mẫu sau quan sát, không phải quần thể trước quyết định. Delay conditional-on-voting không phải xác suất tham gia; tần suất vote trên retained records không phải thói quen của toàn DAO.

Nhãn passed_by/rejected_by hiện tại ở 382 mismatch B chỉ hỗ trợ có lớp quản trị ngoài tally. Chưa xác định thời điểm/nguyên nhân đủ để ước lượng phát hiện, chế tài hoặc hiệu lực giám sát. Chín mismatch chưa giải thích không được chuyển thành nhãn tấn công.

DEFAULT chưa có định nghĩa lưu ở một số version; deployment vẫn chưa xác minh. Các giới hạn ấy không được utility giải quyết. Nếu nghiên cứu sau chỉ xét phạm vi có bằng chứng nguồn đầy đủ hơn, phải công bố tiêu chí trước và giữ số liệu ngoài phạm vi, không lọc theo độ khớp.

## 5. Giả định có thể gây thiên lệch và hướng xử lý sau này

| Giả định/rủi ro | Có thể làm sai kết luận như thế nào? | Điều kiện cần công bố/hoàn thiện |
|---|---|---|
| Trung lập rủi ro trên thước đo χ | Có thể đánh giá sai hành động rủi ro cao | Công bố giả định; nếu cần kiểm tra dạng lợi ích khác, không tự gán hệ số |
| Tập cân nhắc hữu hạn và ε | Có thể tạo hành vi bảo thủ theo thiết kế | Chốt cách hình thành tập và nguồn ε; phân biệt với chi phí tiền |
| Quy tắc hòa theo metadata | Có thể thiên về choice đứng trước | Ghi rõ là quy tắc mô hình chưa kiểm định; xem xét quy tắc khác ở bước đánh giá sau |
| Niềm tin cố định, chỉ cập nhật thông tin | Có thể bỏ qua học hỏi/hiệu ứng xã hội | Không tuyên bố tái hiện học hành vi thực; cần dữ liệu/mô hình học nếu RQ3 đòi hỏi |
| Thiếu lịch sử thay phiếu và thời điểm công khai | Có thể dựng sai thông tin tác tử đã biết | Giữ chế độ replay riêng; chỉ dùng tín hiệu có bằng chứng thời gian hoặc giả định rõ |
| Chỉ có người đã vote và C chọn theo outcome | Có thể làm tăng độ khớp và bỏ tác tử không tham gia | Chọn mẫu phát triển không dựa độ khớp; không suy eligible universe |
| Một ví là một đơn vị độc lập | Có thể bỏ quan hệ cùng chủ và phối hợp | Nêu đây là đơn vị quan sát; không gán độc lập thống kê hoặc Sybil mặc định |
| Cố định phiếu đối thủ khi so hành động | Có thể phóng đại lợi ích và khả năng thành công | Cùng quy tắc phản ứng, cho phép phản ứng với tín hiệu thay đổi |
| Quy mọi poll thành thắng/thua binding | Có thể định nghĩa sai thành công kinh tế | Giữ outcome đa trạng thái; nêu mục tiêu lợi ích riêng cho từng loại |
| Lấy grant/giá MANA làm payoff/cost | Có thể tạo lợi nhuận giả | Chỉ dùng như dữ liệu kinh tế có giới hạn; cần liên kết tài sản, đơn vị và phần lợi ích riêng |

## 6. Kiểm tra logic trên giấy

Đây là rà soát suy luận, chưa phải kiểm thử một chương trình mới:

1. Khi a=a0, ΔU=0. Với quy tắc vượt ε≥0 nghiêm ngặt, không có động lực đổi hành động chỉ từ việc đổi tên phương án.
2. Không đổi phân phối trạng thái/chuyển giao/lợi ích biểu đạt nhưng tăng chi phí dương thì ΔU giảm; mô hình không tự khen thưởng “tấn công” vì nhãn vai trò.
3. Xác suất thực thi mục tiêu bằng 0 làm phần lợi ích chỉ xuất hiện khi thực thi bằng 0, nhưng không xóa chi phí đã bỏ ra.
4. Phát hiện không dẫn chế tài hoặc thiệt hại thì không tự phát sinh L. Không có quyền giám sát không tự có quyền hủy.
5. Cùng snapshot và không có kênh scoring hợp lệ thì mua tài sản muộn không tự tăng w của j.
6. Phát lại C khớp outcome không chứng minh utility, niềm tin hoặc turnout đúng.
7. Sự kiện cùng giây không được tác tử sau trong CSV sử dụng làm thông tin trước quyết định.
8. Thuộc tính VP lớn không tự bật vai trò thao túng; vai trò thao túng không tự buộc phải hành động.

## 7. Điều kiện chuyển tiếp

**Đủ điều kiện chuyển sang đặc tả 3.1.2 về mặt khung lý thuyết.** Đã có khái niệm tác tử, nguồn lực, phương án cơ sở, biến chi phí cần nhận từ mục sau và danh mục tránh tính trùng. Chưa đủ căn cứ gán một hàm chi phí tấn công thực tế hoặc khẳng định hành động có lãi.

Trước khi lập trình ABM hành vi, cần:

1. Chốt phạm vi quần thể: replay người đã vote hay mô hình có eligible universe. Không dùng C như tập kiểm định độc lập.
2. Chốt hành động nào thật sự khả thi theo snapshot, strategy, quyền ký và thời điểm. Giữ nguồn, cờ deployment/DEFAULT.
3. Định nghĩa thước đo χ, lợi ích mục tiêu, chân trời đánh giá và phương án a0 nhất quán; có nguồn hoặc ghi giả định.
4. Hoàn thiện 3.1.2 cho ngân sách, dòng tiền và chi phí ròng; chưa viết nội dung đó trong tài liệu này.
5. Chốt mô hình niềm tin, thông tin công khai/nhận tin, tập cân nhắc, ε và quy tắc xử lý thiếu; không cài mặc định ngầm.
6. Chốt tiêu chí kiểm định hành vi và chia thời gian, xử lý quan sát lặp; không hiệu chỉnh trên validation/final hoặc nhãn tương lai.
7. Chỉ sau các bước trên mới chuyển đặc tả thành mã với kiểm thử bất biến về đơn vị, ngân sách, thời gian và hạch toán. Chưa thực hiện trong nhiệm vụ này.

Mô hình hiện hợp lý và có thể chuyển giao ở mức đặc tả. **Chưa được kiểm chứng thực nghiệm về hành vi và chưa trả lời kết quả RQ3/RQ4.**

## Hồ sơ tham chiếu

Các tài liệu đồng hành: CH3_3_1_1_AGENT_MODEL.md, CH3_3_1_1_UTILITY_MODEL.md, CH3_3_1_1_VARIABLES.md, CH3_3_1_1_REPORT_DRAFT.md. Căn cứ dữ liệu nằm trong baseline/ và hai báo cáo kiểm tra/bổ sung.

Định hướng ghi rõ mục đích, trạng thái, quy trình và giới hạn kiểm chứng tham khảo [Grimm và cộng sự, 2020](https://www.jasss.org/23/2/7.html). Việc viện dẫn phương pháp không thay bằng chứng phù hợp thực nghiệm của mô hình này.
