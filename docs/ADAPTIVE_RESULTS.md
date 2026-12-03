# Kết quả nghiên cứu chính sách quản trị thích ứng

Ngày 02/12/2026. Đây là nhánh mở rộng, giữ nguyên dữ liệu và kết quả V3. Kết quả có triển vọng nhất về giảm phụ thuộc thật mà giữ quyết định lịch sử nằm ở **điều chỉnh ngưỡng Draft**, không phải bằng chứng Alpha tự tạo thêm hiệu quả. Tất cả con số dưới đây lấy từ các CSV trong artifacts/adaptive_governance; không chọn seed có lợi.

## Phương pháp và giới hạn toán học

Baseline luôn là M0 tại T0 lịch sử mỗi đề xuất. So sánh QC1 cùng T0, chỉ đổi T=beta*T0, và QC-T đổi cả T/alpha. Beta được chốt trước là 1,.95,.9,.85,.8,.75,.7,.6,.5. Backend tìm điểm gãy alpha chính xác bằng Fraction của cả kết quả đầy đủ và kết quả rút đúng whale; giữa hai điểm gãy, mọi quyết định cố định. Xuất toàn bộ ứng viên, kể cả bất lợi và các tầng HHI/số ví. Các điểm bổ sung .8 và sáu alpha cũ giúp trình diễn, không giới hạn tối đa 12 alpha. Đây là tìm kiếm chính xác theo alpha ở các beta đã chọn, không chứng minh tối ưu trên mọi beta hoặc mọi cơ chế.

Nếu bỏ whale Thuận khiến tổng Yes còn lại<T0 thì tổng min(VP, alpha*T0) của phần còn lại<=raw Yes còn lại<T0. QC1 cùng T0 không thể giữ qua mà loại phụ thuộc ngưỡng đó. Tương tự, QC1 không sửa thất bại đa số vì đa số vẫn dùng VP gốc. Trên phiếu cố định, một baseline đang qua và pivotal không thể trở thành vừa qua vừa không pivotal chỉ nhờ hạ alpha cùng T. Mức giảm pivotality khi đó đến từ chặn đề xuất hoặc thay đổi khả năng qua sau rút đối với các baseline đang trượt. Không đồng nhất giảm R với giảm phụ thuộc thật.

Ví dụ tính tay: Yes=[100,40,30], T0=100. Bỏ 100 còn 70<T0; mọi alpha cùng T0 đều không giúp phần còn lại qua. Nếu T mới=50, alpha=1, sau rút còn 70 và vẫn thắng No=0: có thể giữ qua mà bỏ phụ thuộc. Ví dụ này giải thích nguyên lý, không phải dữ liệu DAO.

## Kết quả lịch sử theo loại

| Loại và cơ chế | Beta | Alpha đại diện | R | L đpt | Chặn | Qua mới | Giảm phụ thuộc thật |
|---|---:|---:|---:|---:|---:|---:|---:|
| POI QC1 |1|.8|25%|1,5625|1|0|0|
| POI chỉ T |.9|1|50%|0|0|0|2|
| POI QC-T |.9|.8|75%|1,5625|1|0|2|
| Draft QC1 |1|≈.9856|0%|0|0|0|0|
| Draft chỉ T |.6|1|83,33%|0|0|0|5|
| Draft QC-T |.6|≈.9760|83,33%|0|0|0|5|
| Governance QC1 |1|≈.9856|0%|0|0|0|0|
| Governance chỉ T |.5|1|66,67%|−6,25|0|2|10|
| Governance QC-T |.5|≈.9712|66,67%|−6,25|0|2|10|

Các dòng là phương án tối đa R dưới L<=2 đpt trong từng họ, chưa mặc nhiên đạt R>=20%. Alpha là điểm đại diện đã kiểm tra của một vùng kết quả; không khẳng định duy nhất hoặc độ chính xác chính sách đến nhiều chữ số. File best_by_type.csv có cả ngân sách 5 đpt và 2 đpt. Khi hòa dùng ít chặn, ít qua mới, beta gần 1 và alpha đại diện lớn hơn; không dùng điểm tổng hợp. HHI/Top 1/Nakamoto của VP gốc không thay đổi khi chỉ đổi quy tắc; báo cáo chúng để mô tả dữ liệu.

**Draft đáng ưu tiên cho thử nghiệm tiếp theo:** T0=1 triệu, T mới 600 nghìn; pass 33/37 giữ nguyên 33/37; pivotal 6→1, tương đương R83,33%; 5 trường hợp giảm phụ thuộc thật, không chặn, không qua mới. QC-T trong bảng đạt đúng cùng các chỉ tiêu, nên chưa có giá trị thêm của trần alpha so với cách chỉ đổi T đơn giản hơn.

Nếu ưu tiên thay đổi quy tắc ít hơn thay vì tối đa R, các beta đã chốt cũng cho phương án Draft T=950.000 VP (beta .95): R33,33%, L0, không chặn/qua mới, giảm phụ thuộc thật 2 trường hợp; T=900.000 VP: R50%, L0, giảm phụ thuộc thật 3 trường hợp. Kiểm tra mô tả trên 13 đề xuất cuối kỳ của cả hai phương án này cho R0, L0; chúng chưa có độ ổn định thời gian tương tự beta.6. Đây là đọc độ nhạy sau tìm kiếm, không phải thay quy tắc xếp hạng đã chốt; bảng nằm trong draft_threshold_tradeoff.csv.

**POI:** T mới 450 nghìn giữ 57/64 đề xuất qua, pivotal 4→2. QC-T đạt R75% thay vì 50% nhưng cùng 2 trường hợp giảm phụ thuộc thật; phần R tăng thêm đến từ chặn 1 đề xuất. Không dùng R75% để khẳng định trần cải thiện thực chất hơn chỉ đổi T.

**Governance:** hạ T từ 6 triệu xuống 3 triệu làm pass 20→22, pivotal 15→5. L âm nghĩa tỷ lệ qua tăng 6,25 đpt, không phải không ảnh hưởng quyết định. Có 2 đề xuất mới qua, cần xem xét thay đổi chuẩn quản trị. Không che bằng cách làm tròn L âm thành 0.

**Toàn mẫu 133:** chỉ T với beta.5 cho R68%, L−1,504 đpt,0 chặn,2 qua mới,17 giảm phụ thuộc thật. QC-T beta.5/alpha.8 cho R72%, L−.752 đpt,1 chặn,2 qua mới, cũng 17 giảm phụ thuộc thật. L là số ròng nên phải luôn trình bày blocked và newpass riêng. Không lấy kết quả gộp để khẳng định phù hợp mọi loại.

R30–50% và L0–2 đpt là mục tiêu mong muốn, không phải tiêu chí để bỏ các dòng không đẹp. L âm được giữ và phân rã, các phương án QC1 không đạt R vẫn được công bố. Nhánh strict_no_new và blocked_rate là kiểm tra bổ sung đã chốt, không đổi giả thuyết H1/H2. Thiếu nhãn độc lập đề xuất bình thường nên L toàn mẫu vẫn chỉ là đại diện H2.

## Kiểm tra thời gian và mô phỏng độc lập

Chia từng loại theo start thành 2/3 đầu và 1/3 cuối. Chỉ tìm tham số trên phần đầu rồi áp nguyên sang phần cuối. Dữ liệu này đã được xem trong V3, nên không gọi là xác nhận độc lập chưa từng tiếp xúc.

| Loại chỉ T | Train/Test | Beta chọn từ train | Pivotal test | R test | L test | Chặn/Qua mới | Giảm phụ thuộc thật |
|---|---:|---:|---:|---:|---:|---:|---:|
| POI |42/22|.9|2→2|0%|0|0/0|0|
| Draft |24/13|.6|2→1|50%|0|0/0|1|
| Governance |21/11|.5|4→1|75%|−9,09 đpt|0/1|3|

POI không tái hiện lợi ích ở phần cuối. Draft giữ lợi ích với chỉ 2 baseline pivotal trong 13 mẫu test, nên độ chắc chắn còn thấp. Governance có thêm 1 đề xuất qua. Các kết quả bất lợi được giữ trong temporal_validation.csv.

ABM mở rộng dùng template của phiếu từng loại từ phần training: giữ vector VP, lựa chọn quan sát, số ví và tương quan giữa chúng. Không dùng 35 ví/12 triệu VP cho mọi loại. Phân bố HHI, Top 1, Nakamoto, số ví, VP, Yes share, T/VP tham gia được xuất trong empirical_training_profiles.csv. Đây là **ABM có điều kiện theo template thực nghiệm**, không mô hình V3 đã vượt cổng; không ước lượng được xác suất tham gia toàn DAO vì thiếu quần thể đủ điều kiện và VP khả dụng. Không cộng VP ủy quyền lần nữa.

Chạy 50 seed 2026..2075 và 50 seed 9000..9049,30 lượt/seed cho mỗi loại. Stress 27 điều kiện: giữ lại người tham gia .7/.85/1; lũy thừa VP .8/1/1.2 giữ tổng; phản ứng tham gia−.2/0/.2. Các mức stress là giả định chốt trước, không phải phân vị calibrated hay hành vi xã hội đã đo. Giữ cùng latent draws và rút cùng địa chỉ whale baseline; không thay danh tính khi tập tham gia khác. Chính sách được chọn trên lịch sử toàn mẫu nên ABM chỉ kiểm tra độ nhạy của ứng viên, không là xác nhận ngoài mẫu của chọn chính sách.

Draft chỉ T đạt hai cổng ở 27/27 điều kiện của cả hai bộseed; R bộ độc lập 25–100%, L−15,47 đpt đến 0,267 đpt. QC-T có kết quả gần tương đương; không kết luận alpha tạo thêm hiệu quả. L âm lớn ở vài stress đồng nghĩa phát sinh qua mới, phải xem số lượng riêng. POI chỉ T đạt 12/27 điều kiện bộthamchiếu và 9/27 bộđộclập; Governance 18/27 ở cả hai. Không ép mọi điều kiện thành công. Mỗi bảng còn có sốbaseline pivotal và tỷ lệseed đạt để tránh diễn giải R100% trên mẫu số quá nhỏ.

## Đề xuất thật

“DAO Committee Compensation”, Snapshot QmSoXxcKtYtLD4HwChdEAHnPQxh91ZW2REWWTYrTJWyHuc; nguồn https://governance.decentraland.org/proposal/?id=9e324210-e01d-11ec-8ad9-ab7454ba5993. Draft, T0=1 triệu, Yes 1.303.181,52 VP, No 0;whale 339.332,79 VP. Rút whale còn 963.848,73 VP: M0 trượt vì thiếu T0; chỉ T600 nghìn vẫn qua trước và sau rút. Đây là giảm phụ thuộc thật trên phiếu quan sát, không phải chính sách đã triển khai. Các phiếu, VP và danh tính không bị sửa. case_replays.csv chứa cả những trường hợp không được cải thiện và toàn bộ ứng viên chọn của mỗi loại. Ví dụ phụ thuộc mới DAOCommittee Process của demo cũ vẫn được giữ để so sánh tác dụng ngược.

## Nguồn và phạm vi

Registry V3 có 64 POI500 nghìn trong cửa sổ xác nhận 2025;37 Draft 1 triệu và 32 Governance 6 triệu trong cửa sổ từ báo cáo 07/02/2022 đến trước chuyển chế độ 2023. Đây là bằng chứng B, không phải A. Nguồn báo cáo https://decentraland.org/blog/project-updates/dao-committee-report-16-2 và tài liệu https://docs.decentraland.org/dao/dao/what-can-you-do-with-the-dao xác nhận ngưỡng theo loại; poll có ngữ nghĩa thăng cấp riêng nên không đánh đồng. Nguồn POI dùng registry và bản lưuforum 24018 của V3, không nâng cấp bằng chứng. Beta là đề xuất nghiên cứu trên các T0 này, không tuyên bố Decentraland đã áp dụng.

## Hàm ý để đưa vào slide

“Công cụ sàng lọc chính sách quản trị DAO bằng dữ liệu” là mô tả phù hợp: lượng hóa quyền lực ví, thử chính sách trước triển khai, tách nguyên nhân T/alpha, phát hiện bù trừ và tác dụng ngược. Trên mẫu Draft, hạ T cho lợi ích rõ và đơn giản hơn thêm trần; đây là ứng viên cho nghiên cứu tiếp theo. Không tuyên bố tìm chính sách tối ưu hoặc mô hình đã triển khai thành công.

Cập nhật V3 bằng phụ lục riêng: chứng minh bất biến QC1, beta/alpha exact search, bảng 4 cơchế, Pareto, chuyển trạng thái, genuine relief, temporal split và mô phỏng template. Không ghi đè protocol, gates hoặc các bảng đóng băng. Giữ giới hạn thiếu nhãn bình thường, mức B, mẫu nhỏ và đã xem dữ liệu nhiều lần; chưa đủ bằng chứng khuyến nghị triển khai 600 nghìn cho DAO thực tế.

## Kiểm thử và lỗi đã sửa

Đã bổ sung 17 unit/integration test: oracle Fraction tại điểm gãy, baseline T0, không bù trừ hidden, fixedwhale, định lý khônggenuine-reliefcùng T và số POI. Phát hiện nhóm loại vắng mặt trong split tạo dòngn=0 và runtimewarning; sửa bỏ nhóm rỗng và chặnmetrics mẫu rỗng trước phép toán. Tests sau sửa 17/17 đạt. Suite kế thừa và UI được chạy thêm, log dưới review/. Không tự khẳng định đã chạy trên mọi máy. Bản sao mã trước sửa ở baseline/source_before.zip và ZIP cũ ở baseline/demo_before.zip.

Kết quả chạy đầy đủ:753 bài đạt trong 17 nhóm, gồm 240 bài dự án hiện hành và 513 bài kế thừa. Có một assertion đóng băng UI cũ được deselect theo quy ước trước đây, lý do ghi trong review/test_results.json. Sau đó thêm oracle cho bộ tính mô phỏng số thực có fallback Fraction và chạy lại riêng nhánh Adaptive:20/20 bài đạt (18 backend và 2 UI). Không cộng các lượt chạy lặp thành số bài độc lập. Bản giải nén đã được kiểm tra đủ 6 mục trong môi trường Python sạch và chặn kết nối xa trong luồng App Test; chưa thử thiết bị vật lý/OS khác.

Tái lập: python tools/run_adaptive_research.py; python tools/run_adaptive_simulation.py. Thư viện runtime requirements-streamlit.txt; các script plot/Word cần môi trường authoring riêng, không cần để chạy demo. Kết quả cũ được giữ nguyên. Mọi phương án, kể cả bất lợi, được xuất; không có seed nào bị loại theo kết quả.
