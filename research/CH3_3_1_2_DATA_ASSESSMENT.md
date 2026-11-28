# Đánh giá dữ liệu cho mục 3.1.2

Ngày rà soát: 18/11/2026. Chỉ đọc dữ liệu đã có, không chạy lại các script thu thập/chuẩn hóa. Không tạo số chi phí, ngân sách hoặc mức hối lộ giả. Có tra tài liệu kỹ thuật sơ cấp để làm rõ khái niệm snapshot và flash loan, không cập nhật dữ liệu thị trường.

## 1. Phạm vi và cách kiểm tra

Đã kế thừa đủ năm file 3.1.1, các báo cáo Baseline/bổ sung, metadata strategy và mã nguồn liên quan. Đọc toàn bộ bản ghi của 10 bảng kinh tế/phụ trợ dưới đây bằng CSV, kiểm schema và xác định thời kỳ, đồng tiền, cờ đơn vị và provenance. Đối chiếu các script build_supporting.py, economic_execution.py, extra_sources.py, finish_sources.py bằng cách đọc, không import hoặc thực thi chúng vì có lệnh ghi/thu thập.

Đọc thêm chuỗi MANA-USD cũ, cấu hình strategy của 1.841 proposal lịch sử và hợp đồng đầu vào Baseline. Mọi số lượng dưới đây là đếm bản ghi nguồn, không phải kết quả mô phỏng hoặc số giao dịch tấn công.

Đã đối chiếu SHA phản hồi gốc của giá MANA, sổ lệnh, sales, rentals, members, delegation và financials theo provenance trong bảng. Bảng ngân sách và receipt/header thực thi được đối chiếu thông qua source_log.csv khi không có cột SHA trực tiếp. Hash chỉ chứng minh khớp phản hồi đã lưu, không chứng minh dữ liệu đủ bao phủ hoặc đúng về kinh tế.

## 2. Giá MANA

| Nguồn | Dữ liệu đã đọc | Dùng trực tiếp | Chỉ ước lượng một phần / không được suy |
|---|---|---|---|
| Decentraland/dao-delegation-replication-main/dao-delegation-replication-main/data/raw/MANA-USD.csv | 1.828 ngày từ 07/05/2018 đến 08/05/2023; 1.826 Close có giá trị | Giá theo ngày với đơn vị MANA-USD theo hồ sơ nguồn cũ; giữ hai Close thiếu | Giá ngày không phải giá mua khối lượng lớn, intraday hoặc phí vay; cần kiểm quy ước giờ đóng/có thể biết |
| data_enrichment/mana_usd_daily.csv | 1.297 ngày, 01/05/2023–17/11/2026; quote_currency=USD | Các trường open/high/low/close/volume và cờ nến, kèm nguồn/SHA | Không đủ cho lịch sử 2021–đầu 2023; nến 17/11 vẫn partial trong bản đã lưu, không sửa thành final theo ngày máy |

Hai nguồn chồng thời gian 01–08/05/2023, không phải hai quan sát độc lập để cộng/gộp tự động. Chưa nối hoặc thay thế nguồn trong nhiệm vụ này. Nếu nối sau, cần chốt nguồn ưu tiên, đối chiếu timestamp, cách điều chỉnh giá và sự khác biệt từng ngày.

Khi quyết định lúc đầu ngày hoặc trong ngày, Close cùng ngày là thông tin tương lai nếu chưa kết thúc nến. Giá trị cuối ngày có thể dùng mô tả sau kỳ, không dùng làm báo giá đã biết lúc t. Biến volume chưa đủ để suy độ sâu thanh khoản, lượng có thể mua hoặc chi phí tác động giá.

Chỉ có thể dùng giá MANA để quy đổi một lượng MANA đã được xác định đúng đơn vị. Chưa có căn cứ quy đổi toàn bộ VP gồm LAND, ESTATE, NAME, delegation và rental theo giá MANA.

## 3. Sổ lệnh

data_enrichment/mana_orderbook_observation.csv có 1.126 mức: 1.000 ask, 126 bid, cùng last_update_id=6075904260. Bản được lấy lúc 17/11/2026 09:59:31 UTC. price_usdt là USDT/MANA; quantity_mana là MANA. Thời điểm truy xuất không phải bằng chứng về độ trễ đồng bộ chính xác của từng lệnh.

Dùng trực tiếp được giá/khối lượng hiển thị trong ảnh này. Có thể mô tả chi phí quét một lượng nằm trong tổng độ sâu hiển thị, theo công thức C8, nếu ghi rõ đây là báo giá tĩnh ở thời điểm quan sát. Chưa tính hoặc xuất một kết quả đó trong nhiệm vụ này.

Không dùng ảnh này làm thanh khoản năm 2021–2023, không nhân tỷ lệ trượt giá quan sát hiện tại với VP lịch sử, không tự ngoại suy ngoài độ sâu lưu, không coi USDT tự động bằng USD. Thiếu lịch sử hủy lệnh/khớp lệnh, phí tài khoản, độ trễ, lệnh ẩn và phản ứng của thị trường.

## 4. NFT và thuê tài sản

| Nguồn | Dữ liệu thực có | Dùng trực tiếp | Chỉ được dùng có điều kiện / còn thiếu |
|---|---|---|---|
| nft_sales.csv | 6.866 bản ghi, 24/05/2021 00:23:03 đến 24/10/2026 16:33:35 UTC | ID, buyer/seller, timestamp, txHash, token/contract, price số nguyên gốc | Tất cả giữ cờ chưa xác minh currency/unit; chưa đổi ra MANA/USD |
| Phân nhóm sales | 5.220 parcel, 1.526 estate, 120 ens | Phạm vi loại tài sản đã truy vấn | ens trong kết quả truy vấn không tự chứng minh mọi loại NAME đều có cùng quyền; phải đối chiếu contract |
| land_rentals.csv | 251 bản ghi, startedAt từ 05/12/2022 14:29:11 đến 04/10/2026 17:18:59 UTC | lessor, tenant, contract/token, rentalDays, start/end, pricePerDay nguyên gốc | Toàn bộ còn cờ currency/unit; quyền VP của tenant/lessor phải kiểm độc lập |

NFT sales được phân trang cố định tại indexer block 26.434.053, rentals tại 26.434.054; cờ complete=True mô tả việc hoàn tất truy vấn đã chọn. Nó không chứng minh đầy đủ mọi marketplace, chain, hợp đồng hoặc quá trình giá. Kết quả sales chỉ lọc parcel/estate/ens; chưa có bảng giá wearables tương ứng.

Giá giao dịch lịch sử có thể cung cấp mẫu mô tả theo loại, thời điểm và đặc điểm sau khi xác minh token thanh toán/decimals/phí. Chưa đủ ước lượng giá mua đúng một tập tài sản còn chào bán ở snapshot hoặc giá bán lại với quy mô mục tiêu. Không lấy trung bình sales rồi nhân VP. Cần kiểm giao dịch có nhiều tài sản hoặc điều kiện riêng trước khi coi là một đơn vị so sánh.

MANA.decimals=18 trong một phản hồi đã lưu chỉ áp cho token được gọi, không giải mã tự động mọi price hoặc pricePerDay. Các CSV sales/rental không có trường payment token đã xác minh. Muốn quy đổi cần liên kết đúng protocol/contract/event tại thời điểm giao dịch, token trả, decimals và phí. Không tự chia tất cả số nguyên cho 10^18 rồi gọi là USD.

Tên strategy trong metadata là decentraland-rental-lessors. Đây là lý do phải kiểm kỹ phía nhận quyền; không suy cứ thuê LAND thì tenant có VP. Dữ liệu thuê chứng minh có quan sát hợp đồng thuê trong phạm vi truy vấn, chưa chứng minh tồn tại thị trường thuê VP hoặc quyền thuê cụ thể phù hợp j.

## 5. VP, tài sản và ủy quyền

| Nguồn | Phạm vi | Dùng được | Không suy ra |
|---|---|---|---|
| votes_recovered.csv và proposal_metadata.csv | 104.878 phiếu/1.841 proposal lịch sử; có block và strategies/params | VP phiếu, components, choices, thời gian, tên/params strategy | Chưa tái tính mọi số dư, scoring code version, mapping Polygon hoặc eligible universe |
| baseline/abm_inputs/vp_components.csv | 414.718 component trên C | Phân rã VP quan sát theo strategy/index/network | Không phải bảng số token hay giá vốn; không cộng vào total VP lần hai |
| member_current_observations.csv | 4.849 ví được nguồn chọn từ người từng vote, truy xuất 17/11/2026 | Số liệu published scores trong bản lưu | Không xác nhận số dư tại snapshot lịch sử, toàn bộ cộng đồng hoặc b_i(t) |
| delegation_current_observations.csv | 1.451 quan sát cạnh, cùng nguồn members | Quan hệ đã công bố trong bản lưu; có hai góc quan sát | Có thể lặp cạnh; không phải mạng lịch sử hoặc giá mua ủy quyền |

Metadata lịch sử có erc20-balance-of, erc721-with-multiplier, decentraland-estate-size, multichain, delegation, decentraland-wearable-rarity và decentraland-rental-lessors. Trong đó 242 proposal có strategy rental-lessors. Các hệ số LAND/estateSize 2.000 và NAMES 100 xuất hiện trong tham số quan sát. Không dùng các hệ số này làm giá hoặc suy chi phí tiền/VP cố định.

Delegation có strategy lồng nhau; multichain có thông tin Ethereum/Polygon. Tên và params đủ làm điểm bắt đầu kiểm quyền, chưa chứng nhận mã scoring đã chạy hoặc trạng thái từng chain/block. Phải tính Δw qua ánh xạ strategy và tránh chồng cùng tài sản ở sở hữu, delegation và rental.

Tài liệu [Snapshot strategies](https://github.com/snapshot-labs/snapshot-strategies) hỗ trợ nguyên tắc dùng snapshot trong scoring. Đây là tài liệu hiện tại để giải thích khái niệm, không thay chứng cứ lịch sử của proposal. Không dùng tài liệu Snapshot X để mặc nhiên mô tả cơ chế off-chain trong bộ dữ liệu này.

## 6. Ngân sách, tài chính và thực thi

| Bảng | Số dòng và nội dung | Phạm vi dùng | Giới hạn |
|---|---|---|---|
| financial_records.csv | 694 dòng công bố chi, nhiều nhãn token | Truy vết khoản công bố, đơn vị và nguồn | Chưa xác thực toàn bộ thanh toán; có mô tả không giải ngân; không cộng tổng như chi thật |
| grant_request_economics.csv | 1.118 dòng: 462 archive_2023, 656 current_api | Khoản xin cấp và cấu hình theo basis | Hai phiên bản có thể cùng proposal; requested size không phải payoff, ngân sách tác tử hoặc tiền đã nhận |
| budget_plan_observations.csv | 10 dòng: 2 archive_budgets, 8 current_budgets; 8 start_date khác nhau, 2023–2024 | Kế hoạch phân bổ treasury theo nguồn | Không phải số dư đúng lúc xét, không phải ngân sách b của bên tấn công |
| execution_observations.csv | 32 liên kết, 22 txHash duy nhất, receipt thành công trong mẫu đã lấy | Receipt/header, gas_used và effective_gas_price_wei nếu đầy đủ | Không phải giao dịch tấn công; không đếm nguyên phí 32 lần; chưa có queue/time-lock |

financial_records có nhãn DAI, USD, $USD, USDT, TOKEN, MANA, PYUSD, USDC và ETH. Các nhãn không tự đồng nhất. “TOKEN” chưa chỉ rõ một tài sản. Không lấy các bản ghi này để suy ngân sách riêng của ví hoặc mức trả cho người nhận hối lộ.

656 dòng current_api của grant_request_economics không có SHA riêng trong cột source_sha256 do script trỏ tới governance_collected.json, là file tổng hợp. Muốn truy về phản hồi gốc phải dùng khóa và các trang Governance trong source_log. 462 dòng archive có provenance theo bản archive. Không gọi tất cả 1.118 dòng là đã có hash phản hồi riêng từng bản ghi.

budget_plan và execution không có cùng schema SHA như các bảng giá; đã kiểm qua source_log cho các raw liên quan. execution có các file receipt/transaction/header riêng. Có thể tính gas bằng receipt theo ETH cho đúng giao dịch nếu xác định người trả và mục đích; chưa có giá ETH/USD và liên kết hành động đủ để biến đó thành chi phí tấn công USD.

## 7. Kết luận theo mức độ dùng

**Dùng trực tiếp được:** số lượng bản ghi, khóa, thời gian sự kiện, cờ chất lượng, giá MANA theo ngày đúng đơn vị và giới hạn biết trước, giá/khối lượng sổ lệnh tại thời điểm lấy, giá NFT/thuê nguyên gốc, VP/components, cấu hình proposal, receipt và tham số gas.

**Chỉ ước lượng được một phần sau khi bổ sung điều kiện:** báo giá mua một lượng MANA trong độ sâu ảnh hiện tại, phân phối giá NFT so sánh khi đã xác minh đồng/đặc điểm, chi phí thuê theo đúng hợp đồng, phí mạng của một giao dịch cụ thể. Nhiệm vụ này chưa ước lượng các hàm hoặc hệ số mới.

**Không phù hợp cho lịch sử nếu dùng nguyên trạng:** sổ lệnh 2026 như thanh khoản 2021–2023; members/delegation hiện lưu như trạng thái lịch sử; chuỗi giá mới bắt đầu 05/2023 để định giá 2021; NFT/rental chưa rõ đơn vị dùng thẳng như USD. Các quan sát sau quyết định không được dùng làm thông tin tác tử đã biết.

## 8. Tham số còn phải có nguồn hoặc giả định công bố

| Biến | Đơn vị, miền | Trạng thái hiện tại | Dữ liệu cần để hoàn thiện |
|---|---|---|---|
| b_i(t), b_i^c(t) | Tiền theo đồng; ≥0 | Chưa quan sát | Thanh khoản thực có, cam kết khác và quyền sử dụng |
| O,I,L,E theo lịch | Tiền lũy kế/khóa; ≥0 | Chưa có theo hành động | Giá thực thi, bảo chứng, giải ngân, repayment, receipt |
| P_l, R_l(z) | Tiền; ≥0 | Mới có dữ liệu thị trường một phần, chưa gắn hành động | Tập tài sản thật sự tiếp cận, mua/bán, phí, thanh khoản và khả năng thu hồi |
| F_trade, F_net | Tiền; ≥0 | Một số receipt có gas, chưa có toàn bộ phí hành động | Đồng trả, người trả, biểu phí lịch sử, giao dịch thành công/thất bại |
| F_loan, r_debt | Tiền; năm⁻¹ | Chưa có | Kênh vay, hạn mức, tài sản bảo đảm, kỳ hạn, lãi/phí lịch sử |
| F_hire | Tiền; ≥0 | Có giá nguyên gốc thuê, chưa đủ đơn vị/quyền | Token, decimals, quyền VP, phí và kỳ hạn |
| F_coord, C_effort | Tiền hoặc χ; ≥0 | Chưa quan sát | Chi phí dịch vụ/công sức và quy tắc định giá |
| O_own, r_alt | Tiền; năm⁻¹ | Chưa quan sát | Phương án thay thế khả thi, vốn tự có bị giữ, thời hạn |
| T_in, T_out | χ≥0, có điều kiện | Chưa có dữ liệu hối lộ gắn sự kiện | Hợp đồng thanh toán, cam kết, phản ứng của bên nhận, quy đổi đơn vị |
| D, xác suất rủi ro | χ≥0; xác suất [0,1] | Chưa quan sát đủ | Sự kiện, thẩm quyền, thiệt hại và phân phối có căn cứ |
| λ_i, H, tỷ giá và thời điểm quy đổi | χ/tiền; chân trời; tỷ giá dương | Chưa chốt | Thước đo utility, đồng tiền, nguồn tỷ giá và cách xử lý thời gian |
| Δw và F_technical | VP; ba trạng thái khả thi | Chưa xác minh đầy đủ từng kênh | Mã scoring/version, balances/quyền theo block/chain, chống đếm trùng |

Giá trị lợi ích B, niềm tin μ và mức cải thiện ε vẫn giữ trạng thái chưa định giá như 3.1.1. Không có số học chi phí nào thay việc xác minh các biến đó.

## 9. Kết luận sử dụng

Hiện chưa đủ dữ liệu để tính một chi phí tấn công tổng thể bằng USD cho proposal lịch sử. Có thể đặc tả lịch tiền, hàm chi phí trạng thái và miền khả thi theo các biểu thức B1–B4, C1–C11. Kết quả sau này phải gắn nhãn quan sát, ước lượng có điều kiện hoặc giả định, không gọi báo giá/ước lượng là chi phí thực tế đã phát sinh.

Khi xây mô hình hành vi sau, không dùng C chọn theo outcome làm tập kiểm định độc lập; không fit bằng validation/final hoặc dùng giá tương lai. Tra cứu khái niệm tài liệu kỹ thuật không khôi phục được giá, thanh khoản, quyền scoring hay ngân sách còn thiếu.
