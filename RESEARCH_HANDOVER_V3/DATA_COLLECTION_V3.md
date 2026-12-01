# Thu thập và kiểm toán dữ liệu

| indicator                  | value                     |
|:---------------------------|:--------------------------|
| raw_proposals              | 2856                      |
| raw_votes                  | 177802                    |
| governance                 | 2702                      |
| duplicate_wallet_proposals | 0                         |
| min_created_utc            | 2021-05-24T15:29:03+00:00 |
| max_created_utc            | 2026-11-27T20:27:22+00:00 |
| final_vp_votes             | 177740                    |
| pending_vp_votes           | 62                        |

Khoảng thu thập kế thừa: 2020-01-01T00:00:00+00:00 đến 2026-12-01T03:11:01.068105+00:00. Bản chụp truy xuất được bắt đầu ở2021; không có phiếu 2020 trong Snapshot space đã truy vấn. Aragon2020 có bằng chứng địa chỉ từ V2, chưa khôi phục đủ người bỏ phiếu. Không suy ra DAO không có biểu quyết2020.

V3 đã bổ sung bản chụp mới của diễn đàn POI, Governance100 đề xuất mới nhất, metadata DOI, giao thức ODD, metadata Ahmed và commit kho tái lập. SOURCE_REFRESH_V3 lưu9 yêu cầu mới. Mạng sandbox chặn lần đầu; log ban đầu vẫn được giữ và đã truy vấn lại sau khi được cho phép. Không tự nâng cấp A/B từ HTTP200 hoặc khớp kết quả.

Chọn mẫu: giữ nguyên1782 proposal nhị phân đủ điều kiện của V2; chỉ133 cấp B vào replay bổ sung. Cấp A=0. Không loại mismatch trạng thái hành chính để làm đẹp accuracy. Grant vẫn chủ yếu cấp C vì chưa gắn cấu hình triển khai lịch sử và điều kiện ngân sách; không thêm vào replay B. Các loại không tương thích QC1 không được gán quy tắc nhị phân.

data/normalized_votes_v3.csv.gz lưu ID phiếu/proposal, địa chỉ, thời điểm, lựa chọn, VP tổng, thành phần ủy quyền/cá nhân nếu ánh xạ được, snapshot block và strategy. Tổng VP không cộng thêm delegated_vp. VP_COMPONENT_AUDIT lưu độ phủ ánh xạ và đối chiếu tổng thành phần; tất cả phiếu thuộc1782 cards có vp_state=final. 62 phiếu pending của dữ liệu thô không phải bằng chứng VP đã chốt.

DATA_INPUTS.json giữ SHA256 các nguồn thô và cards. Bundle kèm bản nén đầu vào, đặc trưng quá khứ và nguồn mới, không cần tải lại mạng để tái lập kết quả cơ học. Truy xuất mới nhất không có nghĩa mọi cấu hình/thành phần lịch sử đã được đối chứng on-chain.
