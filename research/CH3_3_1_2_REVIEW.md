# Rà soát khoa học mục 3.1.2

Ngày: 18/11/2026. Đối tượng rà soát là đặc tả ngân sách, chi phí và phạm vi dữ liệu. Chưa kiểm chứng thực nghiệm một mô hình tấn công, chưa lập trình ABM và chưa giải trò chơi.

## 1. Những nội dung kế thừa

Giữ nguyên đơn vị i theo 3.1.1, j là Snapshot ID, a0 là phương án không dùng hành vi thao túng nhưng vẫn có thể vote cơ sở, b_i(t) là ngân sách, B_ij là lợi ích thành công, ε_i là ngưỡng cải thiện cảm nhận. Tập thông tin, quy tắc hữu trí có giới hạn, cờ thiếu dữ liệu và giới hạn mẫu C tiếp tục có hiệu lực.

Hàm lợi ích vẫn là kỳ vọng của v+T_in−T_out−C−D theo μ. C,T_in,T_out,D vẫn không âm. Việc bổ sung sổ danh mục và tách c_asset/g_asset làm rõ giá trị tài sản trong v, tránh buộc C âm khi tài sản tăng giá. Không sửa các tài liệu 3.1.1 hoặc dữ liệu Baseline.

## 2. Đối chiếu yêu cầu nhất quán

| Câu hỏi rà soát | Kết luận ở mức đặc tả | Điều kiện/giới hạn |
|---|---|---|
| Ngân sách có khác lợi ích B? | Có | b là tiền khả dụng, B là payoff; không đổi ký hiệu |
| Ngân sách có khác tổng tiền chi và chi phí ròng? | Có | Theo dõi O, đỉnh vốn K và C riêng |
| Ràng buộc có kiểm theo thời điểm? | Có | ℓ≥0 sau từng sự kiện, gồm trả nợ và khóa tiền; không chỉ kiểm cuối kỳ |
| Có lấy kỳ vọng tiền thu thay tiền sẵn có? | Không | Thu chỉ dùng sau khi có; kiểm theo đường diễn biến và nguồn tài trợ |
| Có tính hai lần tài trợ hoặc escrow? | Đã quy định tránh | b không gồm vay mới L; mở khóa giảm E, không thêm I; trả từ escrow giảm E và tăng O |
| Có coi toàn tiền mua là mất hẳn? | Không | P thuộc ngân sách; P−R tách vào cost/gain |
| C có âm nếu bán lãi? | Không | c_asset=[P−R]+, g_asset=[R−P]+ vào v |
| Có tính trùng với chuyển giao và D? | Đã có sổ hạch toán | T_out không thành C_bribe; cùng mất giá trong R không lặp ở D |
| Có coi VP là tiền? | Không | w và Δw thuộc scoring; λ quy đổi tiền sang utility, không quy đổi VP |
| Có kích hoạt kênh VP chưa xác minh? | Không | F có ba trạng thái; unknown không thành hợp lệ |
| Có giả định tenant nhận VP? | Không | Metadata rental-lessors yêu cầu kiểm người nắm quyền và code |
| Có dùng sổ lệnh 2026 cho lịch sử? | Không | Ảnh được giữ đúng ngày và đơn vị; không fit thanh khoản 2021–2023 |
| Có giải mã NFT/rent thành USD tùy ý? | Không | Giữ nguyên cờ đơn vị; cần token/decimals và nguồn chuyển đổi |
| Có coi chi phí dự tính là thực chi? | Không | Phân biệt dự tính theo trạng thái, báo giá và receipt thực tế |
| Có bù dữ liệu thiếu bằng 0? | Không | Giá trị thiếu dừng kết luận hoặc giữ biểu thức |
| Có dùng R tương lai như thông tin tại t? | Không | R(a,z) là biến trạng thái; trước t chỉ có niềm tin/khoảng có nguồn, chưa chọn số |

“Đạt về đặc tả” không xác nhận đã thỏa các điều kiện trên trong một chương trình; chương trình chưa được viết.

## 3. Rà soát đại số và đơn vị trên giấy

Đây là kiểm tra suy luận, không dùng dữ liệu giả như kết quả thật:

1. Với O=I=L=E=0, K=0 và ℓ=b, đúng với không có nhu cầu vốn mới. Điều này không nói utility của a0 bằng 0.
2. Nếu phải chi P trước và chỉ nhận R sau, trước thu hồi vẫn cần tiền P dù R=P. Chi phí mất ròng tài sản có thể bằng 0 nhưng nhu cầu vốn không biến mất.
3. Nếu R=0, c_asset=P; nếu R=P, cả cost/gain tài sản bằng 0; nếu R>P, cost bằng 0 và gain bằng R−P. Trong mọi trường hợp gain−cost=R−P.
4. Khoản vay giải ngân rồi trả vốn có mặt ở cả lịch tiền vào/ra. Không gọi tiền vay là lợi ích; lãi và phí mới là các khoản nguồn lực mất theo hợp đồng. Tài sản mua bằng khoản vay vẫn có dòng P/R riêng.
5. Tăng E do khóa tiền làm ℓ giảm. Mở khóa cùng khoản làm ℓ tăng trở lại mà không cần cộng I; tránh tạo tiền.
6. Khi tài sản mua mới bị mất và R đã giảm về 0, không trừ giá trị tài sản đó ở D lần nữa. Phạt độc lập nếu có được ghi riêng.
7. ∫r×vốn×du có đơn vị tiền khi r theo năm⁻¹ và du theo năm. Không nhân số giây với lãi suất năm mà thiếu chuyển đơn vị.
8. gasUsed×wei/gas cho wei; chia 10^18 cho ETH, chưa cho USD. Trùng txHash giữa proposal không tạo phí mới.
9. Các khoản money×λ cho χ, còn VP không xuất hiện như khoản cộng tiền. Chưa có λ khi utility theo điểm thì chưa tính tổng chi phí utility.
10. Nếu tất cả phần lợi ích/niềm tin giữ nguyên và chỉ tăng một chi phí chắc phải trả, ΔU không tăng. Nếu tăng b mà không đổi giá/tín dụng, tập khả thi không co lại; hai kết luận là có điều kiện, không khẳng định cho hệ nội sinh.

## 4. Phạm vi dữ liệu và chứng cứ

Đã đọc toàn bộ 10 bảng kinh tế/phụ trợ: 1.297 dòng giá MANA mới, 1.126 mức sổ lệnh, 6.866 sales, 251 rentals, 4.849 members, 1.451 quan sát delegation, 694 financial records, 1.118 grant request, 10 budget plans và 32 execution links. Đọc thêm 1.828 dòng giá MANA cũ và metadata 1.841 proposal lịch sử.

Phản hồi gốc của các nguồn giá/sales/rental/members/delegation/financials được so SHA; nguồn budget và receipt/header được kiểm qua source_log. Một số bảng dùng file tổng hợp hoặc không có cột SHA trực tiếp; không mô tả chúng như có chứng cứ riêng từng dòng nếu không có. Chi tiết và các khoảng trống nằm trong DATA_ASSESSMENT.

Metadata có strategy rental-lessors và delegation lồng nhau, nên chỉ tên nguồn VP không đủ chứng minh một kênh mua/thuê/ủy quyền mới làm tăng VP. Lõi Baseline chưa tái thực thi mọi scoring version/số dư. Production deployment và một số phụ thuộc DEFAULT vẫn chưa xác minh. Không dùng công thức kinh tế để lấp khoảng trống kỹ thuật đó.

Không chạy lại pipeline thu thập hoặc chuẩn hóa. Tra tài liệu chính thức về khái niệm [Snapshot strategies](https://github.com/snapshot-labs/snapshot-strategies) và [Aave flash loans](https://aave.com/docs/aave-v3/guides/flash-loans) không được dùng để gán mức phí, liquidity hoặc quyền lịch sử.

## 5. Các giả định ảnh hưởng kết luận

| Giả định/điểm chưa chốt | Rủi ro nếu bỏ qua | Yêu cầu trước tính số |
|---|---|---|
| Chân trời H | Giữ lợi ích nhưng bỏ phần trả nợ/thu hồi ở ngoài cửa sổ | Chọn cùng H cho a/a0, xử lý tài sản/nợ cuối kỳ |
| Dòng tiền theo trạng thái | Đủ vốn kỳ vọng nhưng vỡ thanh khoản ở trạng thái khác | Chốt tập đường kiểm tra, thời điểm tiền thật sự có và nguồn tín dụng |
| Giá trị thu hồi R | Làm thấp chi phí bằng giá bán kỳ vọng không thể đạt | Có quyền bán, thanh khoản, phí và phân phối/ khoảng có căn cứ |
| Đồng quy chiếu và λ | Cộng sai token hoặc so tiền với điểm utility | Xác minh token/decimals/tỷ giá và quy tắc quy đổi |
| Chi phí cơ hội | Trừ cùng thu nhập thay thế nhiều lần | Chọn quy ước danh nghĩa/chiết khấu và cách ghi v(a0), vốn tự có/vốn vay |
| Dịch vụ hay chuyển giao giữa tác tử | Cộng cùng một khoản trong C và T | Chốt ranh giới tác tử và quyền sở hữu khoản tiền |
| Quyền VP trước snapshot | Tạo kênh huy động không thể thực hiện | Chốt chain/block, code strategy và thời gian hiệu lực |
| Giá/độ sâu thị trường | Ngoại suy lịch sử hoặc quy mô không có dữ liệu | Nguồn cùng thời điểm và quy mô, không giả liquidity vô hạn |
| Quần thể và cùng chủ | Cấp vốn lặp cho nhiều ví hoặc đánh giá mẫu C thiên lệch | Dùng sổ ngân sách chung nếu cùng tác tử; không suy danh tính hoặc eligible universe |
| B, μ, ε | Có chi phí vẫn chưa biết động cơ | Nguồn hành vi riêng hoặc giả định được công bố, không suy từ phiếu cuối |

Theo RQ2, chi phí và vốn giúp xác định điều kiện động cơ có thể được thực hiện. Với RQ3, sổ tiền/khóa/nợ tạo trạng thái thay đổi theo thời gian. Với RQ4, có thể giữ cùng nguồn lực ban đầu và hạch toán khi thay cơ chế sau này. Chưa có kết luận động lực học hoặc hiệu quả phòng thủ.

## 6. Mức sẵn sàng cho Chương 4

Đủ rõ ở cấp hợp đồng toán học để tách mô-đun: ngân sách theo đồng/lịch, tài sản và quyền VP, chi phí theo trạng thái, chuyển giao, tổn thất và utility. Chưa đủ cấu hình chạy hoặc hiệu chỉnh thực nghiệm.

Trước lập trình cần chốt b_i, đơn vị/cách quy đổi, lịch thanh toán và tài trợ, inventory không đếm trùng, P/R/fees, kỹ thuật scoring, cùng μ/B/ε và information set. Mỗi trường phải có nguồn, thời điểm hiệu lực/nhận biết và nhãn quan sát/ước lượng/giả định.

Các kiểm thử cần thiết về sau sẽ kiểm bảo toàn tiền, vốn vay, escrow, inventory, không dùng tương lai, không đếm trùng và không kích hoạt quyền chưa xác minh. Đây là tiêu chí cần có, chưa phải tests mới đã chạy. 45 tests của Baseline không phải bằng chứng xác nhận mô hình ngân sách hoặc chi phí này.

## 7. Ranh giới với 3.2 và 3.3

Không xác định mức hối lộ tối ưu, hàm đáp ứng người nhận, thứ tự chiến lược hay cân bằng Nash. Flash loan chỉ có danh mục điều kiện phải kiểm, không có đường tấn công hoặc lợi nhuận. Không tính VP biên lật outcome, chi phí tấn công tối thiểu, tỷ lệ thành công, điểm tới hạn hoặc Monte Carlo.

Những biểu thức ở 3.1.2 nhận hành động a như đầu vào đã được mô tả; chúng không tự tạo hoặc tối ưu hóa hành động. Đủ vốn không chứng minh hành động đó hợp lệ về VP, và chi phí rẻ không chứng minh xảy ra thao túng.

## 8. Có thể chuyển sang 3.2.1 chưa?

**Có thể chuyển sang đặc tả trò chơi hối lộ công khai ở mức lý thuyết có điều kiện.** Đã có phương án a0, ngân sách, sổ chuyển giao, chi phí và điều kiện ΔU của 3.1.1. Chưa đủ để giải một trò chơi thực nghiệm đã hiệu chỉnh từ Decentraland hoặc khẳng định cân bằng là duy nhất.

Trong 3.2.1 cần hoàn thiện trước khi giải: người chơi và quyền kiểm soát, thứ tự hành động/thông tin, tập hành động hợp lệ, mục tiêu và payoff, điều kiện thanh toán/cam kết, khả năng quan sát và xác minh lựa chọn, phương án ngoài cuộc và quy tắc xử lý khi không đủ vốn. Phản ứng chấp nhận của người nhận không được coi là đã biết; ngân sách và phí chưa có số thực nghiệm.

Nếu các yếu tố đó chỉ là giả định, kết quả sau này phải được gọi là kết quả lý thuyết có điều kiện. Nếu muốn nói về Decentraland thực tế, cần bổ sung dữ liệu quyền, chi phí, thanh khoản, thông tin và hành vi tương ứng. Nhiệm vụ hiện tại dừng tại 3.1.2.
