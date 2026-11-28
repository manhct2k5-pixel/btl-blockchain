# 3.2.2. Dữ liệu, mã nguồn và giới hạn bằng chứng

Ngày: 18/11/2026. Dữ liệu proposal, phiếu và thị trường cũ được giữ nguyên. Nhiệm vụ này bổ sung **bằng chứng mã nguồn/tài liệu**, không thu thập lại phiếu, không giao dịch, không triển khai hợp đồng hoặc chạy attack.

## 1. Hồ sơ cục bộ đã đọc

Đã đọc 16 tài liệu CH3 từ 3.1.1 đến 3.2.1 và ba tài liệu Baseline được yêu cầu. Danh mục file, số dòng và SHA của 19 tài liệu được lưu trong [METADATA_AUDIT.json](ch3_3_2_2_evidence/METADATA_AUDIT.json).

Đọc toàn bộ metadata lịch sử/recent, historical_rules, cấu hình strategies lồng nhau; đối chiếu mã engine và các giới hạn Baseline. Chương trình kiểm đếm chỉ đọc bảng, không tái thực thi strategy hoặc tính số dư hợp đồng.

| Nguồn | Phạm vi và điều đã kiểm | Không chứng minh được |
|---|---|---|
| proposal_metadata.csv | 1.841 dòng lịch sử, block/network/header/strategy/params | Runtime scoring version hoặc đầy đủ quyền của mọi ví |
| recent/proposal_metadata.csv | 1.011 dòng riêng; một block timestamp muộn created 3 giây giữ cờ | Mọi strategy sau 2023 có cùng code cũ |
| historical_rules.csv | 1.841 dòng, deployment_verified đều False | Version tính VP; đây là rule outcome Governance |
| rule_source_versions.csv | 20 phiên bản outcome đã có | Lịch sử score engine, SDK, RPC hoặc contract/proxy |
| baseline/engine.py và catalog | Tally độc lập, cách áp outcome/tie/threshold | Tái tính balance từng chain hoặc xác nhận production |
| Hồ sơ kinh tế 3.1.2 | Đơn vị, thời kỳ và phần chi phí còn thiếu | Nguồn flash loan, thanh khoản, phí lịch sử hoặc lợi ích riêng |

Đếm theo proposal: ERC20, ERC721 và ESTATE mỗi họ hiện ở 1.841 proposal lịch sử; multichain 1.800, delegation 1.673, wearables 442, rental-lessors 242. Số lượt entrypoint có thể lớn hơn số proposal do một họ xuất hiện nhiều lần.

## 2. Bằng chứng mới được lưu riêng

Thư mục [ch3_3_2_2_evidence/](ch3_3_2_2_evidence/) chứa nguồn nguyên gốc và hồ sơ:

* [SOURCE_MANIFEST.json](ch3_3_2_2_evidence/SOURCE_MANIFEST.json): URL, file, SHA-256, loại bằng chứng, thời điểm truy xuất khi có, nguồn archive và các lần lỗi được giữ lại.
* [SCORING_HISTORY.json](ch3_3_2_2_evidence/SCORING_HISTORY.json): checkpoint repo và lịch sử sửa entrypoint.
* [SDK_PROVENANCE.json](ch3_3_2_2_evidence/SDK_PROVENANCE.json): checkpoint snapshot.js cũ và metadata release 0.4.82.
* [PACKAGE_INTEGRITY.json](ch3_3_2_2_evidence/PACKAGE_INTEGRITY.json): kiểm archive release theo SHA-1/SHA-512 và so source được chọn.
* METADATA_AUDIT.json: kiểm đếm và danh mục tài liệu đọc.
* [VERIFICATION.json](ch3_3_2_2_evidence/VERIFICATION.json): tóm tắt kiểm tra cấu trúc sáu tài liệu, 96 hash nguồn và việc 1.098 file có sẵn không đổi nội dung trong lần nghiên cứu này. Đây không phải chứng nhận đã replay scoring hoặc kiểm thử một exploit.

Manifest hiện có 100 bản ghi provenance, trong đó 96 bản ghi dẫn tới file và 4 lỗi 404. Đây không phải 100 request thành công: có bản ghi cho thành viên đọc từ archive và có các phản hồi danh sách rỗng. Không xóa lỗi khỏi hồ sơ.

Không có gói npm được cài hoặc chạy. Chỉ đọc archive đã xác minh, lấy đúng các thành viên có tên được chọn và lưu trong thư mục bằng chứng mới.

## 3. Tách các lớp thời gian

### 3.1. Mã trước tháng 8/2021 ở repo cũ

Repo snapshot-strategies có initial commit ngày 02/08/2021. Truy vấn head trước tháng 5, 6, 7/2021 ở repo đó trả danh sách rỗng; không lấy bản initial 08/2021 làm source trước đó. Đã truy repo snapshot.js cũ:

| Mốc đối chiếu | Commit nguồn | Ngày commit UTC | File/cơ chế đã đọc |
|---|---|---|---|
| Trước proposal đầu 24/05/2021 | 381434bafc270e4980ce3d1b7106c8275ce9b035 | 23/05/2021 15:22:20 | ERC20, ERC721, ESTATE, helper multicall |
| Trước multichain đầu mẫu 03/06/2021 | 19534cdfda9ba8db9f40fca1593a46d9646bcfca | 03/06/2021 16:41:23 | Timestamp mapping và block mạng phụ |
| Trước delegation đầu mẫu 20/07/2021 | 348efebe223c9cb1b1ca62ee33ab666001cb107e | 20/07/2021 18:57:00 | Strategy và plugin delegation với block lịch sử |

Các mốc chọn theo lần đầu quan sát trong dữ liệu, không phải bằng chứng server triển khai đúng commit đó. Source ERC20/ERC721 truyền numeric snapshot làm blockTag; helper chuyển options vào multicall. ESTATE đọc entity tại block đã chọn; nếu không có numeric snapshot thì có nhánh lấy block hiện tại.

### 3.2. Repo strategies từ 08/2021 đến 04/2023

Truy lịch sử từng đường dẫn entrypoint trong cửa sổ 23/05/2021–01/05/2023. Mỗi kết quả dưới 100 bản ghi nên không bị cắt ở giới hạn trang đã yêu cầu:

| Entry point | Số cặp commit–path trong cửa sổ |
|---|---:|
| erc20-balance-of | 4 |
| erc721-with-multiplier | 3 |
| decentraland-estate-size | 5 |
| multichain | 13 |
| delegation | 9 |
| decentraland-wearable-rarity | 5 |
| decentraland-rental-lessors | 1 |
| Tổng | 40 |

Một commit có thể sửa nhiều entrypoint; 40 không phải 40 release production độc lập. Đã lưu source theo từng commit–path cùng checkpoint cuối kỳ [a8555ec5…](https://github.com/snapshot-labs/snapshot-strategies/tree/a8555ec5aa1f7b332f4134b065ffba9de7196c89). Checkpoint repo cuối ngày 30/04/2023 không tự là candidate tại thời điểm tạo từng proposal trước đó.

Wearable có source từ 05/2022 và thay đổi truy vấn/phân trang năm 2022; lần đầu thấy trong metadata mẫu là 09/2022. Rental-lessors có source từ 11/2022, lần đầu thấy trong mẫu là 12/2022. Không đồng nhất hai loại ngày.

Lịch sử entrypoint không bao phủ toàn bộ phụ thuộc transitive, build, SDK, Score API, Hub và deployment. Nhiệm vụ này không chứng nhận mọi thay đổi của hệ thống trong cửa sổ.

### 3.3. Khóa phụ thuộc và package

yarn.lock của checkpoint strategies cuối kỳ khóa snapshot.js 0.4.82. Metadata [release npm chính thức](https://registry.npmjs.org/@snapshot-labs/snapshot.js/0.4.82) chỉ gitHead 99c649c9c0cc96edb1f150045b3cf92a9d9cc744.

Archive release tải về khớp SHA-1 và SHA-512 trong metadata, đồng thời khớp integrity của yarn.lock đã lưu. Bốn source file trong archive khớp từng byte với gitHead: src/utils.ts, utils/blockfinder.ts, utils/multicaller.ts và utils/web3.ts. Chưa thực thi bundle, chưa chứng minh server Decentraland dùng release này.

## 4. Những dòng logic quan trọng

| Cơ chế | Bằng chứng cụ thể | Kết luận đủ phạm vi |
|---|---|---|
| ERC20/ERC721 | blockTag theo kiểu numeric snapshot; options truyền vào multicall | Có nhánh đọc block đã chọn, không phải xem số dư giữa giao dịch; phải kiểm kiểu tham số runtime |
| ESTATE/wearable | Query entity có block number | Chọn trạng thái entity lịch sử; chưa chứng nhận mapping |
| Rental-lessors | lessor_in, isClaimed=false, cộng score cho lessor, query rental và estate theo block | Không hỗ trợ giả định tenant mặc nhiên nhận VP; chưa kiểm toàn quyền/mapping |
| Delegation | Plugin cũ và helper getDelegatesBySpace thêm block vào query; underlying scoring nhận snapshot | Edge và underlying quyền đều cần đúng snapshot; chưa phục hồi toàn cạnh/deployment |
| Multichain cũ | Timestamp Ethereum dùng tìm block mạng phụ | Không lấy cùng block number cho mọi chain |
| Multichain/SDK mới hơn | getSnapshots khởi tạo mạng phụ latest rồi thay theo blockfinder | Kết quả thiếu có thể để lại latest; cần xác minh response runtime, không đoán map |
| Geth tham chiếu | StateAndHeaderByNumber lấy StateAt(header.Root) ở nhánh block số | State query thường không dùng trạng thái giữa callback; không chứng minh provider thật dùng đúng client/version |

Source SDK/helper chủ yếu ở các file sdk_* và old_snapshotjs_* trong sources/. SOURCE_MANIFEST cung cấp URL/commit và checksum đúng từng file. Các dấu fallback là vấn đề phải kiểm, chưa phải một báo cáo lỗ hổng đã khai thác.

## 5. Tài liệu và mã giao thức sơ cấp

| Nguồn | Dùng để xác minh | Giới hạn |
|---|---|---|
| [Aave V3 flash loans](https://aave.com/docs/aave-v3/guides/flash-loans) | Khái niệm hoàn trả cùng giao dịch và nhánh vay | Tài liệu hiện tại, không lấy phí/reserve làm lịch sử Decentraland |
| [Aave V2 source ce53c4a8…](https://github.com/aave/protocol-v2/blob/ce53c4a8c8620125063168620eba0a8a92854eb8/contracts/protocol/lendingpool/LendingPool.sol) | Nhánh trả gốc/premium khác nhánh mở nợ | Source tham chiếu theo commit, không chứng minh pool/asset nào bên tấn công tiếp cận |
| [Ethereum JSON-RPC](https://ethereum.org/developers/docs/apis/json-rpc/) | Block parameter và eth_call | Quy ước API, chưa phát lại request lịch sử |
| [Geth v1.11.5 api_backend.go](https://github.com/ethereum/go-ethereum/blob/v1.11.5/eth/api_backend.go) | StateAt root của block header; tách state query và trace | Reference implementation, không gán phiên bản đó cho RPC thật |
| [The Graph Query API](https://thegraph.com/docs/en/subgraphs/querying/graphql-api/) | Truy vấn entity lịch sử theo block | Không kiểm tính đúng mapping hoặc dữ liệu các subgraph Decentraland |

HTML tài liệu và các file source được lưu với SHA trong thư mục mới. Tài liệu hiện tại dùng cho ngữ nghĩa tham chiếu; kết luận lịch sử dựa trên source mốc tương ứng, vẫn giữ khoảng trống deployment.

## 6. Bằng chứng chưa có

* Log/code version thực tế của Hub, Score API và dependency graph cho từng proposal/phiếu.
* Kiểu tham số snapshot thực truyền, blockTag thật, cache và hành vi khi lỗi/fallback.
* Balances/quyền tại đúng block và bytecode/proxy của hợp đồng theo thời kỳ.
* Hash/header Polygon và kết quả blockfinder đã dùng lịch sử.
* Deployment ID, mapping và entity state của marketplace, collections, rental, delegation subgraphs theo block.
* Trace hoặc bằng chứng trạng thái cho một đường để lại quyền bền vững sau hoàn trả.
* Pool/reserve/asset có thể vay, thanh khoản, premium, phí và nguồn hoàn trả lịch sử.

Không có dữ liệu về đường gián tiếp không đồng nghĩa đường đó khả thi; cũng không đủ để chứng minh đã loại mọi đường. Không tự thêm một oracle giá, checkpoint hay quyền không xuất hiện trong source chỉ để dựng tấn công thành công.

## 7. Thiết kế kiểm chứng tiếp theo, chưa thực hiện

1. Chọn proposal và chốt provenance/version bằng tiêu chí không dùng outcome khớp. Giữ cờ DEFAULT, deployment và snapshot anomaly.
2. Nối đúng kiểu snapshot, từng chain/block hash và các lời gọi scoring.
3. Đối chiếu trạng thái số dư/quyền đã lưu ở block với source và subgraph mapping. Nếu không có dữ liệu thì báo thiếu, không thay bằng latest.
4. Kiểm bất biến: thay số dư tạm nhưng giữ dữ liệu chốt thì phần VP mới bằng 0; với quyền còn lại phải chỉ ra đúng biến và điều kiện tồn tại.
5. Chỉ sau chứng cứ kỹ thuật mới gắn nguồn vay, lịch trả, phí và utility. Chưa tính mức VP biên, mức vay tối ưu hoặc xác suất thành công.

Có thể thực hiện các kiểm tra nguồn/trạng thái ở chế độ chỉ đọc hoặc môi trường kiểm thử sau khi được yêu cầu. Không cần phát một giao dịch khai thác lên mạng thật để kết luận mệnh đề về đầu vào scoring.
