# 3.2.2. Tấn công khai thác vay chớp nhoáng

Mục này xem xét liệu quyền sử dụng tài sản vay trong thời gian ngắn có thể tạo quyền biểu quyết hợp lệ tại Decentraland DAO hay không. Cần phân biệt khả năng vay tài sản, khả năng tài sản đó được tính thành VP và khả năng VP làm thay đổi kết quả quản trị. Việc một giao thức cho vay cung cấp khoản vay lớn chưa đủ để xác nhận một cuộc tấn công biểu quyết khả thi.

Trong phạm vi bằng chứng hiện có, chưa xác minh được một đường tấn công flash loan làm tăng VP tại Decentraland. Đường trực tiếp chỉ tạo số dư tạm thời rồi hoàn trả trong cùng giao dịch bị cơ chế đọc trạng thái chốt ngăn cản khi dữ liệu scoring không còn phần quyền tăng thêm. Kết luận này chưa thay thế việc kiểm tra mọi phiên bản triển khai và các đường tác động gián tiếp.

## Cơ chế vay và giới hạn thời gian

Flash loan thuần túy cho phép sử dụng tài sản với điều kiện hoàn trả theo giao thức trong cùng một giao dịch. Nếu không đáp ứng kiểm tra bắt buộc, các thay đổi trạng thái của giao dịch bị hoàn tác. Phí gas đã dùng vẫn có thể phát sinh khi giao dịch thất bại. Cơ chế tham chiếu được mô tả trong [tài liệu Aave](https://aave.com/docs/aave-v3/guides/flash-loans).

Một số giao diện cho phép mở vị thế nợ thay vì hoàn trả ngay. Khi nghĩa vụ kéo dài qua giao dịch hoặc qua nhiều block, nghiên cứu xem đó là loại khoản vay khác. Không đổi tên khoản vay giữ tài sản qua snapshot thành flash loan để tạo một kịch bản tấn công thành công.

Hoàn trả khoản vay không có nghĩa mọi trạng thái sau giao dịch đều trở về như cũ. Phí, lợi nhuận, tài sản được mua bằng nguồn khác hoặc một thay đổi quyền có thể còn tồn tại. Do đó, kiểm chứng không thể chỉ dừng ở việc vốn gốc đã được trả; phải kiểm những dữ liệu mà hệ thống biểu quyết thật sự đọc.

## Snapshot và số dư tạm thời

VP của một đề xuất phụ thuộc cấu hình strategy, quyền và trạng thái tại snapshot. Một truy vấn số dư theo block đã chốt khác với việc quan sát khoảnh khắc tài sản đang nằm trong một giao dịch. JSON-RPC cho phép chọn block của truy vấn trạng thái; mã tham chiếu Geth lấy trạng thái tương ứng từ root của header. Phần trạng thái trong giao dịch được xử lý bởi cơ chế truy vết riêng, không phải mặc định của truy vấn số dư lịch sử.

Vì vậy, nếu khoản vay được trả trong cùng giao dịch trước trạng thái được đọc, lượng vay tạm thời không tự xuất hiện trong số dư của người vay tại block đó. Vay sau snapshot cũng không sửa được trạng thái quá khứ chỉ bằng việc người vay có thêm tài sản sau này.

Gọi Π_j là toàn bộ dữ liệu mà scoring của đề xuất j đọc tại block của từng chuỗi. Nó có thể gồm số dư, quyền sở hữu, cạnh ủy quyền hoặc entity của subgraph. Với cùng strategy và tham số:

$$
\Pi_j(S^a)=\Pi_j(S^{a_0})
\quad\Longrightarrow\quad
\Delta w_{ij}(a)=0.
$$

S^a và S^a0 là trạng thái chốt theo hành động đang xét và phương án không tấn công; Δw có đơn vị VP. Biểu thức cho thấy nếu đầu vào scoring không thay đổi thì kết quả scoring cũng không đổi. Đây là cơ sở để loại đường chỉ sử dụng số dư vay tạm, không phải chứng minh rằng mọi giao dịch flash loan đều không thể để lại một thay đổi khác.

Nếu người vay trả phí bằng tài sản có VP, số dư còn có thể thấp hơn đối chứng. Nếu một giao dịch để lại tài sản thật hoặc một quyền bền vững, phải xác định nguồn, chi phí và cách scoring công nhận quyền đó. Không được coi toàn bộ số tiền vay đã hoàn trả là VP miễn phí.

## Đối chiếu theo cơ chế và thời kỳ

Metadata lịch sử có 1.841 đề xuất với block snapshot dương trên mạng chính Ethereum. Timestamp header không sau thời điểm tạo ở toàn bộ nhóm này. Tuy nhiên, một số strategy còn đọc Polygon hoặc subgraph, nên số block Ethereum chưa đủ xác định mọi nguồn VP.

Mã trước tháng 8/2021 được đối chiếu từ repo snapshot.js cũ, thay vì lấy bản đầu của repo strategies xuất hiện sau đó để suy ngược. Các checkpoint năm 2021 và lịch sử entrypoint đến tháng 4/2023 được lưu riêng theo commit. Kết quả nghiên cứu nguồn được tóm tắt như sau:

| Cơ chế | Dữ liệu được source truy vấn | Ý nghĩa đối với vay tạm thời |
|---|---|---|
| ERC20 và ERC721 | balanceOf theo blockTag khi snapshot là số | Số dư hoặc sở hữu tạm đã hoàn trả không tự trở thành phần tăng VP tại block |
| ESTATE và wearables | Entity chủ sở hữu, kích thước hoặc rarity tại block | Không đọc khoảnh khắc callback; vẫn cần xác minh mapping và quyền còn lại |
| Rental-lessors | Rental asset theo lessor và trạng thái claim, cùng dữ liệu ESTATE tại block | Không thể mặc định người thuê LAND nhận VP |
| Delegation | Cạnh ủy quyền và underlying scoring theo snapshot | Cạnh không tự tạo underlying VP nếu tài sản đã được trả |
| Multichain | Block mạng phụ được tìm theo timestamp hoặc blockfinder | Phải xác minh từng chain và cách xử lý khi mapping thiếu |

Đối với ERC20/ERC721, mã đầu mẫu và các bản đối chiếu về sau đều có nhánh truyền block snapshot vào lời gọi. Đây là bằng chứng cho cơ chế chốt trạng thái. Tuy nhiên, chúng cũng có nhánh dự phòng dùng latest khi đầu vào không đúng kiểu số. Vì vậy, metadata chuẩn hóa thành số không tự chứng minh runtime lịch sử luôn truyền đúng tham số.

Đối với subgraph, block parameter chọn trạng thái entity lịch sử theo [cơ chế truy vấn của The Graph](https://thegraph.com/docs/en/subgraphs/querying/graphql-api/). Entity có thể lưu dữ liệu từ sự kiện, nên cần kiểm mapping và nội dung quyền chứ không chỉ số dư token. Chưa có bằng chứng về một đường lưu quyền bất hợp lệ sau hoàn trả, nhưng cũng chưa tái lập toàn bộ các mapping lịch sử để loại mọi đường như vậy.

Code rental-lessors cộng VP cho lessor của tài sản thuộc điều kiện truy vấn. Do đó, dữ liệu thuê không hỗ trợ giả định chung rằng tenant có quyền biểu quyết. Tương tự, delegation cần cả cạnh hợp lệ và underlying tài sản/quyền hợp lệ; không thể cộng lại toàn bộ delegated VP như một nguồn tài sản mới.

Ở multichain, mã thời kỳ đầu tìm block Polygon theo timestamp Ethereum, còn các bản sau dùng blockfinder. Helper được đối chiếu ở phụ thuộc cuối kỳ có bước khởi tạo mạng phụ bằng latest rồi cập nhật theo kết quả tìm block. Nếu kết quả thiếu, cần kiểm liệu giá trị dự phòng có còn được sử dụng. Đây là khoảng trống cần xác minh, chưa phải bằng chứng hệ thống có thể đọc số dư trong giao dịch hoặc đã bị khai thác.

Lịch sử source và package được lưu với checksum giúp kiểm tra lại kết luận tĩnh. Tuy nhiên, commit gần thời điểm đề xuất không chứng minh server đã triển khai đúng code đó. Các phiên bản Governance trong Baseline dùng để tính outcome, không thay thế việc xác minh phiên bản tính VP. Nghiên cứu chưa áp mã năm 2023 để chứng nhận toàn bộ giai đoạn sau đó.

## Phân loại tính khả thi

| Mức đánh giá | Phạm vi kết luận |
|---|---|
| Có bằng chứng khả thi | Chưa có đường flash-loan governance attack nào đạt mức này trong hồ sơ |
| Không khả thi trong điều kiện đã xác minh | Đường chỉ tạo số dư hoặc sở hữu tạm, hoàn trả trong cùng giao dịch và không làm thay đổi dữ liệu mà scoring đọc tại block chốt |
| Chưa đủ bằng chứng | Những đường liên quan quyền bền vững, mapping hoặc version runtime chưa tái lập đầy đủ |

Việc vay giữ tài sản qua snapshot có thể làm tài sản hiện diện tại trạng thái được đọc nếu quyền và strategy hợp lệ. Nhưng đó là khoản vay kéo dài, cần xác minh nguồn vay, kỳ hạn, tài sản bảo đảm, chi phí và khả năng hoàn trả. Nó không chứng minh flash loan thuần túy vượt được snapshot.

Các strategy đã xem không cung cấp một đường giá thị trường được xác minh có thể làm tăng VP bằng thao túng giá. Vì vậy không tự bổ sung giả định lỗ hổng oracle hoặc hợp đồng để dựng một kịch bản thành công.

## Điều kiện kinh tế và phạm vi mô hình hóa

Chỉ sau khi có quyền hợp lệ, hoặc khi một tình huống được công bố rõ là giả định, mới xét ngân sách và lợi ích theo mục 3.1. Người vay cần tiếp cận đúng tài sản, trong giới hạn thanh khoản và đáp ứng hoàn trả gốc cùng phí đúng thời điểm. Một lợi ích quản trị dự kiến nhận sau cuộc biểu quyết không thể mặc nhiên dùng để hoàn trả khoản vay phải kết thúc trong cùng giao dịch.

Vốn gốc là dòng giải ngân và hoàn trả, không phải lợi ích ròng hoặc một khoản chi phí mất hẳn. Phí vay, phí mạng, phối hợp và phần cơ hội vốn tự có được ghi theo sổ chi phí đã xác lập. Không trừ cùng khoản trong cả C, chuyển giao và D. Khi giao dịch vay thành công nhưng proposal không đạt mục tiêu, các khoản phí đã phát sinh không biến mất.

Hiện chưa có nguồn để chọn lượng vay, phí, thanh khoản, VP tạo thêm hoặc xác suất thành công. Không dùng sổ lệnh năm 2026 như thanh khoản năm 2021–2023, và không lấy VP nhân giá MANA để tính chi phí. Đối với đường không thể tạo VP theo điều kiện đã kiểm, nghiên cứu không tính chi phí tấn công tối ưu như thể đường đó thực hiện được.

Hướng phù hợp cho ABM sau này là giữ đường vay tạm làm đối chứng lý thuyết của quy tắc snapshot hoặc loại nó khỏi hành động tăng VP khi dữ liệu chốt không đổi. Những đường chưa xác minh giữ trạng thái thiếu, không được gán một xác suất thành công tùy ý. Chưa lập trình hoặc chạy đối chứng này trong nhiệm vụ hiện tại.

## Kết luận và việc cần kiểm chứng thêm

Trong các nhánh đã đối chiếu, **flash loan thuần túy không tạo VP mới chỉ nhờ số dư tạm thời đã hoàn trả trong cùng giao dịch khi scoring đọc đúng trạng thái chốt và không còn quyền tăng thêm trong dữ liệu đó**. Chưa có bằng chứng xác minh một flash-loan governance attack khả thi tại Decentraland trong hồ sơ nghiên cứu.

Kết luận này chưa loại mọi đường gián tiếp hoặc chứng nhận an toàn tuyệt đối cho mọi phiên bản lịch sử. Muốn kết luận rộng hơn, cần nối đúng version Hub, Score API, strategy và SDK với từng proposal; kiểm kiểu snapshot và block của mỗi chuỗi; khôi phục mapping, entity và quyền tại block; đối chiếu contract hoặc proxy và nguồn vay thực tế nếu có. Một khoản vay giữ qua snapshot phải được đánh giá đúng tên và điều kiện kinh tế của nó, không được dùng để đổi kết luận về flash loan thuần túy.
