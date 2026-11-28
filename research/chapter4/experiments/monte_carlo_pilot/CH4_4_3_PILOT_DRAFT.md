# 4.3. Hoàn thiện mô hình và chạy thử Monte Carlo theo giả định

Sau bước đặc tả mô hình tấn công, nghiên cứu thực hiện một pilot có giới hạn nhằm kiểm tra khả năng tạo thế giới tổng hợp, thực thi hành động, hạch toán và so sánh kết quả. Pilot thuộc Cấp A, sử dụng các phân phối giả định được công bố; chưa phải mô hình hiệu chỉnh theo hành vi Decentraland. Mục tiêu không phải lựa chọn cơ chế phòng thủ tốt nhất hoặc ước lượng xác suất tấn công thực tế.

Trước khi chạy, hai hợp đồng kết quả được sửa trong phiên bản riêng ATTACK_MODEL_PILOT_V2. Trường success chỉ có True hoặc False khi một lượt thực sự được tiến hành và outcome đã rõ. Nếu attacker không thực hiện, success là null; trường policy_success mới ghi False cho trường hợp khả thi nhưng tự chọn không làm. Nhờ đó người từ chối không bị cộng vào failed attempts, đồng thời vẫn có mặt trong mẫu số đánh giá chính sách. Định nghĩa thành công giữ nguyên: outcome có hành động đạt target được xác định trước và khác outcome không hành động trong cùng cơ chế.

Thời gian cũng được tách thành thời gian đến quyết định, hoàn tất hành động và đánh giá cuối. Các fixture SPLIT có quyết định sau một giây nhưng phân bổ hoàn tất sau hai giây. SWITCH và MOBILIZE hoàn tất theo sự kiện commit hoặc kết thúc response batch. BRIBE_E hoàn tất khi việc kiểm phiếu, chi tiền và hoàn phần dư kết thúc; mốc bỏ phiếu trước đó được giữ riêng. Timestamp là thời gian kịch bản, không là độ trễ blockchain. Các sửa đổi không ghi đè mô hình, fixture hoặc kết quả cũ.

Một world gồm proposal, registry nguồn VP, principal và ví, ngân sách, preferences, beliefs, quyền snapshot, kế hoạch biểu quyết nền và kế hoạch tấn công. Target luôn được chốt là ACCEPTED, lựa chọn mục tiêu là Yes, trước khi sinh outcome. Nguồn VP và tiền có miền hữu hạn; các ví cùng principal dùng chung ngân sách. Hành vi vẫn theo quy tắc chênh lệch utility vượt epsilon, với quyền từ chối và kiểm tính khả thi trước commit. Không mặc định người nhận chấp nhận hối lộ hoặc attacker biết VP cận biên để thắng.

Hợp đồng phân phối được khóa trước lần chạy đầu. Nhóm chính có 100 world, mỗi world được đánh giá theo Token-Weighted, QV giới hạn và Capping với cùng nguồn lực, profile ngoại sinh và lịch. VP nền rút đều nguyên từ 10.000 tới 300.000 cho mỗi ví nền; Capping cố định 100.000 VP/ví. Các phân phối ngân sách, giá trị trạng thái, mức tiền đề nghị và thông tin đều mang nhãn SYNTHETIC_ASSUMPTION, được chọn để kiểm các nhánh chương trình, không đại diện phân bố của người đã bỏ phiếu hoặc toàn bộ eligible population.

Nhóm VE gồm riêng 20 world MANA-first với balances và lịch khóa đầy đủ. Lượng MANA được rút trước, rồi tạo lock và reference VP theo ánh xạ khai báo; không suy lượng khóa từ Total VP hỗn hợp lịch sử. Sự kiện gia hạn sau snapshot không làm tăng quyền tại mốc cũ. Vì nguồn lực và phân bố khác nhóm chính, kết quả VE không được ghép thành một cột so sánh trực tiếp với ba cơ chế còn lại.

Nguồn ngẫu nhiên được tách thành các stream VP, preferences, budgets, information, attack, ownership và locks. Seed ổn định được suy bằng SHA256 từ master seed 4302026, group, replicate, family và loại biến. Cơ chế không tham gia việc tạo seed world; mỗi cơ chế đọc một bản sao cùng world. Không rút thay các world không khả thi hoặc đổi seed sau khi xem outcome.

| Nhóm/cơ chế | World | Khả thi | Tự từ chối | Thực hiện | Thành công | Thất bại |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Token-Weighted | 100 | 68 | 31 | 37 | 4 | 33 |
| QV giới hạn | 100 | 68 | 31 | 37 | 5 | 32 |
| Capping | 100 | 68 | 31 | 37 | 6 | 31 |
| VE, nhóm riêng | 20 | 14 | 5 | 9 | 2 | 7 |

Nhóm chính có 32 world không khả thi ở mỗi cơ chế; VE có sáu. Không có input chưa sẵn sàng hoặc outcome chưa rõ trong menu đã bật, nhưng điều này không giải quyết thiếu dữ liệu hành vi thực. FLASH giữ vai trò kiểm bất biến snapshot trong test và HELD_LOAN không được đưa vào pilot vì thiếu mô hình tài trợ.

Tỷ phần thành công trên các lượt thực hiện đã biết là 4/37 cho TW, 5/37 cho QV, 6/37 cho Capping và 2/9 trong nhóm VE riêng. Trên cơ hội khả thi, các tỷ phần là 4/68, 5/68, 6/68 và 2/14. Các khoảng Wilson được báo với đúng mẫu số và chỉ diễn tả biến động Monte Carlo có điều kiện theo bộ sinh. Chúng không biến các giả định chưa quan sát thành bằng chứng thực nghiệm.

Trong 68 cặp khả thi chung, QV và TW chỉ bất đồng về thành công ở ba world: hai chỉ thành công dưới QV và một chỉ dưới TW. Capping và TW có bốn bất đồng, trong đó ba chỉ dưới Capping. Chênh lệch trung bình policy_success là +1/68 cho QV−TW và +2/68 cho Capping−TW. Đây là mô tả ghép cặp trên cỡ mẫu nhỏ, không là bằng chứng cơ chế nào phòng thủ tốt hơn. Phản ứng và tiền trả giống nhau giữa các cơ chế MAIN do beliefs ngoại sinh vẫn cố định; chưa mô phỏng thích nghi chiến lược đầy đủ.

Tổng tiền hối lộ trả là 18 TEST_COIN ở mỗi nhánh cơ chế MAIN và bảy trong nhóm VE; các lượt thất bại vẫn có thể mất tiền. Phí attacker, peak escrow và refund được giữ tách biệt. Các cost utility là giả định phẳng, chưa phải giá vốn hoặc chi phí cơ hội được hiệu chỉnh; không quy sang USD. Chỉ số Gini/HHI theo ví và theo principal được lưu đúng đại lượng, nhưng mức tập trung thấp không chứng minh giảm rủi ro chia ví hoặc phối hợp.

Pilot thực thi 120 world duy nhất với 320 dòng cơ chế, mỗi dòng có hai nhánh đối chứng. Có 100 bộ ba ghép cặp, tương đương 300 cặp world–cơ chế khi xét ba cặp so sánh. Lượt tái lập đảo thứ tự cơ chế cho tám tệp kết quả giống byte. 367 bài kiểm đạt và 1.609 tệp cũ giữ nguyên checksum. Các lượt chạy lại cùng world không được tính thành mẫu Monte Carlo độc lập mới.

Kết quả xác nhận pipeline Cấp A hoạt động trong phạm vi đã chốt. Chưa chạy hàng nghìn world, chưa phân tích độ nhạy đầy đủ và chưa đủ căn cứ cho Monte Carlo Cấp B. Trước kết luận hiệu năng phòng thủ cần dữ liệu hoặc phương pháp ước lượng về ngân sách, utility, beliefs, chủ thể nhiều ví, eligible nonvoters, chi phí huy động quyền và quyết định khóa; đồng thời phải bổ sung quy tắc phản ứng phụ thuộc cơ chế và kế hoạch suy luận thống kê tương ứng.
