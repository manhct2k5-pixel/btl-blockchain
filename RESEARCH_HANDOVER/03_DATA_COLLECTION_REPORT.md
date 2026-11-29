# Thu thập và kiểm tra dữ liệu

Thu được **2,856 đề xuất, 177,802 phiếu còn lưu và 8,695 địa chỉ ví**. Có 2,852 tally cuối đầy đủ, 1,782 đề xuất nhị phân có ngưỡng để đối chứng khám phá, **0 đề xuất đủ bằng chứng triển khai quy tắc lịch sử cho E1 chính thức**. Nguồn: `data/collection_manifest.json`, `tables/Data_Funnel.csv`.

Khoảng yêu cầu bắt đầu 2020-01-01 UTC; cutoff cố định **2026-12-01T03:11:01.068105+00:00**, trước lúc hoàn tất thu thập. Nguồn POST https://hub.snapshot.org/graphql, space snapshot.dcl.eth; GET https://governance.decentraland.org/api/proposals. Bộ sưu tập là một lần chụp API sống, không phải ảnh nguyên tử của toàn DAO. Chỉ có phiếu còn được API lưu khi truy xuất và created không vượt cutoff.

Đề xuất phân trang 1.000; phiếu 1.000/trang, nhóm 32 proposal, alias 5 truy vấn/request; Governance 100/trang đến trang cuối ngắn. 5 lần thử/request, timeout 60s, backoff, cache theo URL/payload; raw được lưu trước xử lý, source_log chứa HTTP status, thời gian, query và SHA-256. `vote_pagination.csv` kiểm tra từng trang; tổng source vote count đều khớp khi thu thập. Chuẩn hóa địa chỉ lowercase; latest theo (created,id), một phiếu/proposal/ví; giữ nguyên raw. Không giả lập lịch sử bị thiếu.

2020 không có bản ghi trong space này; báo cáo chính thức ngày 16/06/2021 nói về ba tuần sau khi tích hợp Snapshot. Điều này hỗ trợ phân biệt hệ thống trước đó, không chứng minh năm 2020 không có quản trị. Chưa phục hồi dữ liệu Aragon 2020. Các năm 2024–2026 được lấy thật và không bị áp nhãn xác minh bằng catalog 2023.

Phễu và thống kê năm: `tables/Data_Funnel.csv`, `tables/Annual_Statistics.csv`. Snapshot block là số block nguồn, không tự đổi thành thời gian khi chưa có block header. VP strategy có trong raw; delegated_share chỉ dùng strategy delegation tường minh. Không suy diễn mạng chủ sở hữu, lịch tái ủy quyền hoặc thực thi từ một nhãn passed. Nguồn hiện tại có trạng thái enacted/enacting_tx trong governance raw; chưa chứng nhận receipt blockchain.

Mọi bản ghi bị loại formal vẫn giữ trong raw và bảng Concentration_Metrics cùng exclusion_reason. `data/checksums_collected.json` đối chiếu toàn bộ bộ mới; không nối cộng phiếu với data_enrichment cũ.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
