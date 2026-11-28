# 3.2.2. Cơ chế vay chớp nhoáng và điều kiện tác động đến VP

Ngày nghiên cứu: 18/11/2026, Asia/Saigon. Kế thừa i, j, a0, b_i(t), ΔU, C, T_in/T_out, D và F của các mục trước. Chỉ nghiên cứu nguồn, điều kiện và thiết kế kiểm chứng; không có giao dịch tấn công, hợp đồng khai thác hoặc mô phỏng.

## 1. Phạm vi khái niệm

Flash loan thuần túy là khoản vay được hoàn trả theo điều kiện của giao thức trong cùng một giao dịch nguyên tử. “Nguyên tử” nghĩa là các thay đổi trạng thái của giao dịch được ghi nhận khi toàn bộ thực hiện thành công; nếu một bước bắt buộc thất bại thì các thay đổi đó bị hoàn tác. Không hiểu nó là vay một giao dịch rồi tùy ý trả ở một giao dịch khác cùng block.

Theo [tài liệu Aave V3](https://aave.com/docs/aave-v3/guides/flash-loans), nhánh hoàn trả yêu cầu đủ tài sản và phí theo giao thức trước khi giao dịch kết thúc. Một số giao diện có nhánh mở vị thế nợ; đó không phải trường hợp hoàn trả nguyên tử đang xét. Nguồn này giải thích cơ chế, không chứng minh MANA hoặc mọi tài sản Decentraland được vay tại một pool lịch sử.

Đã đối chiếu thêm mã [Aave V2 tại commit ce53c4a8…](https://github.com/aave/protocol-v2/blob/ce53c4a8c8620125063168620eba0a8a92854eb8/contracts/protocol/lendingpool/LendingPool.sol): nhánh không mở nợ thu lại gốc cộng premium; các nhánh mở nợ được xử lý riêng. Không lấy mức phí trong source hoặc tài liệu hiện tại làm phí thực nghiệm cho toàn giai đoạn 2021–2023.

## 2. Vòng đời và trạng thái lưu

| Giai đoạn | Tài sản/quyền của người vay | Điều được phép suy |
|---|---|---|
| Trước giao dịch | Trạng thái tài sản và nghĩa vụ ban đầu | Chưa có lượng vay mới |
| Trong thực thi sau giải ngân | Có thể tạm sử dụng lượng vay theo giao thức | Không tự là số dư ở snapshot hoặc quyền vote hợp lệ |
| Trước kết thúc thành công | Phải đáp ứng hoàn trả và các kiểm tra hợp đồng | Có thể cần vốn riêng trả phí hoặc nguồn thu hợp lệ; không có vốn vô hạn |
| Sau giao dịch thành công | Vốn gốc vay thuần túy đã được hoàn trả | Phí, lợi nhuận, tài sản mua bằng nguồn khác hoặc thay đổi quyền có thể còn tồn tại |
| Giao dịch bị revert | Thay đổi on-chain trong giao dịch bị hoàn tác | Phí gas thực tế và một số chi phí ngoài giao dịch có thể vẫn phải chịu |

Hoàn trả flash loan **không có nghĩa toàn bộ trạng thái sau giao dịch giống hệt trước giao dịch**. Một quyền hoặc dữ liệu bền vững có thể đã thay đổi. Muốn loại một đường tác động đến scoring phải kiểm đúng những biến mà scoring đọc, không chỉ việc số dư khoản vay đã về không.

Giao dịch khác trong cùng block cũng có thể thay đổi trạng thái trước khi block hoàn tất. Vì vậy phải phân biệt trạng thái trong giao dịch, sau giao dịch và trạng thái của block được chọn.

## 3. Snapshot đọc gì?

Một truy vấn số dư có block cụ thể không phải một quan sát ở mọi điểm trong giao dịch. [Ethereum JSON-RPC](https://ethereum.org/developers/docs/apis/json-rpc/#eth_call) mô tả block parameter cho truy vấn trạng thái. Trong mã tham chiếu [Geth v1.11.5](https://github.com/ethereum/go-ethereum/blob/v1.11.5/eth/api_backend.go), nhánh số block lấy trạng thái từ root của header; truy vết trạng thái trong giao dịch là giao diện khác.

Do đó, một cuộc gọi balanceOf tại block b đã chốt không nhìn thấy riêng khoảnh khắc có tiền vay trong một giao dịch, nếu tiền đó đã được hoàn trả trước trạng thái được đọc. Tùy chọn state override hoặc truy vết là công cụ phân tích, không phải quyền sửa snapshot thật; chưa thấy chúng được dùng làm đầu vào scoring của các nguồn đã kiểm.

Với subgraph, block parameter chọn **trạng thái entity được index ở block**, không đương nhiên là số dư EVM. Entity có thể chứa thông tin từ sự kiện. Vì vậy kiểm block vẫn chưa thay việc kiểm mapping và các thuộc tính quyền còn tồn tại. Tài liệu [The Graph về truy vấn lịch sử](https://thegraph.com/docs/en/subgraphs/querying/graphql-api/#time-travel-queries-example) giải thích cách truy vấn theo block; nó không chứng nhận mọi subgraph lịch sử đều đầy đủ hoặc đúng.

## 4. Điều kiện bất biến của VP

Gọi S_c(b) là trạng thái đã chốt của chuỗi c ở block b. Π_j là tập dữ liệu mà scoring của proposal j thực sự đọc, gồm số dư, sở hữu, entity hoặc quyền đã xác minh. Với nhiều chuỗi, b_{j,c} là block tương ứng của từng chuỗi, không dùng chung một số block.

$$
w_{ij}=\mathcal S_j\!\left(\Pi_j(\{S_c(b_{j,c})\}_c)\right).
\tag{M1}
$$

w có đơn vị VP; S_j là ánh xạ strategy/version/params cụ thể. Đây là giao diện kế thừa từ 3.1.2, không giả quy đổi tiền sang VP.

Nếu hành động a và đối chứng a0 có cùng dữ liệu scoring:

$$
\Pi_j(S^a)=\Pi_j(S^{a_0})
\quad\Longrightarrow\quad
\Delta w_{ij}(a)=0.
\tag{M2}
$$

**Lập luận.** Cùng một hàm scoring xác định nhận cùng đầu vào thì cho cùng đầu ra. Nếu chỉ có tiền vay tạm thời rồi trả trong giao dịch, và không để lại thay đổi nào trong Π_j, lượng vay đó không tạo VP tăng thêm. Nếu phí được trả bằng chính tài sản có VP, VP có thể giảm; không mặc định mọi chi tiết số dư luôn bằng đối chứng.

Đây là kết luận có điều kiện theo đầu vào scoring. Nó không nói mọi flash loan không thể tạo lợi nhuận, cũng không chứng minh không thể tồn tại một lỗi ghi quyền bền vững. Nếu giao dịch để lại tài sản thật từ giao dịch khác hoặc lợi nhuận, phải tính tài sản đó và nguồn chi trả, không gọi toàn lượng vay đã hoàn trả là VP miễn phí.

## 5. Ba vị trí thời gian của khoản vay

1. **Sau snapshot đã chốt:** không sửa được trạng thái quá khứ chỉ bằng việc có tiền vay sau đó. Nếu hệ thống dùng nhầm latest thay vì block đã định, đó là điều kiện scoring khác cần kiểm riêng.
2. **Trong block snapshot:** khoản vay thuần túy được trả trong cùng giao dịch đã kết thúc trước trạng thái block được đọc. Số dư tạm thời không tự được lấy làm balanceOf ở block đó.
3. **Trước snapshot:** nếu tài sản vay đã trả trước snapshot và không còn quyền liên quan, không còn phần tăng từ vốn gốc. Nếu giữ tài sản qua snapshot rồi trả ở block sau, đây là khoản vay kéo dài qua snapshot, không còn là flash loan thuần túy.

“Giữ qua snapshot” là điều kiện về trạng thái được đọc, không phải chỉ giữ tiền trong vài giây trên đồng hồ. Phải biết block, chain và thứ tự hoàn trả. Không dùng chênh timestamp như bằng chứng đủ cho mọi quyền.

## 6. Các điều kiện riêng cần kiểm

* **ERC20/ERC721:** địa chỉ hợp đồng, chain, blockTag, tính chất balanceOf và quyền thực tại block. Thấy tên token không chứng minh nguồn vay hoặc hợp đồng có cùng hành vi ở mọi thời kỳ.
* **ESTATE/wearables/rental:** block của subgraph, mapping, entity quyền, logic cập nhật và khả năng quyền còn lại sau hoàn trả. Số dư NFT trả về chưa chứng minh toàn bộ entity đã về trạng thái cũ.
* **Ủy quyền:** cạnh có hiệu lực ở block, underlying scoring của người ủy quyền, quy tắc tự vote/ghi đè và chống đếm trùng. Cạnh tồn tại không tự tạo underlying VP nếu tài sản đã trả.
* **Đa chuỗi:** ánh xạ block/timestamp của từng mạng và hành vi khi thiếu kết quả. Một giao dịch nguyên tử trên Ethereum không tự cho quyền giữ khoản vay qua nhiều block trên Polygon.

Những nhánh đọc giá hoặc checkpoint đặc biệt chỉ được coi là đường rủi ro cụ thể khi tìm được code tương ứng. Bảy họ strategy trong metadata không cung cấp bằng chứng về một đường price-oracle flash-loan tạo VP; không tự thêm lỗ hổng giá vào mô hình.

## 7. Kết luận cơ chế

Có thể vay một lượng lớn tài sản chưa đủ để có VP. Điều kiện cần là khoản vay hoặc tác động của nó làm thay đổi đúng dữ liệu mà scoring đọc ở snapshot. Với số dư tạm thời đã trả hết và không để lại quyền trong dữ liệu đó, cơ chế đọc trạng thái chốt ngăn việc tăng VP trực tiếp. Những đường để lại dữ liệu bền vững phải được đánh giá riêng, không được tự coi đã khả thi.
