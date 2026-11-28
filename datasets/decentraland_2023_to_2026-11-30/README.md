# Decentraland DAO: dữ liệu thực từ 2023 đến 30/11/2026

Bộ dữ liệu được tải trực tiếp từ Snapshot Hub GraphQL và Decentraland Governance API ngày 30/11/2026. Phạm vi là các đề xuất tạo từ **01/01/2023 00:00 UTC** đến **30/11/2026 16:55 UTC (23:55 giờ Việt Nam)** và các phiếu còn được nguồn cung cấp, gửi không muộn hơn mốc chốt này.

## Dữ liệu đã lấy

| Năm tạo đề xuất (UTC) | Số đề xuất |
|---|---:|
| 2023 | 686 |
| 2024 | 348 |
| 2025 | 132 |
| 2026 đến mốc chốt | 54 |
| **Tổng** | **1.220** |

Có **110.825 phiếu**, **4.417 địa chỉ ví khác nhau**, **1.217 bản ghi Governance** ghép được với đề xuất. Có **4 đề xuất mới** so với hai cohort trong `research/data_enrichment/`. Bộ này là bản thu thập lại toàn bộ phạm vi từ 2023, không phải 1.220 đề xuất mới. Không cộng chồng hai bộ dữ liệu vì có phần trùng nhau.

Đề xuất mới nhất nguồn trả về tạo ngày 27/11/2026 lúc 20:27:22 UTC; phiếu mới nhất gửi ngày 30/11/2026 lúc 12:23:04 UTC. Những ngày không có bản ghi được giữ đúng như nguồn trả về.

## Các tệp

- `proposals.csv`: metadata, lựa chọn, snapshot block, trạng thái, scores nguồn, số phiếu nguồn và số đã tải, đường dẫn nguồn.
- `votes.csv`: ID phiếu, đề xuất, ví, lựa chọn (chỉ số bắt đầu từ 1), VP, thành phần VP, thời gian, trạng thái và tham chiếu phản hồi gốc.
- `proposals.json`, `votes.json`: cấu trúc JSON giữ các trường cần cho phân tích; `raw/` giữ nguyên byte phản hồi HTTP.
- `governance.json`: bản ghi quản trị ghép được. Thiếu bản ghi giữ nguyên là thiếu, không suy ra trạng thái.
- `new_proposals_vs_existing.csv`: bốn đề xuất chưa xuất hiện trong bộ dữ liệu cũ.
- `source_log.csv`: request, URL, thời gian tải, trạng thái HTTP, đường dẫn phản hồi và SHA-256.
- `vote_pagination.csv`: nhóm đề xuất và từng trang phiếu đã tải.
- `collection_config.json`, `MANIFEST.json`, `STATUS.json`: phạm vi, số đếm và trạng thái hoàn thành.
- `VALIDATION.json`: kết quả kiểm tra toàn vẹn dữ liệu sau thu thập.
- `results/`: đầu ra so sánh cơ chế, bảng loại trừ, thông số và biểu đồ HTML mở được offline.

Nguồn chính:

- https://hub.snapshot.org/graphql — space `snapshot.dcl.eth`.
- https://governance.decentraland.org/api/proposals — trạng thái quản trị quan sát tại thời điểm tải.
- https://github.com/snapshot-labs/snapshot-docs/blob/master/tools/api/README.md — tài liệu Snapshot API.

## Chạy so sánh trên dữ liệu này

Từ `D:\BTL_Blockchain`, dùng môi trường Python đã cài thư viện dự án:

```powershell
python tools/run_dao_dataset.py --data datasets/decentraland_2023_to_2026-11-30
```

Hoặc chạy `RUN.ps1` trong thư mục dữ liệu. Đổi trần Capping bằng:

```powershell
python tools/run_dao_dataset.py --data datasets/decentraland_2023_to_2026-11-30 --cap-vp 50000
```

Mỗi lần chạy ghi lại `results/` với tham số và hash đầu vào/mã nguồn trong `RUN_MANIFEST.json`. Dữ liệu thô không bị sửa. Lệnh dùng hàm chứng nhận căn bậc hai `radical_sign` và chính sách `CappingWeightPolicy` từ mô hình nghiên cứu hiện có.

**Quy tắc thí nghiệm được khai báo:** giữ nguyên lựa chọn của mỗi ví; TW dùng VP, QV dùng căn bậc hai VP theo ví, Capping dùng `min(VP, cap)` theo ví. Yes phải lớn hơn No mới được chấp nhận; hòa bị từ chối; Abstain không cộng vào bên nào; không áp quorum hay ngưỡng Governance lịch sử. Chỉ xét đề xuất kiểu `basic` hoặc `single-choice` với Yes/No và tùy chọn Abstain. Các lựa chọn như Invalid question/options, For/Against hoặc nhiều phương án được loại nguyên đề xuất để tránh tự suy diễn ngữ nghĩa.

**Kết quả chạy với cap = 100.000 VP:** 795 đề xuất đủ điều kiện, 425 đề xuất bị loại (423 do ngữ nghĩa lựa chọn, 2 chưa đóng/chưa có điểm cuối cùng). Bảng `proposal_audit.csv` ghi lý do cụ thể.

| Cơ chế | Chấp nhận | Từ chối | Đổi outcome so với TW theo cùng quy tắc |
|---|---:|---:|---:|
| TW | 519 | 276 | 0 |
| QV | 527 | 268 | 32 |
| Capping 100.000 VP | 534 | 261 | 43 |

Mở `results/comparison.html` để xem biểu đồ. Đây là **so sánh cơ học trên phiếu thực** với quy tắc giả định công khai. Kết quả không phải trạng thái quản trị thực tế, xác suất tấn công hoặc bằng chứng DAO từng áp dụng QV/Capping.

Trang báo cáo có nhãn tiếng Việt, thanh ngang ghi số lượng và tỷ lệ, giải thích ba cơ chế và nút chọn TW/QV/Capping để đọc diễn giải. Phần thay đổi tách riêng hai chiều từ chối → chấp nhận và chấp nhận → từ chối, số giữ nguyên, tổng số đảo kết quả và chênh lệch ròng. Ví dụ giả định nằm trong phần mở rộng; có nút in báo cáo và liên kết tới CSV/manifest. Trang mở trực tiếp, không cần mạng. Khi chạy lại lệnh, giao diện này được tạo lại tự động.

## Thu thập lại hoặc cập nhật

Để tiếp tục cùng lần tải nếu mạng bị ngắt, giữ nguyên thư mục và chạy:

```powershell
python tools/collect_dao_live.py --output datasets/decentraland_2023_to_2026-11-30
```

Collector đọc lại các trang thành công đã lưu, giữ mốc chốt cũ. Để lấy tới một thời điểm mới, dùng **thư mục đầu ra mới**, không tái sử dụng cache của ngày cũ:

```powershell
python tools/collect_dao_live.py --output datasets/decentraland_2023_to_NEW_DATE
```

Không truyền `--cutoff` thì mốc chốt là thời gian UTC bắt đầu lần thu thập. Các request có retry và giới hạn tốc độ; HTTP/GraphQL lỗi được ghi log, không được coi là trang dữ liệu thành công.

## Dùng cho mô phỏng hành vi/tấn công

Có thể đọc hai CSV hoặc hai JSON để dựng phân bố VP, lựa chọn và nhóm ví theo đề xuất. Bộ dữ liệu này có lệnh chạy so sánh riêng ở trên; trang Dữ liệu DAO của ứng dụng hiện đọc bộ lịch sử cố định trong `research/`, không tự nạp thư mục này. Không nhập `proposals.json` hoặc `votes.json` vào ô nhận `dao-risk-request-v1` của giao diện.

Để chạy mô phỏng tấn công qua service hiện có, cần thêm cấu hình quyền tại snapshot, chủ thể kiểm soát ví, ngân sách, utility, thông tin và lịch hành động. Những trường này không suy ra từ phiếu công khai. Service giới hạn 100 ví/chủ thể mỗi request; không cắt lấy 100 ví rồi gọi đó là toàn bộ đề xuất. Vote-escrow cần số dư MANA/lịch sử khóa có nguồn riêng, không quy đổi VP thành MANA.

Snapshot giữ các phiếu hiện còn truy xuất được; bộ này không phục hồi đầy đủ phiếu đã thay thế/xóa. Một ví không đồng nghĩa một người. Hai API được gọi nối tiếp, không phải ảnh chụp đồng thời tuyệt đối. VP công khai có thể đã gồm các chiến lược/ủy quyền: không cộng ủy quyền hiện tại thêm lần nữa.
