# 3.2.2. Tính khả thi đối với Decentraland DAO

## 1. Kết luận trong phạm vi bằng chứng

**Chưa có đường tấn công flash loan làm tăng VP được xác minh khả thi trong hồ sơ này.** Với đường trực tiếp chỉ tạo số dư tạm thời rồi hoàn trả trong cùng giao dịch, các nhánh scoring đã đối chiếu đọc dữ liệu ở block chốt, nên không ghi nhận lượng vay tạm thời như VP mới nếu không còn thay đổi trong dữ liệu scoring.

Kết luận loại trừ đó áp cho cơ chế và điều kiện đã kiểm, không phải chứng nhận mọi phiên bản production hoặc mọi đường gián tiếp của Decentraland đều an toàn. Deployment scoring theo từng proposal, trạng thái subgraph/quyền và block Polygon lịch sử chưa được tái thực thi đầy đủ. Không biến khoảng trống này thành một kịch bản tấn công thành công.

## 2. Metadata và phạm vi thời gian

Đọc toàn bộ 1.841 dòng metadata và historical_rules lịch sử. Tất cả có snapshot block dương trên network chính 1; timestamp header không sau created ở 1.841/1.841. Metadata mạng chính Ethereum không có nghĩa mọi component chỉ đọc Ethereum.

Trong cohort recent có 1.011 proposal, cũng có block dương trên network chính 1; 1.010 có timestamp block không sau created, một trường hợp muộn hơn 3 giây được giữ cờ chưa xác minh. Không sửa trường hợp đó và không áp mã năm 2023 cho mọi năm sau.

| Họ strategy trong metadata lịch sử | Số proposal có họ đó | Lần đầu quan sát theo created UTC | Nguồn code đối chiếu |
|---|---:|---|---|
| erc20-balance-of | 1.841 | 24/05/2021 | snapshot.js cũ tháng 5/2021; revision trong repo strategies từ 08/2021; checkpoint 04/2023 |
| erc721-with-multiplier | 1.841 | 24/05/2021 | snapshot.js cũ tháng 5/2021 và các revision sau |
| decentraland-estate-size | 1.841 | 24/05/2021 | snapshot.js cũ và revisions 2021–2022 |
| multichain | 1.800 | 03/06/2021 | snapshot.js tháng 6/2021; các thay đổi block mapping 2021–2022 |
| delegation | 1.673 | 20/07/2021 | plugin snapshot.js tháng 7/2021; strategy/helper về sau |
| decentraland-wearable-rarity | 442 | 26/09/2022 | revisions từ 05/2022 và checkpoint trước lần xuất hiện trong mẫu |
| decentraland-rental-lessors | 242 | 19/12/2022 | source từ 11/2022, checkpoint 12/2022 và 04/2023 |

Đây là số proposal chứa họ strategy, không phải tổng lượt strategy: một proposal có thể có hai erc20 hoặc hai erc721. Các nhóm chồng nhau, không cộng thành tổng proposal. Ngày đầu quan sát không phải ngày triển khai chính thức.

## 3. Kết quả kiểm theo từng cơ chế

### 3.1. ERC20: MANA và cấu hình WMANA

Mã [snapshot.js trước proposal đầu mẫu](https://github.com/snapshot-labs/snapshot.js/blob/381434bafc270e4980ce3d1b7106c8275ce9b035/src/strategies/erc20-balance-of/index.ts) đặt blockTag bằng snapshot khi đầu vào là number rồi gọi balanceOf. Mã [checkpoint strategies 04/2023](https://github.com/snapshot-labs/snapshot-strategies/blob/a8555ec5aa1f7b332f4134b065ffba9de7196c89/src/strategies/erc20-balance-of/index.ts) vẫn truyền blockTag qua Multicaller.

Do đó khoản vay chỉ tồn tại trong một giao dịch không tự xuất hiện như số dư ròng ở block đã chốt. Mượn sau block đó cũng không sửa balanceOf của block quá khứ. Điều kiện là runtime thực dùng snapshot số đúng, helper và hợp đồng được chỉ định, không có quyền hoặc biến khác còn lại.

Cấu hình token/decimals không chứng minh MANA hoặc WMANA có flash-loan reserve tương ứng tại thời điểm lịch sử. Chưa kiểm bytecode/proxy/version của mọi hợp đồng tại từng block.

### 3.2. LAND và NAME theo ERC721

Nhánh [erc721-with-multiplier năm 2021](https://github.com/snapshot-labs/snapshot.js/blob/381434bafc270e4980ce3d1b7106c8275ce9b035/src/strategies/erc721-with-multiplier/index.ts) gọi balanceOf ở blockTag rồi nhân multiplier. Không có bước đọc khoảnh khắc NFT đang tạm ở người vay.

Nếu NFT đã trả về trước trạng thái được truy vấn và không có biến quyền khác, lượng sở hữu tạm không tăng VP trực tiếp. Khả năng vay NFT, điều kiện hợp đồng cho mượn và mọi quyền bền vững liên quan chưa được xác minh; không suy từ việc có thể flash loan token ERC20.

### 3.3. ESTATE và wearables qua subgraph

ESTATE đọc chủ sở hữu và kích thước trong entity ở block; wearables đọc chủ sở hữu/rarity theo block. Các revision đã lưu thay cách phân trang, giới hạn địa chỉ và helper, nhưng vẫn có nhánh block lịch sử. Không dùng một file hiện tại để thay toàn lịch sử.

Những truy vấn này không phải đọc số dư giữa callback flash loan. Tuy nhiên, kết luận toàn đường cần kiểm mapping và dữ liệu indexer: entity sự kiện có thể giữ một thuộc tính bền vững. Hồ sơ chưa phát lại mapping/transfer state trước và sau một giao dịch giả định, nên không loại mọi đường gián tiếp chỉ bằng việc thấy block parameter.

### 3.4. Rental: quyền của lessor, không mặc định tenant

Source [decentraland-rental-lessors ở checkpoint 04/2023](https://github.com/snapshot-labs/snapshot-strategies/blob/a8555ec5aa1f7b332f4134b065ffba9de7196c89/src/strategies/decentraland-rental-lessors/index.ts) cho thấy truy vấn rentalAssets theo lessor, isClaimed=false và block, rồi cộng score cho lessor; estate còn dùng marketplace ở block tương ứng. Commit đầu của entrypoint được ghi đầy đủ trong SCORING_HISTORY.json.

Tên và code này không hỗ trợ giả định “thuê LAND là tenant nhận VP”. Dữ liệu 251 rentals không tự chứng minh thuê VP. Cần kiểm contract, mapping rentalAssets và trạng thái claim/ownership để kết luận về quyền còn sau hoàn trả. Chưa có đường flash loan qua rental được chứng minh.

### 3.5. Delegation

Plugin [snapshot.js tháng 7/2021](https://github.com/snapshot-labs/snapshot.js/blob/348efebe223c9cb1b1ca62ee33ab666001cb107e/src/plugins/delegation/utils.ts) thêm block vào truy vấn delegations. Về sau helper getDelegatesBySpace cũng nhận snapshot; underlying strategies được gọi với snapshot.

Một cạnh ủy quyền không tự tạo vốn gốc: nếu underlying balance tại block không có lượng vay đã trả, cạnh đó không làm lượng vay thành VP. Nhưng thay đổi cạnh có thể tái phân bổ VP có thật của người khác, và quy tắc ghi đè/phân trang phụ thuộc version. Chưa có lịch sử đầy đủ cạnh và contract/mapping để loại mọi sai lệch gián tiếp. Không gán một lỗi ủy quyền chỉ từ dữ liệu hiện tại.

### 3.6. Multichain và Polygon

Source đầu [03/06/2021](https://github.com/snapshot-labs/snapshot.js/blob/19534cdfda9ba8db9f40fca1593a46d9646bcfca/src/strategies/multichain/index.ts) tìm block mạng khác qua timestamp Ethereum. Các bản sau chuyển qua blockfinder, rồi dùng getSnapshots từ snapshot.js.

SDK 0.4.82 được lock ở checkpoint 04/2023. Trong helper đã đọc, mạng phụ được khởi tạo latest rồi ghi lại bằng kết quả blockfinder; nếu thiếu kết quả, có thể còn giá trị latest. Vì vậy cần kiểm runtime mapping cụ thể, không chỉ thấy một số block Ethereum và kết luận Polygon cũng đã được khóa đúng.

Nếu từng mạng thực dùng block đã chốt, tiền vay tạm đã hoàn trả trên mạng đó không tự trở thành balance ròng tại block. Việc thiếu mapping là khoảng trống bằng chứng, chưa phải chứng minh có thể quan sát số dư trong giao dịch. Chưa gọi vay qua nhiều block hoặc qua nhiều chuỗi là flash loan thuần túy.

## 4. Bảng phân loại phương thức giả định

Ba mức: **1 Có bằng chứng khả thi**, **2 Không khả thi trong các điều kiện đã xác minh**, **3 Chưa đủ bằng chứng**. Mức 2 có phạm vi điều kiện, không tự chứng nhận toàn deployment.

| Phương thức | Mức | Kết luận và phạm vi |
|---|---|---|
| Mượn ERC20 sau block snapshot để tăng VP của block đó | 2 | Không sửa trạng thái quá khứ trong nhánh đọc đúng block đã chốt |
| Mượn ERC20 trong block snapshot rồi trả cùng giao dịch, chỉ có tăng số dư tạm | 2 | Phần gốc đã trả không tồn tại trong số dư được đọc sau block; không có quyền bền vững kèm theo |
| Mượn trước snapshot nhưng đã trả và không còn biến scoring thay đổi | 2 | Không có đầu vào VP tăng thêm tại snapshot |
| Mượn NFT rồi trả trong giao dịch, chỉ xét nhánh balanceOf đã khôi phục | 2 | Không có phần tăng sở hữu ở trạng thái block; không bao quát entity/quyền khác |
| Dùng entity rental/ESTATE/wearable hoặc quyền delegation còn lại sau hoàn trả | 3 | Cần mapping, code hợp đồng và trạng thái lịch sử; chưa có đường tác động dương được xác minh |
| Dùng nhánh multichain không có bằng chứng block mạng phụ đã khóa đúng | 3 | Cần request/response blockfinder, chain header và version runtime; không suy có khai thác |
| Giữ tài sản vay qua block snapshot rồi trả ở block sau | 3 về kênh vay thực tế | Có thể tạo quyền nếu thực sở hữu/quyền hợp lệ ở block, nhưng là khoản vay kéo dài, không phải flash loan thuần túy; chưa xác minh nguồn vay và chi phí |
| Giao dịch thành công để lại tài sản hoặc lợi nhuận thật | 3 về đường tác động cụ thể | Phải tính nguồn tài sản, chi phí, quyền và repayment; không coi toàn số tiền vay đã trả là VP mới |
| Áp source 2023 để chứng nhận cohort 2023–2026 | 3 | Chưa phục hồi đầy đủ version scoring và phụ thuộc sau mốc nghiên cứu |

Không có phương thức nào trong bảng được xếp mức 1. Đây là kết quả về các đường đã nghiên cứu, không phải số lượng vụ tấn công bằng không hoặc kết luận mọi đường có thể tưởng tượng đều an toàn.

## 5. Giới hạn của chứng cứ

1. historical_rules.csv ghi 1.841 deployment_verified=False và là **quy tắc outcome Governance**, không phải version scoring. 20 phiên bản outcome không chứng nhận 20 phiên bản tính VP.
2. Source strategy/SDK có commit, checksum và một release package đối chiếu, nhưng chưa có log Hub/Score API để nối đúng version và kiểu tham số đến từng phiếu lịch sử.
3. ERC20/ERC721 có nhánh latest nếu snapshot không phải number. Metadata chuẩn hóa thành số không tự chứng minh runtime lịch sử truyền đúng kiểu.
4. Với subgraph, cần deployment ID, mapping, block hash, indexer status và nội dung entity lịch sử; không coi hoàn tất phân trang là kiểm chứng quyền.
5. Các checkpoint và lịch sử entrypoint không bao phủ mọi thay đổi phụ thuộc, runtime, nhà cung cấp RPC hoặc hợp đồng/proxy.

## 6. Quyết định đối với ABM sau này

Không đưa “vay chớp nhoáng rồi cộng lượng vay thành VP” vào tập hành động khả thi của Baseline. Có thể giữ nó làm **đối chứng lý thuyết để kiểm bất biến snapshot**: nếu chỉ thay số dư trong giao dịch và dữ liệu chốt không đổi, phần VP vay tăng thêm phải bằng 0.

Gọi a_FL,VP là hành động có mục tiêu tạo VP mới chỉ từ số dư tạm. Trong điều kiện mức 2, đánh dấu F(a_FL,VP)=không hợp lệ cho mục tiêu đó. Không nói bản thân giao dịch vay luôn không hợp lệ về tài chính. Các đường mức 3 giữ “chưa xác minh” và không được biến thành tham số xác suất thành công tùy ý.

Khoản vay giữ qua snapshot có thể được đặc tả riêng nếu có quyền, vốn, kỳ hạn và chi phí hợp lệ. Không dùng nó để báo một kịch bản flash-loan thành công.

## 7. Cần kiểm chứng thêm điều gì?

Ưu tiên nối proposal–phiếu–version scoring/SDK–kiểu snapshot–chain/block hash thực dùng; kiểm replay chỉ đọc của balances và quyền; xác minh mapping/deployment subgraph; khôi phục block Polygon và cách xử lý lỗi/fallback; kiểm contract/proxy tại block và dữ liệu nợ/tài trợ thực có nếu đánh giá khoản vay kéo dài.

Cho đến khi có những chứng cứ đó, kết luận dứt khoát là: **đường tăng VP trực tiếp bằng số dư flash loan tạm thời bị cơ chế chốt trạng thái ngăn trong các nhánh đã xác minh; chưa có bằng chứng một đường flash-loan governance attack khả thi đối với Decentraland trong hồ sơ, và chưa đủ căn cứ loại trừ mọi đường gián tiếp hoặc mọi deployment lịch sử.**
