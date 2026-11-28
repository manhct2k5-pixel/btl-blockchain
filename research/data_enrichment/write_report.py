from pathlib import Path
import json,datetime
import pandas as pd

ROOT=Path(__file__).resolve().parent
s=json.loads((ROOT/'validation.json').read_text(encoding='utf-8'))
def n(v):return f'{v:,}'.replace(',','.')
def table(rows,heads):
    return '| '+' | '.join(heads)+' |\n|'+'|'.join('---' for _ in heads)+'|\n'+'\n'.join('| '+' | '.join(str(c) for c in row)+' |' for row in rows)
inventory=[]
roles={
 'proposal_metadata.csv':'Đề xuất tạo trước 01/05/2023 UTC; metadata Snapshot và metadata Governance theo nguồn',
 'votes_recovered.csv':'Phiếu hiện được Hub trả cho đề xuất lịch sử, gồm cờ khóa mới và đối chiếu bản cũ',
 'recent/proposal_metadata.csv':'Đề xuất từ 01/05/2023 UTC đến giới hạn 17/11/2026 theo ngày Việt Nam',
 'recent/votes_recovered.csv':'Phiếu của các đề xuất thuộc nhóm recent; giữ riêng bộ lịch sử',
 'historical_rules.csv':'Quy tắc, ngưỡng quan sát và ứng viên phiên bản mã cho đề xuất lịch sử',
 'proposal_reconciliation_updated.csv':'Đối soát/cờ đủ điều kiện cho toàn bộ đề xuất',
 'source_log.csv':'Nhật ký tất cả lần truy xuất, gồm thất bại và SHA-256 phản hồi',
 'unresolved_issues.csv':'Vấn đề theo đề xuất và vấn đề chung chưa giải quyết',
 'choice_reconciliation.csv':'Đối soát VP của từng lựa chọn',
 'vote_version_conflicts.csv':'Cặp ví–đề xuất có thời gian, lựa chọn hoặc VP khác bản cũ',
 'legacy_gap_decomposition.csv':'Tách chênh 50.022 theo trạng thái tại lần xuất cũ',
 'orphan_governance_lookup.csv':'129 lần tra cứu Governance theo UUID trong nội dung Snapshot',
 'pilot_validation.csv':'Nhóm thử 5 đề xuất đại diện trước khi thu thập diện rộng',
 'rule_source_versions.csv':'20 phiên bản mã lịch sử, URL cố định theo commit',
 'status_override_evidence.csv':'391 trường hợp khác trạng thái; lưu trường quản trị từ API hiện tại',
 'mana_usd_daily.csv':'Giá ngày USD, có cờ nến hiện tại chưa kết thúc',
 'mana_orderbook_observation.csv':'Sổ lệnh MANA/USDT tại thời điểm truy xuất',
 'nft_sales.csv':'Giao dịch parcel/estate/ENS từ marketplace Ethereum, giữ giá số nguyên gốc',
 'land_rentals.csv':'Lịch sử thuê từ subgraph rentals; giữ pricePerDay nguyên gốc',
 'member_current_observations.csv':'VP hiện tại của mẫu ví đã bỏ phiếu theo Transparency',
 'delegation_current_observations.csv':'Quan sát cạnh ủy quyền hiện tại, có thể lặp theo hai góc nhìn',
 'financial_records.csv':'Bản ghi tài chính được công bố, chưa xác thực toàn bộ thanh toán',
 'grant_request_economics.csv':'Mức tiền xin cấp và token nếu nguồn nêu, hai phiên bản thời gian',
 'budget_plan_observations.csv':'Kế hoạch ngân sách quý, chưa phải sổ phân bổ tại lúc xét đề xuất',
 'execution_observations.csv':'32 liên kết đề xuất–giao dịch được đối chiếu receipt và block',
 'vote_pagination_manifest.csv':'Nhật ký phân trang theo nhóm ID đề xuất',
}
for name,role in roles.items():
    p=ROOT/name;d=pd.read_csv(p,low_memory=False)
    inventory.append([f'`{name}`',n(len(d)),len(d.columns),n(p.stat().st_size),role])
inv=table(inventory,['File','Bản ghi','Cột','Byte','Vai trò / giới hạn'])
local=datetime.timezone(datetime.timedelta(hours=7))
latest_vote_local=datetime.datetime.fromisoformat(s['latest_vote_created_utc']).astimezone(local).isoformat()
retrieval_last_local=datetime.datetime.fromisoformat(s['retrieval_last_utc']).astimezone(local).isoformat()
report=f'''# BÁO CÁO BỔ SUNG DỮ LIỆU DECENTRALAND DAO

Ngày thực hiện: 17/11/2026, Asia/Saigon. Kết thúc truy xuất ghi trong log: {retrieval_last_local}. Đây là thu thập và kiểm chứng dữ liệu; không chạy ABM, mô hình tấn công hoặc Monte Carlo.

## 1. Kết quả chính và câu trả lời trực tiếp

1. **Đã truy xuất {n(s['proposals_total'])} đề xuất Snapshot và {n(s['votes_total'])} phiếu duy nhất**, cùng 2.698 bản ghi Governance. Tất cả 53.533 cặp ví–đề xuất trong CSV cũ đều tìm thấy ở Hub; 13 cặp có khác biệt phiên bản, được giữ riêng thay vì ghi đè.
2. Đã bổ sung metadata cho **129/129 Snapshot ID không ghép trước đây**, đồng thời lấy block, choices, voting system, strategies/params, scores và thời gian tạo. Hai bộ CSV gốc khớp SHA-256 với bản Transparency lưu ngày 30/04/2023. Đây là xác nhận nguồn trực tiếp, không còn chỉ dựa vào mô tả README.
3. **Chênh 50.022 phiếu đã giải thích chính xác 49.047 phiếu ở nhóm đóng; chưa khôi phục trọn ảnh chụp của 975 phiếu chênh ở nhóm còn mở.** Bộ lọc xuất VP > 5 được xác nhận trong mã năm 2023. Không gộp phiếu phát sinh sau lần xuất cũ để tuyên bố đã giải thích đủ 50.022.
4. Đã thu thập **20 phiên bản mã quy tắc từ 2021–2023** và ngưỡng/configuration của từng đề xuất từ JSON lưu năm 2023. Thời điểm commit là bằng chứng lịch sử mã, **không phải bằng chứng thời điểm triển khai production**; phiên bản áp dụng được lưu dưới dạng ứng viên có điều kiện.
5. Dữ liệu governance gần nhất thực sự trả về: đề xuất tạo **09/11/2026 16:31:49 UTC**; phiếu gửi **13/11/2026 21:08:23 UTC**, tương ứng **14/11/2026 04:08:23 giờ Việt Nam**. Đã truy vấn phạm vi tới 17/11/2026; không tự tạo bản ghi cho những ngày nguồn không trả dữ liệu. Giá MANA có nến ngày 17/11/2026, nhưng nến đó chưa hoàn tất tại lúc lấy.
6. Chưa khôi phục được đầy đủ lịch sử phiếu đã thay thế, metadata Governance/ngưỡng của 129 ID nêu trên, mạng ủy quyền/số dư toàn bộ ví tại từng snapshot, lịch sử deployment, queue/cancel/time-lock và chi phí mua đủ VP. Dữ liệu riêng tư như utility, hối lộ bí mật, ý chí chấp nhận hoặc nhóm ví cùng chủ không được gán thành quan sát.
7. **{n(s['tally_ready_all'])} đề xuất** đủ để cộng lại kết quả Snapshot với phiếu có `vp_state=final`; trong đó **{n(s['tally_ready_historical'])} thuộc bộ lịch sử**. **{n(s['outcome_ready_conditional'])} đề xuất lịch sử**, gồm **{n(s['outcome_ready_binding'])} đề xuất binding**, thỏa bộ điều kiện đối soát và tương thích kết quả chính thức theo ứng viên mã lịch sử. **0 đề xuất được chứng nhận là tái lập production tuyệt đối**, vì chưa có chứng cứ deployment theo thời điểm. Ba con số đo ba mức khác nhau.
8. **Có thể bắt đầu một Baseline có phạm vi giới hạn trên mẫu binding đã đối soát**, nếu công bố rõ dùng VP quan sát và ứng viên phiên bản mã. Chưa đủ để tuyên bố Baseline đại diện toàn DAO, tái hiện mọi thay phiếu hoặc mô hình hóa chi phí tấn công thực tế. Nhiệm vụ này chỉ chuẩn bị dữ liệu, chưa triển khai Baseline.
9. Mức sẵn sàng từng mục 3.1–3.3 và 4.1–4.5 được phân tích ở mục 8 dưới đây.

## 2. Nguồn, phạm vi và quy trình thực hiện

### 2.1. Nguồn được truy xuất thực tế

- [Snapshot Hub GraphQL](https://hub.snapshot.org/graphql): đã kiểm tra schema bằng introspection, sau đó lấy metadata và phiếu. [Tài liệu API](https://docs.snapshot.box/tools/api) nêu mức 100 request/phút. Thực tế có giới hạn tối đa 5 trường truy vấn ở gốc; các phản hồi lỗi và lần điều chỉnh được giữ trong log.
- [Transparency](https://github.com/Decentraland-DAO/transparency): đọc cấu trúc repo, README, các script xuất và nhánh gh-pages. Bản lưu **`d3f6ba7905d588e70cd432f6bec9b7446ee18cf6`**, commit **30/04/2023 10:26:39 UTC**, có `votes.csv` và `proposals.csv` giống từng byte với file gốc. JSON proposals đi kèm bổ sung configuration, lựa chọn, mức xin cấp và liên kết giao dịch.
- Mã Transparency trước thời điểm thu thập, commit **`9aadd82fa3d91f10da798b810ea86ab5405ad4ff`** ngày 25/04/2023: [export-votes.ts](https://github.com/Decentraland-DAO/transparency/blob/9aadd82fa3d91f10da798b810ea86ab5405ad4ff/src/export-votes.ts), [utils.ts](https://github.com/Decentraland-DAO/transparency/blob/9aadd82fa3d91f10da798b810ea86ab5405ad4ff/src/utils.ts), [export-proposals.ts](https://github.com/Decentraland-DAO/transparency/blob/9aadd82fa3d91f10da798b810ea86ab5405ad4ff/src/export-proposals.ts). Phiếu được lấy từ space với VP > 5; bảng proposals xuất từ danh sách Governance rồi gắn tổng Snapshot. Hai bảng có phạm vi chọn khác nhau.
- [Governance API](https://governance.decentraland.org/api/proposals?limit=1): phân trang 100 đề xuất/lần, tổng 2.698. Tra trực tiếp 129 UUID lấy từ đường dẫn trong nội dung Snapshot đều trả `not_found`. Chỉ kết luận API hiện tại không cung cấp những bản ghi đó, **không kết luận chúng bị xóa, không hợp lệ hoặc có thao túng**.
- [Mã Governance](https://github.com/decentraland/governance): lấy lịch sử thay đổi jobs/outcome và các phụ thuộc liên quan, cố định URL theo commit, không dùng mặc định quy tắc năm 2026 cho năm 2021.
- Ethereum RPC PublicNode và dRPC: xác nhận chain ID, header các block snapshot và giao dịch thực thi. PublicNode không phục vụ một phần lịch sử cũ; dRPC giới hạn batch miễn phí tối đa 3 và có rate limit. Đã chia nhỏ, giảm tốc và thử lại; lỗi ban đầu vẫn được lưu.
- Yahoo Finance MANA-USD; sổ lệnh Binance MANA/USDT; subgraph chính thức Decentraland marketplace/rentals; các file members/financials/budgets công bố trên Transparency. CoinGecko range lịch sử bị hạn chế truy cập; không tạo giá thay thế giả.

Có **{n(s['source_requests_logged'])} lần truy xuất được ghi** và **{n(s['raw_files'])} file phản hồi**, bao gồm thành công, lỗi, kết quả rỗng và lần thử lại. Không diễn giải số request này là số request thành công. `source_log.csv` có trạng thái HTTP và trạng thái ứng dụng riêng; HTTP 200 vẫn có thể chứa lỗi GraphQL/RPC.

### 2.2. Nhóm thử và thu thập diện rộng

Nhóm thử gồm 5 đề xuất: trường hợp chênh lớn 289 phiếu; trường hợp chênh nhỏ; không chênh; lựa chọn N/A; một ID không ghép. Ví dụ proposal `0x96c08f...3459e3` có 382 phiếu, CSV giữ 93, Hub trả thêm đúng 289 phiếu có VP ≤ 5. Proposal `QmXopb...xgnGe7U` có đủ 16/16 phiếu. `QmfAdm...nQKUG` có 41 phiếu, CSV giữ 39 và bỏ 2 phiếu nhỏ; metadata xác nhận bốn lựa chọn gồm N/A, không phải nhị phân. Khóa đầy đủ và đối soát nằm ở `pilot_validation.csv` và phản hồi `pilot_*`.

Sau khi nhóm thử thành công, thu thập tất cả proposal trong space, thêm các ID từ cả hai bảng cũ và Governance. Lấy phiếu theo nhóm 32 ID, tối đa 5 truy vấn gốc/lần, mỗi trang 1.000 phiếu, tăng offset tới trang cuối. Có 217 trang kết quả theo nhóm; lưu manifest và toàn bộ request/response. Không dùng riêng cursor `created_gt` vì có thể bỏ phiếu cùng giây tại biên trang.

Request đã gửi yêu cầu thứ tự ID; mã Hub được kiểm tra cho thấy khi ID không thuộc danh sách hỗ trợ, máy chủ dùng **created tăng dần rồi ID tăng dần**. Phân trang offset vẫn xử lý được đồng thời điểm. Kiểm tra sau tải không thấy ID phiếu hoặc cặp ví–đề xuất trùng, và số phiếu/tổng VP/từng option khớp công bố ở toàn bộ 2.852 đề xuất. Không tự cộng các phiên bản phiếu cũ với phiên bản Hub hiện giữ.

### 2.3. Quy ước hai bộ dữ liệu

- Bộ lịch sử: đề xuất có `Snapshot.created < 2023-05-01 00:00:00 UTC`.
- Bộ mới: đề xuất tạo từ mốc đó tới giới hạn 17/11/2026 theo ngày Việt Nam, lưu riêng `recent/`.
- Phân nhóm theo **ngày tạo đề xuất**, không theo ngày gửi từng phiếu. Vì vậy phiếu tháng 5 của đề xuất tạo cuối tháng 4 vẫn thuộc file lịch sử để bảo toàn tổng kết cuối kỳ. Không đưa phiếu đó vào ảnh chụp tháng 4. Cột created cho phép lọc thời gian phiếu riêng.
- Tất cả trường thời gian nghiên cứu dùng UTC, Unix time là giây; báo cáo ghi giờ Việt Nam ở nơi cần. Giá MANA-USD là USD, sổ lệnh MANAUSDT là USDT; không coi hai đơn vị giống nhau tự động.
- Metadata và phiếu có source URL, thời điểm truy xuất, đường dẫn phản hồi và SHA-256. Header block có đường dẫn nguồn riêng. Mỗi bản ghi liên kết bằng Snapshot ID; Governance UUID được giữ riêng, không ghi đè hai loại khóa.
- Cột `author` trong metadata là author do Snapshot trả, có thể là tài khoản ký của nền tảng. Người đề xuất ở Governance nằm trong trường `user` của JSON nguồn hoặc Author của CSV cũ; không tự coi hai địa chỉ đó là cùng người. Ví bỏ phiếu dùng trường voter.

## 3. Bộ dữ liệu đã tạo

| Nhóm đề xuất | Metadata | Phiếu Hub hiện giữ | Khóa ví–đề xuất mới so với CSV cũ |
|---|---:|---:|---:|
| Lịch sử trước 01/05/2023 UTC | 1.841 | 104.878 | 51.345 |
| Bộ mới, lưu riêng | 1.011 | 72.851 | 72.851 |
| Tổng | 2.852 | 177.729 | 124.196 |

“Khóa mới” không đồng nghĩa “phiếu bị mất của lần xuất năm 2023”: có phiếu gửi sau lần xuất, đề xuất ngoài danh sách cũ và bộ mới 2023–2026. Toàn bộ 53.533 khóa cũ được tìm thấy nhưng có 13 khác biệt phiên bản.

Trong 129 ID không ghép trước đây, đã lấy metadata Snapshot cho cả 129, và hiện Hub trả **1.192 phiếu** so với 631 phiếu cũ. Đã khôi phục liên kết UUID ghi trong nội dung, nhưng chưa xác minh được Type, threshold và trạng thái Governance cho các ID này qua API. Không điền những trường đó bằng suy đoán từ tiêu đề hoặc số lựa chọn.

Các trường thiếu quan trọng được bổ sung: created/start/end của proposal; space/network; block snapshot và header; choices đầy đủ; voting system; strategies và tham số; validation/plugins/quorum; scores từng option/tổng; vote ID/IPFS; voter; created/choice/VP/vp_by_strategy/vp_state. Có 1.841 dòng metadata lịch sử chứa các nhóm trường này. Trong 1.689 đề xuất có JSON lưu năm 2023, choices trong JSON khớp danh sách Hub trả ở cả 1.689 trường hợp.

{inv}

`raw_downloads/` giữ nguyên body phản hồi. Phần mở rộng `.json` là quy ước cache của bộ thu thập; một số body là CSV, mã TypeScript, HTML hoặc thông báo lỗi. Xác định định dạng qua URL, Content-Type và nội dung, không qua phần mở rộng. Các file `*_collected.json` là trung gian tổng hợp; `validation.json` chứa số liệu và kết quả kiểm tra máy đọc được.

## 4. Chênh 50.022 phiếu: điều đã chứng minh và phần chưa khôi phục

| Nhóm tại lần xuất cũ | Đề xuất | Số công bố | Phiếu trong CSV cũ | Chênh |
|---|---:|---:|---:|---:|
| Đã kết thúc | 1.669 | 101.286 | 52.239 | 49.047 |
| Còn active | 20 | 1.638 | 663 | 975 |
| Tổng bảng proposals cũ | 1.689 | 102.924 | 52.902 | 50.022 |

**Đã chứng minh ở nhóm đóng:** Hub trả đúng 101.286 phiếu; số phiếu và tổng VP khớp từng đề xuất, không chỉ khớp cộng gộp. Có đúng 49.047 phiếu VP ≤ 5 và đúng 52.239 phiếu VP > 5. Mã xuất cùng thời kỳ áp dụng VP > 5. Vì vậy 49.047 là phiếu không có trong CSV do bộ lọc xuất, không phải bằng chứng thất lạc trên chuỗi hoặc thao túng. Đây là **98,05%** chênh 50.022 xét theo số lượng, không phải tỷ lệ tin cậy.

**Nhóm active:** Hub hiện giữ 2.392 phiếu cuối kỳ của 20 đề xuất, trong khi bộ cũ ghi số phiếu tại một thời điểm đang bỏ phiếu. Không so 2.392 trực tiếp với 1.638 rồi gọi chênh là dữ liệu lỗi. Có 970 phiếu nhỏ trong bản hiện tại với created không muộn hơn phiếu cuối CSV cũ (30/04/2023 09:47:31 UTC); đây là bằng chứng hỗ trợ bộ lọc, chưa đủ để chứng nhận đúng ảnh chụp của cả 975 phiếu chênh. **5 bản ghi chênh còn lại chưa được định danh đầy đủ bằng lịch sử phiên bản.** Không khẳng định tất cả 5 do cùng một nguyên nhân hoặc dùng commit 10:26:39 làm giờ bắt đầu lấy dữ liệu.

Đã thử API messages trong cửa sổ active năm 2023: trả danh sách rỗng, trong khi truy vấn message gần đây có dữ liệu. Không kết luận các message lịch sử chưa từng tồn tại; chỉ ghi chưa truy xuất được từ lần thử này. Thời gian commit gh-pages không phải thời gian cắt đồng bộ của mọi request trong workflow.

## 5. Kiểm tra phiếu, VP, choices, snapshot và trạng thái

### 5.1. Phiếu và thay đổi phiên bản

- 177.729 vote ID duy nhất; không trùng cặp `(Snapshot ID, voter chữ thường)` trong dữ liệu trả về.
- Cả 53.533 khóa cũ có đối ứng. Có **13 cặp khác phiên bản**: 11 khác thời gian, 3 khác lựa chọn và 2 khác VP; các nhóm có thể giao nhau. Tất cả nằm trong những đề xuất trước đây còn active.
- Ví dụ một phiếu cũ Yes ở cuối tháng 4 được Hub hiện trả thành No ngày 03/05/2023. Đây là quan sát trực tiếp hỗ trợ khả năng thay phiếu, không phải lý do cộng cả hai phiên bản vào tổng cuối cùng. Hai thay đổi VP không được tự gán nguyên nhân là mua bán tài sản hoặc thay chiến lược; cần thêm lịch sử scoring.
- `votes_recovered.csv` lưu cả giá trị hiện trả và các trường legacy đối chiếu, `vote_version_conflicts.csv` liệt kê 13 cặp. Raw cũ và phản hồi mới được bảo toàn độc lập. File truy xuất thêm chứa **mọi phiếu đã lấy**, không chỉ các khóa mới; dùng cờ `is_new_wallet_proposal_vs_legacy` để chọn phần bổ sung.

### 5.2. Đối soát toàn bộ

- Số phiếu, tổng VP và VP từng option khớp Snapshot ở **2.852/2.852 đề xuất**, dung sai VP `atol=1e-6`, `rtol=1e-9`; số phiếu khớp tuyệt đối.
- Không thấy choice index ngoài danh sách, sai số tổng `vp_by_strategy`, lệch số strategy hoặc phiếu ngoài cửa sổ Snapshot trong bộ trả về.
- **18 phiếu của 2 đề xuất có vp_state=pending**, dù tổng cộng khớp. Hai đề xuất đó không được đưa vào nhóm final đáng dùng. Trạng thái nguồn được giữ nguyên, không ép thành final.
- Choices được ánh xạ theo **từng proposal**, không theo một bảng 1=Yes, 2=No toàn cục. Những lựa chọn N/A, invalid và abstain được giữ. Việc chỉ quan sát Yes/No trong CSV cũ không chứng minh proposal thật sự nhị phân.
- Đã lấy header cho toàn bộ block snapshot chính trên Ethereum của 2.852 đề xuất. **2.851** có timestamp block không sau created; **1** ở bộ mới có block muộn hơn 3 giây: `0xedc6e9aa28b0a89f38e5003dc1bd8387b020b042f5288b056732457c2e826c75`. Giữ cờ để xác minh, không tự điều chỉnh block hoặc timestamp.
- Đây là kiểm chứng header Ethereum và scoring đã công bố, **chưa phải tái tính mọi số dư hợp đồng**. Strategy đa chuỗi có thể dùng block Polygon được ánh xạ riêng; thông tin đó chưa được tái kiểm chứng toàn bộ. Tên/params của strategy không tự chứng minh phiên bản mã thực thi scoring bất biến.

### 5.3. Trạng thái Governance khác hàm tổng phiếu

Có 391 trường hợp kết quả tính theo ứng viên mã ở thời điểm đóng không khớp nhãn Governance lưu trong bộ cũ, chủ yếu là poll tùy chọn. API hiện tại có `passed_by` hoặc `rejected_by` ở **382/391** trường hợp, hỗ trợ phân biệt thao tác quản trị trạng thái với kết quả tổng phiếu tự động. Vì các trường này là quan sát hiện tại, chưa chứng minh chính xác thời gian thay trạng thái trước bản xuất cũ. `status_override_evidence.csv` giữ bằng chứng, chưa tự sửa các outcome.

Có 15 đề xuất grant được hàm biểu quyết chấp nhận nhưng còn phụ thuộc lớp ngân sách chưa tái dựng. Đã lấy kế hoạch ngân sách quý lưu năm 2023; chưa có trạng thái phân bổ theo trình tự xét ở thời điểm đó. Chúng được gắn cờ, không coi “Yes đủ ngưỡng” là đủ để tái hiện mọi trạng thái funding.

## 6. Quy tắc lịch sử đã khôi phục

`historical_rules.csv` có một dòng/đề xuất lịch sử; `rule_source_versions.csv` ghi 20 commit và ngày. Lựa chọn phiên bản ứng viên dựa trên thay đổi mã gần nhất **không muộn hơn lúc đóng bỏ phiếu**, không lấy phiên bản lúc tải dữ liệu năm 2026. Cột deployment_verified vẫn False.

Những điều đọc được từ mã lịch sử:

1. Trong phiên bản tháng 6/2021 trở đi, đại lượng so với required_to_pass là **VP của lựa chọn thắng**, không mặc định tổng VP tham gia. Với lựa chọn nhị phân chuẩn, để được chấp nhận thì bên khẳng định cần thắng nghiêm ngặt và đạt ngưỡng; vì vậy No thắng hoặc hòa không tạo kết quả được chấp nhận.
2. Các bộ Yes/No, Accept/Reject, For/Against được nhận diện khác nhau theo phiên bản và bộ choices đầy đủ. Lựa chọn invalid có thể dẫn tới rejected; poll nhiều lựa chọn khác có thể được xếp finished. Không gộp tất cả thành phép `Yes > No`.
3. Mã tháng 3/2023 bổ sung abstain, loại abstain khỏi việc chọn bên thắng và có thay đổi nhận diện lựa chọn cũ. Trong hàm chọn winner ở giai đoạn này, hòa khi tìm lựa chọn đứng đầu xử lý khác bản cũ; với cặp khẳng định/phủ định, điều kiện chấp nhận vẫn dùng bất đẳng thức nghiêm ngặt. Các tie phức tạp không được thay bằng quy tắc tự chọn.
4. Ngưỡng theo loại/khoản grant được lấy từ required_to_pass và configuration quan sát tại bản lưu, không thay bằng một hằng số năm 2026. Không thể suy ra ngưỡng chỉ từ Snapshot.quorum: nhiều proposal có quorum=0 ở tầng Snapshot nhưng dApp vẫn có ngưỡng riêng.
5. Cơ chế tạo proposal trong mã tháng 4/2023 lấy block number rồi đặt vào snapshot. Có thể kiểm tra block thực tế từ metadata/header. Điều đó **không đủ để khẳng định flash loan khả thi**; cần xem trạng thái số dư được strategy đọc. Vay và trả trong cùng giao dịch không tự tạo số dư ở trạng thái cuối một block cố định. Khoản vay giữ qua block là kịch bản khác và cần dữ liệu chi phí riêng.

Mã kiểm tra chỉ tái tính tổng/kết quả để kiểm chứng dữ liệu; không phải mô hình tác tử hay mô phỏng tấn công. Các nguồn quan trọng gồm [jobs với ngưỡng năm 2021](https://github.com/decentraland/governance/blob/8daa5752ab83719fd763a21bd180217426fde06b/src/entities/Proposal/jobs.ts) và [outcome tháng 4/2023](https://github.com/decentraland/governance/blob/0476346c7895227afa93cc892cd8be4c8fa9acc1/src/entities/Proposal/outcome.ts). Chưa gán mã mới nhất cho 1.011 đề xuất bộ recent; chúng đủ để đối soát tally nhưng quy tắc dApp sau 2023 cần phục hồi riêng.

## 7. Dữ liệu kinh tế, ủy quyền và thực thi

| Dữ liệu quan sát được | Kết quả bổ sung | Phạm vi và điều chưa được suy ra |
|---|---|---|
| MANA-USD ngày | 1.297 bản ghi, 01/05/2023–17/11/2026, không thiếu Close | Nến ngày cuối chưa kết thúc; không dùng giá đóng tương lai cho quyết định đầu ngày. Chưa phải intraday hoặc chi phí mua một lượng lớn. |
| Sổ lệnh MANA/USDT | 1.126 mức bid/ask tổng cộng | Một ảnh tại lúc truy xuất; không phải thanh khoản lịch sử của proposal, không mặc định USDT=USD. |
| NFT sales Ethereum | 6.866 giao dịch parcel/estate/ENS; mới nhất 24/10/2026 16:33:35 UTC | Có txHash, category và giá nguyên gốc. Giới hạn bởi protocol/indexer/bộ lọc; chưa chứng minh bao phủ mọi thị trường hoặc giá đủ để mua một khối VP. |
| Thuê tài sản | 251 bản ghi; 05/12/2022–04/10/2026 | Có lessor/tenant/ngày/pricePerDay nguyên gốc. Chưa xác minh từng quyền nhận VP và đơn vị thanh toán cho mọi bản ghi. |
| Members công bố | 4.849 ví với VP theo nguồn | Mã export-members chọn từ các ví từng bỏ phiếu; đây là số dư hiện tại của mẫu, không phải toàn bộ ví đủ điều kiện tại snapshot lịch sử. |
| Cạnh ủy quyền hiện tại | 1.451 quan sát theo trường delegate/delegators | Có thể một cạnh được quan sát từ hai hướng; không cộng chồng làm mạng lịch sử. Endpoint The Graph cũ không truy cập được. |
| Financial records | 694 dòng được công bố | Có mô tả/amount/token/link; không phải toàn bộ bằng chứng chuyển tiền. Có dòng mô tả “No funds released”; không cộng máy móc như chi thực. |
| Grant request economics | 1.118 dòng theo hai phiên bản nguồn | Số tiền xin cấp không phải lợi ích riêng của kẻ tấn công, tiền đã thanh toán hoặc chi phí hối lộ. |
| Thực thi khai báo | 32 liên kết đề xuất, 22 txHash khác nhau; tất cả có receipt status=1 và timestamp block | Một giao dịch có thể được nhiều proposal dẫn chiếu. Receipt thành công không chứng minh hoàn thành mọi mục tiêu; chưa xác định queue/cancel/time-lock. |

Subgraph marketplace/rental được chốt tại block indexer rồi phân trang theo ID; `_meta`, block và trạng thái indexing được lưu. Giá NFT/thuê giữ nguyên dạng integer/string; cột price_unit_status nêu chưa xác minh đơn vị. Đã gọi MANA.decimals trên Ethereum và được 18, nhưng **chưa dùng kết quả đó để tự gán mọi giá NFT/thuê thành MANA hoặc USD** khi chưa kiểm chứng liên kết token thanh toán.

Không tính chi phí huy động toàn bộ VP bằng công thức `VP × giá MANA`. LAND/ESTATE/NAME/wearables/ủy quyền/thuê có quan hệ tài sản và chi phí khác nhau. Không có dữ liệu thực về hối lộ bí mật, utility hoặc nhận diện người sở hữu mọi ví.

## 8. Mức sẵn sàng Chương 3 và Chương 4

| Mục | Trạng thái | Có thể triển khai từ đầu vào đã bổ sung | Còn cần dữ liệu/giả định |
|---|---|---|---|
| 3.1.1 Tác tử, hàm lợi ích | Đủ một phần | Định nghĩa ví tham gia, VP, nguồn VP, choices, loại đề xuất có metadata | Utility, chủ thể thực, ví không tham gia chưa quan sát; không coi ví là người |
| 3.1.2 Ngân sách và chi phí | Đủ một phần | Tách kênh tài sản, giá ngày, giao dịch NFT/thuê, sổ lệnh quan sát | Thanh khoản lịch sử, vay/thuê đủ quy mô, phí và ngân sách đối thủ; đơn vị NFT/thuê cần kiểm chứng |
| 3.2.1 Nash/hối lộ công khai | Chưa đủ để hiệu chỉnh thực nghiệm | Có trọng số và kết quả làm bối cảnh; có thể đặc tả trò chơi lý thuyết sau | Payoff, reservation bribe, cam kết và phản ứng phải giả định; dữ liệu phiếu không chứng minh hối lộ |
| 3.2.2 Flash loan | Đủ một phần | Đã có snapshot block, header, strategy/params và mã tạo proposal lịch sử | Chưa tái thực thi strategy/số dư từng chuỗi hoặc chứng minh đường vay khả thi; không mặc định tài sản vay có VP |
| 3.3.1 VP biên đảo kết quả | Đủ một phần | Có tổng option đầy đủ trên mẫu binding đủ điều kiện để tính cận VP khi nêu rõ rule | Phân biệt thêm VP mới/chuyển phe, abstain/invalid/ngưỡng; USD cần chi phí huy động riêng |
| 3.3.2 Điểm tới hạn | Đủ một phần | Tập trung, biên kết quả và khoảng cách ngưỡng trên mẫu đã kiểm chứng | Không kết luận tập trung hoặc biên nhỏ là thao túng; giới hạn mẫu và phiên bản mã phải công bố |
| 4.1 Khởi tạo/ODD/hành vi | Đủ một phần | Mẫu ví tham gia và phân bố VP theo snapshot đã rộng hơn, có lựa chọn/thời gian | Tổng thể eligible, lịch sử đầy đủ phiếu thay thế và mạng ủy quyền tại block còn thiếu |
| 4.2.1 Baseline | Đủ một phần | Có thể chuẩn bị Baseline tĩnh/quan sát trên 1.006 proposal binding đạt điều kiện có điều kiện | Tách kiểm chứng tally khỏi giả định phiên bản production; chưa mô phỏng toàn cộng đồng |
| 4.2.2 Quadratic Voting | Đủ một phần | Có VP làm đầu vào đối chứng phản thực tế sau này | Credits, ngân sách quadratic, đơn vị định danh và Sybil phải được đặc tả; sqrt(VP) đơn thuần chưa phải QV đầy đủ |
| 4.2.3 Vote-escrow/Capping | Đủ một phần | Có phân bố VP để thiết kế đầu vào | Lock history, hàm decay, cap theo ví/chủ thể/đại biểu và phản ứng chia ví chưa quan sát |
| 4.3 Thành công/chi phí/Gini/độ trễ | Đủ một phần | Gini/HHI của ví tham gia, trễ bỏ phiếu và một số timestamp thực thi | Xác suất tấn công cần mô phỏng sau; cost curves, queue/time-lock, eligible-population Gini chưa đủ |
| 4.4 Độ nhạy | Đủ một phần | Có thể tách tham số đã hiệu chỉnh khỏi tham số giả định | Chưa chọn khoảng số tùy ý hoặc chạy Monte Carlo; cần căn cứ miền tham số kinh tế/hành vi |
| 4.5 Risk Simulator | Đủ một phần | CSV có provenance, flags và các mức đủ điều kiện để thiết kế hợp đồng đầu vào | Công cụ phải chặn/ghi rõ các đầu ra thiếu rule/cost/identity; chưa lập trình ứng dụng |

**Time-lock:** tiếp tục phân biệt khóa tài sản trước snapshot với trì hoãn thực thi sau biểu quyết. Dữ liệu mới chưa khôi phục đủ queue/cancel để hiệu chỉnh thời gian chờ hoặc xác suất can thiệp. Không tự biến nó thành kịch bản riêng ngoài đề cương; có thể đặc tả như lớp thực thi với giả định công bố rõ khi người dùng yêu cầu bước mô hình.

## 9. Tiêu chí đủ điều kiện và giới hạn của con số 1.264

`eligible_tally_reconstruction` yêu cầu khớp số phiếu, tổng VP, từng option và không còn phiếu pending. Các kiểm tra choice, tổng component, số strategy và cửa sổ phiếu đều đạt trên toàn bộ dữ liệu tải về. Vì vậy 2.850 là khả năng tái dựng **tally Snapshot**, không đồng nghĩa tất cả là đề xuất binding hay đã thực thi.

`eligible_historical_outcome_conditional_on_code_version` bổ sung: có metadata/ngưỡng Governance, thuộc nhóm đã đóng ở bản lưu cũ, snapshot time hợp lệ, hàm mã lịch sử hỗ trợ, kết quả tính tương thích nhãn chính thức và không mắc phụ thuộc ngân sách grant chưa tái dựng. Có 1.264 trường hợp; bỏ poll/draft còn 1.006 binding. Đây là **tập có điều kiện**, không phải bằng chứng production chạy đúng commit đó.

`eligible_strict_production_replay` hiện luôn False vì chưa xác minh deployment/version thực dùng. Đây là giới hạn xác nhận, không có nghĩa các tally hoặc toàn bộ dữ liệu quan sát đều sai. Các trường hợp ngoài mẫu không bị xóa; lý do được giữ ở `unresolved_issues.csv`.

Mọi chỉ số mô tả ví tham gia phải dùng mẫu số tương ứng. Không dùng số ví trong members làm eligible population lịch sử; không cộng VP của cùng ví qua nhiều proposal thành tài sản; không cộng Delegated VP thêm lần nữa vào Total VP.

## 10. Tái lập, kiểm chứng và công việc tiếp theo

Đã kiểm tra lại: uniqueness, khóa ngoại, sự tồn tại toàn bộ khóa cũ, choice mapping, component sum, chiến lược, thời gian, đối soát tổng/từng option, SHA-256 mọi phản hồi và **43 file nguồn cũ không thay đổi**. `validation.json` ghi từng phép kiểm tra. Không có dữ liệu giả được tạo để làm đầy trường.

Đã phát lại chuỗi chuẩn hóa hoàn toàn offline: **11 file dữ liệu trọng yếu cho SHA-256 giống nhau**, ghi tại `replay_verification.json`. Bước nối nguồn block dùng chế độ đọc số thực round-trip để tránh thay đổi chữ số cuối khi đọc/ghi CSV nhiều lần.

Tái lập chuẩn hóa từ phản hồi đã lưu, không cần gọi mạng:

```powershell
python data_enrichment/build_dataset.py
python data_enrichment/build_supporting.py
python data_enrichment/finalize.py
python data_enrichment/write_report.py
```

Các script thu thập dùng cache theo request và giữ cả lỗi. Tái chạy với cache là phát lại bộ bằng chứng này, không có nghĩa đã lấy ảnh chụp mạng mới. Một đợt thu thập mới cần thư mục chạy riêng; không xóa cache để ghi đè chứng cứ hiện tại. `source_log.csv` cho biết truy vấn, URL, thời điểm, body gốc và checksum.

Ưu tiên kỹ thuật tiếp theo:

1. Rà 391 status mismatch và lịch sử triển khai/điều chỉnh thủ công; xác nhận rõ phiên bản rule của mẫu Baseline trước khi tuyên bố tái lập production. Có 382 trường hợp đã có dấu vết trường quản trị để bắt đầu truy vết.
2. Tìm nguồn archive/event thực sự lưu các phiếu đã bị thay thế của 20 proposal active; chưa dùng tally cuối kỳ thay cho ảnh chụp tháng 4. Giữ riêng 975 chênh lịch sử và 5 bản ghi chưa định danh đầy đủ.
3. Xác minh UUID/Type/threshold của 129 Snapshot bằng nguồn quản trị lưu trữ; hiện đã có Snapshot metadata và UUID từ nội dung, API trực tiếp không tìm thấy.
4compound. Khôi phục số dư toàn bộ eligible wallets và edges ủy quyền tại block, gồm mapping Polygon và phiên bản strategy, nếu mục tiêu là hiệu chỉnh toàn DAO thay vì tác tử đã tham gia.
5. Xác minh đơn vị/token của NFT/rental, bổ sung thanh khoản theo thời gian, chi phí vay và sự kiện queue/execute/cancel. Không suy giá mua đủ VP từ vài giao dịch thị trường.
6. Khi được yêu cầu chuyển giai đoạn mô hình, chọn mẫu có cờ rõ ràng, giữ tập hiệu chỉnh và kiểm chứng riêng, rồi mới xây Baseline, phòng thủ và phân tích độ nhạy. Không chạy ABM trong lần bổ sung dữ liệu này.
'''
report=report.replace('4compound.','4.')
(ROOT/'BAO_CAO_BO_SUNG_DU_LIEU.md').write_text(report,encoding='utf-8')
readme='''# Bộ bổ sung Decentraland DAO

Đọc BAO_CAO_BO_SUNG_DU_LIEU.md trước khi dùng. File ở gốc là cohort proposal tạo trước 01/05/2023 UTC; recent/ là cohort tạo từ ngày đó. Phiếu của proposal cuối tháng 4 có thể được gửi trong tháng 5; đừng dùng chúng cho ảnh chụp tháng 4.

votes_recovered.csv chứa tất cả phiếu truy xuất của cohort, gồm cả phiếu có đối ứng cũ. Chọn is_new_wallet_proposal_vs_legacy để lấy khóa mới; giữ vote_version_conflicts.csv riêng. Không nối chồng raw cũ với file mới để cộng VP.

Các cột *_json giữ cấu trúc nguồn. source_raw_file và các đường dẫn nguồn đều tương đối với data_enrichment/, kể cả khi bảng ở recent/. _utc là ISO 8601; Unix timestamps là giây. source_log.csv lưu request và checksum; raw_downloads giữ nguyên body, có file không phải JSON dù tên cache kết thúc .json.

Hãy dùng các cờ trong proposal_reconciliation_updated.csv đúng ý nghĩa: tally Snapshot, outcome có điều kiện phiên bản mã, và strict production là ba mức khác nhau. Không dùng eligible_tally như cờ đã thực thi.

Chuẩn hóa lại offline từ workspace:

```powershell
python data_enrichment/build_dataset.py
python data_enrichment/build_supporting.py
python data_enrichment/finalize.py
python data_enrichment/write_report.py
```

Python cần pandas, numpy, requests. Mã thu thập: enrich.py (HTTP/cache/log), discover.py (schema/pilot), collect.py (proposal/vote), rule_sources.py (lịch sử mã), extra_sources.py (orphan/NFT/rentals), block_recovery.py và retry_blocks.py (RPC), finish_sources.py (kiểm tra bổ sung). economic_execution.py giữ thử nghiệm ban đầu, có các batch vượt giới hạn đã thất bại; không dùng nó thay cho block_recovery.py. Các lần thất bại được giữ nhằm minh bạch giới hạn nguồn.

Giá thị trường, sổ lệnh và số tiền xin cấp không phải chi phí mua đủ VP hoặc private payoff. Chưa xác minh đơn vị giá NFT/rental cho từng giao dịch nên giữ integer nguyên gốc. Members/edges công bố là mẫu hiện tại chọn từ ví từng bỏ phiếu, không phải tổng thể eligible ở snapshot lịch sử.

Không có mô hình ABM hoặc mô phỏng tấn công được thực hiện trong bộ này.
'''
(ROOT/'README.md').write_text(readme,encoding='utf-8')
print('Report saved:',ROOT/'BAO_CAO_BO_SUNG_DU_LIEU.md')
