# Từ điển dữ liệu và mẫu số

| Trường/bảng | Định nghĩa, đơn vị, quy tắc thiếu |
|---|---|
| id, wallet, vote_id | ID proposal Snapshot, địa chỉ chuẩn hóa chữ thường, ID thông điệp phiếu |
| start/end/created | Unix seconds UTC; chuỗi nguồn giữ ISO UTC. Không dùng dữ liệu proposal chưa đóng làm lịch sử |
| threshold | T, đơn vị VP, không phải tỷ lệ tham gia toàn DAO |
| vp, weights | VP tổng hợp hợp lệ của ví trong snapshot; không cộng strategy lần thứ hai |
| delegated_vp | Thành phần strategy tên delegation khi ánh xạ vị trí đầy đủ; null khi không nhận diện |
| personal_vp | vp-delegated_vp, phép tách theo API, không phải ledger quyền sở hữu token |
| choice | 1Yes, 0No, 2Abstain trong cards; normalized_votes giữ giá trị API gốc |
| evidence | A: ràng buộc triển khai lịch sử đủ mạnh theo V2; B: quy tắc bổ sung có mốc thời gian; C: ứng viên/chưa ràng buộc; D: không đủ dữ liệu. Không hạ chuẩn A |
| passed | Yes>No theo VP gốc và tổng min(vp,alpha*T) ở phiếuYes >=T |
| withdrawal | Kết quả thay đổi khi rút phiếu ví lớn nhất>=10% VP; cố định ví trước rút |
| Pivotal Rate | Số proposal withdrawal / toàn proposal hợp lệ có tổngVP>0, gồm cả proposal thất bại và không có whale |
| majority_wallet | top1>.5, chỉ tiêu tập trung VP gốc, không chứng minh thao túng |
| threshold_dependency | Full pass, whaleYes, tổngYes có giới hạn khi bỏ whale<T; kiểm tra đa số riêng |
| HHI | sum((vp_i/sumVP)^2); không thay đổi khi chỉ đổi alpha trên phiếu cố định |
| Gini | 2sum(i*x_sorted)/(n*sumVP)-(n+1)/n, gồm ví có phiếu VP 0 |
| Nakamoto | Số ví nhỏ nhất có tổngVP lớn hơn50%, dùng ngưỡng chặt |
| top1/top5 | Tỷ trọng VP gốc của ví lớn nhất/5 ví lớn nhất |
| pass_rate | Số proposal pass / M proposal; không đồng nhất normal pass rate |
| approved_retention | Số proposal vẫn pass / số proposal pass ởM0 |
| outcome_retention | Số kết quả pass/fail giữ nguyên / M |
| R | 1-PivotalRate_QC1/PivotalRate_M0; null nếu tỷ lệ cơ sở0 |
| L | Pass rate_M0-Pass rate_QC1, đơn vị phần tỷ lệ; .05 là5 điểm phần trăm |
| H1_score | .8*base_pivotal_rate-new_pivotal_rate; >=0 tương ứng mục tiêu20% khi baseline>0 |
| H2_proxy_score | .05-L trên toàn mẫu; không kiểm định H2 normal |
| MC CI | Khoảng sai số do seed trong môi trường cố định, không bao gồm bất định tổng thể DAO |

Không có nhãn normal đáng tin cậy. Ô thiếu là không xác định, không thay bằng0. T=0 là không có ràng buộc ngưỡng, vẫn cần đa số chặt. Tỷ lệ proposal bị chặn và giảm pivotality vì bị chặn được lưu riêng.
