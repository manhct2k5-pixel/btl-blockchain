# 4.2.1. Baseline Token-Weighted Voting

Mục này xây dựng cơ chế đối chứng theo trọng số quyền biểu quyết để kiểm tra sự kết nối giữa tác tử, trạng thái phiếu và quy tắc thông qua. Giữ cơ chế có căn cứ trong dữ liệu giúp các nghiên cứu tiếp theo phân biệt thay đổi do thiết kế trọng số với sai khác do mã xử lý hoặc điều kiện đầu vào. Việc chọn cơ chế đối chứng không khẳng định đây là phương án tối ưu hay có khả năng chống thao túng.

### Tổng hợp VP và quy tắc thông qua

Với đề xuất j và lựa chọn k, tổng trọng số là:

$$
S_{jk}=\sum_{i\in B_j}w_{ij}\mathbf 1\{c_{ij}=k\},
$$

trong đó B_j là tập ví có phiếu cuối hợp lệ và w_ij là Total VP tại snapshot tương ứng. Một ví chỉ có một phiếu hiện hành trên từng đề xuất. Khi thay phiếu, đóng góp cũ bị loại trước khi thêm vào lựa chọn mới; số phiếu không tăng. Các nguồn điểm và delegation đã nằm trong Total VP nên không được cộng thêm lần nữa.

Đây là trọng số VP từ nhiều strategy, không đơn thuần trọng số MANA. Danh sách choices giữ riêng từng proposal, gồm abstain hoặc invalid khi có. Sau tổng hợp, outcome được xác định bằng Governance ứng viên đúng phiên bản, ngưỡng và phép chiếu nhãn. Cách cộng trọng số, điều kiện thông qua, trạng thái quản trị quan sát và thực thi là bốn lớp khác nhau.

### Kiểm chứng lịch sử

Chế độ A dùng B binding gồm 1.023 đề xuất, 63.662 phiếu và 6.004 ví từng tham gia, được chọn trước khi lọc theo khớp outcome. Module cộng lại các phiếu cuối và gọi lõi Baseline đã có trong workspace, không thay bằng công thức nhị phân tự tạo.

**Bảng 4.2. Đối chiếu cơ chế trên mẫu B binding**

| Chỉ tiêu | Kết quả | Phạm vi |
| --- | ---: | --- |
| Tally, count và outcome trùng Baseline | 1.023/1.023 | Kiểm cơ học và quy tắc ứng viên |
| Outcome khớp nhãn quản trị | 1.016/1.023 | Khoảng 99,32%, không là xác suất thành công |
| Không khớp nhãn | 7 | Giữ nguyên để phân tích giới hạn |
| Khoảng trống DEFAULT | 49 | Không loại khỏi mẫu |
| Cờ ngân sách chưa xác minh | 10 | Tách khỏi tally |

Nguồn: BASELINE_METRICS, HISTORICAL_MISMATCHES và SUMMARY của module 4.2.1, đối chiếu BASELINE_VALIDATION và nguồn phiếu đã kiểm. Đơn vị đếm là đề xuất. Các nhóm cờ có thể chồng nhau.

Outcome tính lại gồm 412 ACCEPTED, 606 REJECTED và năm FINISHED. Khớp toàn bộ Baseline cho thấy tính nhất quán của cơ chế với lõi ứng viên, không tự chứng nhận phiên bản production. Bảy khác biệt với nhãn quản trị không được sửa bằng cách thay công thức hoặc loại đề xuất. DEFAULT, deployment và lớp ngân sách tiếp tục là giới hạn đã công bố ở Chương 3.

### Kết nối quyết định tác tử

Chế độ B giữ nguyên luật 4.1.2, từ utility và epsilon tới lịch thông tin và nguồn lực chung. Module cơ chế nhận phiếu sau khi tác tử tự chọn và commit; nó không thay thế sở thích hoặc tạo hành động để ép outcome.

Fixture chuẩn có bốn tác tử tổng hợp, hai proposal và chín lượt quyết định. Trace và view giống phiên bản không có adapter cơ chế. Có ba phiếu cuối sau ba bỏ phiếu lần đầu, một thay, hai giữ và ba chờ. Đây là kiểm thử phần mềm với tham số giả định, không là bằng chứng hành vi ví thật.

**Bảng 4.3. Kết quả fixture tổng hợp**

| Proposal kiểm thử | Vector VP cuối | Phiếu cuối | Threshold | Outcome |
| --- | --- | ---: | ---: | --- |
| SYNTHETIC_BINARY | [10,3] | 2 | 10 VP | ACCEPTED |
| SYNTHETIC_MULTI | [6,0,0] | 1 | 5 VP | ACCEPTED |

Nguồn: cấu hình và trace 4.1.2 được giữ cố định, MODE_B_FINAL_BALLOTS và BASELINE_METRICS của 4.2.1. Mọi quyền, VP, sở thích, niềm tin và lịch ở bảng là giả định kiểm thử.

### Chỉ tiêu và cách sử dụng

Module xuất tổng VP, vector theo choice, số ví, phân vị VP, Gini, HHI và tỷ trọng top-k của người đã bỏ phiếu. Một đề xuất lịch sử có tổng VP bằng 0 nên các chỉ tiêu tập trung được để không xác định. Không lấy số ví tham gia chia cho registry 6.004 để gọi là tỷ lệ tham gia toàn DAO.

Hòa dẫn đầu raw và khoảng cách có dấu giữa VP winner với ngưỡng được lưu, nhưng không đồng nhất raw tie với mọi quy tắc hòa nội bộ. Mẫu lịch sử không có hòa raw dương hoặc winner bằng đúng threshold; các trường hợp biên được kiểm bằng fixture. Không tự chọn tỷ lệ phần trăm để phân lớp sát ngưỡng.

Khi có lịch thay phiếu tổng hợp, ghi outcome trước/sau lô có replacement. Fixture chuẩn có một thay phiếu nhưng lô đó không đổi outcome; kiểm thử riêng có trường hợp đổi từ ACCEPTED sang REJECTED. Đối với lịch sử retained votes, số lần thay và tác động chưa xác định, không được ghi bằng 0. Liên kết S1/S2/S3 của Chương 3 chỉ kiểm nguồn gốc và giữ loại cận, không tính lại hoặc coi margin VP là chi phí tiền.

### Điều kiện dùng làm đối chứng

Cấu hình gốc và hash được lưu để giữ quần thể, VP, sở thích, ngân sách, lịch, thông tin và giả định khi nghiên cứu cơ chế khác. So sánh cơ học giữ phiếu rồi thay trọng số khác với so sánh có phản ứng, nơi tác tử đánh giá lại dưới cơ chế mới. Hai thiết kế phải báo riêng.

Giao diện tách WeightPolicy khỏi OutcomePolicy nhằm mở rộng có kiểm soát. Tuy nhiên, ngưỡng VP và Governance hiện tại không tự phù hợp với một đơn vị trọng số khác; adapter hiện vẫn chuyên Token identity. Trước mở rộng cần định nghĩa đơn vị, điều kiện thông qua, giới hạn quyền và cách hành vi phản ứng, rồi kiểm tích hợp tương ứng.

Các kiểm cuối đạt 31 bài cơ chế, 33 khởi tạo, 49 hành vi và 45 Baseline chuẩn bị; 11 tệp kết quả tái lập giống byte. Kết quả lịch sử là kiểm cơ học, kết quả tổng hợp là kiểm phần mềm; chưa có kiểm định utility thực nghiệm hoặc đánh giá phòng thủ. Nhiệm vụ này không triển khai QV, escrow/capping, hành vi tấn công, Monte Carlo hoặc phân tích độ nhạy.

Nguồn kiểm chứng: [dữ liệu đã đối soát](../../../data_enrichment/README.md), [Baseline chuẩn bị](../../../baseline/BASELINE_RESULTS.md), [catalog phiên bản](../../../baseline/RULE_CATALOG.json), [luật hành vi giữ nguyên](../../behavior/BEHAVIOR_MODEL.md), BASELINE_METRICS.csv và VERIFICATION.json của mục này.
