# BÁO CÁO KIỂM TRA DỮ LIỆU DAO

Ngày kiểm tra: 17/11/2026, múi giờ Asia/Saigon. Phạm vi: kiểm kê, kiểm chứng và xác định đầu vào cho nghiên cứu Decentraland DAO; **không xây dựng ABM, không chạy mô phỏng, không viết Chương 3–4**.

**Kết luận chính:** Có thể bắt đầu phân tích mô tả các ví đã bỏ phiếu và chuẩn bị đặc tả lý thuyết. Chưa đủ căn cứ xác nhận một Baseline tái hiện kết quả chính thức hoặc hiệu chỉnh ABM cho toàn bộ cộng đồng. Hai trở ngại ưu tiên là tính đầy đủ của phiếu và thiếu metadata Snapshot/quy tắc lịch sử. Giá MANA có sẵn không đủ để quy đổi toàn bộ VP thành chi phí USD.

## 1. Tổng quan dữ liệu

### 1.1. Phạm vi và cách kiểm tra

Thư mục nguồn, viết tắt là `S` trong báo cáo:

`Decentraland/dao-delegation-replication-main/dao-delegation-replication-main/`

Đã khảo sát các file nghiên cứu trong workspace, đọc `README.md`, `DATA.md`, các script Python và pipeline Stata; đọc toàn bộ 19 CSV bằng Python/pandas. `.venv` là môi trường thư viện, không phải dữ liệu nghiên cứu nên loại khỏi kiểm kê nghiên cứu. Không tìm thấy bảng Excel, tài liệu đề cương riêng hoặc dữ liệu ví không tham gia trong gói. File ZIP được kiểm tra danh mục và đối chiếu SHA-256: 19 file bên trong giống bản đã giải nén, không phải một nguồn dữ liệu độc lập. Các file `.doc` hiện có thực chất có chữ ký RTF, là bảng kết quả của nghiên cứu khác, không phải tài liệu Word chứa dữ liệu đầu vào mới.

Đầu ra kiểm chứng độc lập nằm trong `audit_dao/`: `inventory.csv` lưu kích thước và SHA-256; `profiles.md` mô tả từng trường; `results.json`, `extra.json` lưu kết quả kiểm tra; `proposal_reconciliation.csv` lưu đối soát từng đề xuất; các CSV chẩn đoán lưu phiếu không ghép và kiểm tra VP/thời gian. Mã kiểm tra là `audit_dao.py` và `audit_dao_extra.py`; chạy lại bằng `python audit_dao_extra.py`. Không chạy các script nguồn vì một số script ghi đè dữ liệu hoặc thực hiện mô phỏng.

Quy ước: số dòng là số **bản ghi CSV**, không phải số dòng văn bản; `source_record`/`proposal_source_record` bắt đầu từ 1 sau tiêu đề, dùng cùng khóa để xác định vị trí. Kiểu dữ liệu trong hồ sơ là kiểu pandas suy luận, không phải cam kết schema. Sai số số thực: đối chiếu tổng VP từng đề xuất dùng `abs(a-b) <= 1e-6 + 1e-9*abs(b)`; đẳng thức sáu thành phần VP dùng sai số tuyệt đối `1e-6` VP. Đếm phiếu/khóa phải khớp tuyệt đối. Dòng đọc được và dòng đủ điều kiện nghiên cứu là hai khái niệm riêng.

### 1.2. Kiểm kê các bảng

| File dưới S | Định dạng | Byte | Bản ghi | Cột | Vai trò / điều kiện |
|---|---|---:|---:|---:|---|
| `data/processed/cleaning_report.csv` | CSV | 243 | 11 | 2 | 11 phép đếm pipeline clean |
| `data/processed/concentration_analysis.csv` | CSV | 422,980 | 1,667 | 10 | Tổng hợp tập trung từ mẫu clean |
| `data/processed/data_validation_summary.csv` | CSV | 109 | 5 | 2 | 5 phép đếm mẫu final |
| `data/processed/duplicate_proposals.csv` | CSV | 142 | 0 | 16 | File chẩn đoán trùng đề xuất; rỗng |
| `data/processed/duplicate_votes.csv` | CSV | 256 | 0 | 26 | File chẩn đoán trùng phiếu; rỗng |
| `data/processed/invalid_identity.csv` | CSV | 256 | 0 | 26 | File chẩn đoán định danh/thời gian; rỗng |
| `data/processed/invalid_vp.csv` | CSV | 256 | 0 | 26 | File chẩn đoán VP; rỗng |
| `data/processed/simulation_results.csv` | CSV | 130,896 | 1,166 | 9 | Đầu ra script cũ từ mẫu binary cũ; không chạy lại |
| `data/processed/unmatched_votes.csv` | CSV | 215,835 | 631 | 27 | Cùng 631 phiếu không ghép, nhánh clean |
| `data/processed/votes_binary.csv` | CSV | 8,603,546 | 37,752 | 10 | Mẫu nhị phân cũ; có lỗi lựa chọn N/A |
| `data/processed/votes_binary_candidate.csv` | CSV | 11,988,172 | 38,088 | 19 | Ứng viên theo nhãn, còn active |
| `data/processed/votes_binary_completed_candidate.csv` | CSV | 11,863,670 | 37,713 | 19 | Ứng viên đã kết thúc, đầu vào finalize |
| `data/processed/votes_binary_final.csv` | CSV | 11,863,670 | 37,713 | 19 | Bản sắp xếp cuối; chưa xác nhận coverage/rule |
| `data/processed/votes_clean.csv` | CSV | 12,325,341 | 52,239 | 10 | Phiếu đã ghép, loại active; nhánh clean |
| `data/processed/votes_joined_validated.csv` | CSV | 16,869,672 | 52,902 | 18 | Phiếu ghép được; validated chỉ là ghép khóa |
| `data/processed/votes_unmatched.csv` | CSV | 149,347 | 631 | 18 | Phiếu không ghép, nhánh export |
| `data/raw/MANA-USD.csv` | CSV | 117,833 | 1,828 | 7 | Chuỗi giá ngày; 1.826 Close hợp lệ |
| `data/raw/proposals.csv` | CSV | 557,150 | 1,689 | 16 | Metadata/tổng công bố của đề xuất |
| `data/raw/votes.csv` | CSV | 13,640,511 | 53,533 | 14 | Phiếu gốc; 1 dòng/ví–Snapshot trong file |

Các bảng khác nhau là những phiên bản hoặc phép tổng hợp của cùng nguồn; **không nối chồng chúng thành nhiều phiếu độc lập**. Các file kiểm tra lỗi rỗng có tiêu đề nhưng không có bản ghi; điều đó chỉ phản ánh phép kiểm tra của pipeline, không chứng minh toàn bộ dữ liệu đầy đủ.

### 1.3. Tài liệu, mã và tệp kết quả khác

| File dưới S, trừ ZIP ghi từ workspace | Byte | Vai trò |
|---|---:|---|
| `Decentraland/dao-delegation-replication-main.zip` | 2,742,625 | Bản lưu gói gốc; 19 thành viên đã đối chiếu |
| `.gitignore` | 51 | Cấu hình/giấy phép |
| `DATA.md` | 8,677 | Tài liệu nguồn và codebook đã đọc |
| `LICENSE` | 1,066 | Cấu hình/giấy phép |
| `README.md` | 6,605 | Tài liệu nguồn và codebook đã đọc |
| `run_all.do` | 1,461 | Pipeline Stata có sẵn, đã đọc; không chạy |
| `code/01_import.do` | 1,029 | Pipeline Stata có sẵn, đã đọc; không chạy |
| `code/02_build_dataset.do` | 6,050 | Pipeline Stata có sẵn, đã đọc; không chạy |
| `code/03_tables.do` | 19,136 | Pipeline Stata có sẵn, đã đọc; không chạy |
| `scripts/analyze_governance.py` | 4,339 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/analyze_governance_backup.py` | 5,184 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/clean_data.py` | 5,848 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/export_validated_data.py` | 811 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/finalize_data.py` | 1,512 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/inspect_data.py` | 1,374 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `scripts/prepare_binary_data.py` | 681 | Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy |
| `output/tables/Table1_descriptive_statistics.doc` | 1,902 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table1_descriptive_statistics.txt` | 619 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table2_correlations.doc` | 4,893 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table3_main_results.rtf` | 6,043 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table4_mediation.rtf` | 2,418 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table5_decomposition.rtf` | 5,738 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table6_lagged_vp.rtf` | 4,241 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |
| `output/tables/Table7_delegation_change.rtf` | 5,958 | Bảng kết quả bài gốc, không phải dữ liệu ví mới |

`DATA.md` và `README.md` mô tả nguồn là gói tái lập bài “Vote Delegation and Conformity in DAO Governance”, tác giả Ali Ahmed; khai báo thu thập governance ngày 30/04/2023. Đây là mô tả của gói, không phải biên bản thu thập đã được xác thực độc lập. Số lượng gốc 53.533 phiếu và 1.689 đề xuất khớp file. Không có `dcl_vote_level.dta` hay các `.dta` trung gian được mô tả trong tài liệu; các bảng thống kê có sẵn không thay thế file quan sát. Mẫu 32.085 phiếu/3.379 ví/1.022 đề xuất của bài gốc chưa được tái lập trong nhiệm vụ này và không phải mẫu final 37.713 phiếu.

### 1.4. Đơn vị quan sát, khóa và thời gian

| Bảng/mẫu | Số phiếu | Số Snapshot ID | Số ví |
|---|---:|---:|---:|
| `raw/votes.csv` | 53.533 | 1.816 | 4.133 |
| Phiếu ghép được với `raw/proposals.csv` | 52.902 | 1.687 | 4.116 |
| `processed/votes_clean.csv` | 52.239 | 1.667 | 4.099 |
| `processed/votes_binary.csv` | 37.752 | 1.166 | 3.687 |
| `processed/votes_binary_candidate.csv` | 38.088 | 1.175 | 3.707 |
| `processed/votes_binary_completed_candidate.csv` và `votes_binary_final.csv` | 37.713 mỗi file | 1.165 | 3.685 |

`raw/proposals.csv` có 1.689 `Proposal ID` và 1.689 `Snapshot ID` duy nhất. Ghép **nhiều-một bằng `Snapshot ID`**; không ghép theo tiêu đề. Khóa phiếu có thể dùng `(Snapshot ID, Member chuẩn hóa chữ thường)` trong bộ file này vì không phát hiện trùng. Chưa có mã phiếu, chữ ký hoặc lịch sử thay phiếu để chứng minh quy tắc bỏ phiếu lại. Trong `votes_clean.csv`/`votes_binary.csv`, cột `proposal_id` thực ra được gán bằng **Snapshot ID** ở `scripts/clean_data.py`, không phải UUID `Proposal ID` gốc. Các bảng concentration/simulation kế thừa cách đặt tên này.

Thời gian UTC:

- Phiếu gốc: 24/05/2021 15:29:29 đến 30/04/2023 09:47:31.
- Bắt đầu bỏ phiếu sớm nhất: 24/05/2021 15:29:00.967; kết thúc muộn nhất: 14/05/2023 06:16:00.759. Việc có lịch đóng sau ngày thu thập không tự nó là lỗi: có 20 đề xuất `active`.
- Phiếu final: 24/05/2021 15:29:29 đến 27/04/2023 18:55:00.
- Giá MANA: 07/05/2018 đến **08/05/2023**, 1.828 ngày liên tiếp; khác mô tả “đến tháng 4/2023” trong `DATA.md`.

Trạng thái đề xuất gốc: rejected 1.013; enacted 454; passed 200; active 20; finished 2. Loại: poll 601; grant 462; poi 395; linked_wearables 73; ban_name 64; draft 47; governance 45; catalyst 2.

### 1.5. Ý nghĩa trường và căn cứ

Hồ sơ đầy đủ kiểu/thiếu/duy nhất/phạm vi của **từng cột trong từng CSV** nằm tại [audit_dao/profiles.md](audit_dao/profiles.md). Các định nghĩa sau dựa trên `DATA.md`, phép đối chiếu số học và mã nguồn; không tự suy ra trường không có tài liệu.

| Trường | Ý nghĩa có căn cứ / giới hạn |
|---|---|
| `Member`, `Author` | Địa chỉ ví bỏ phiếu / tạo đề xuất; không phải định danh con người. |
| `Snapshot ID`, `Proposal ID` | Khóa đề xuất Snapshot / khóa nền tảng quản trị. `Snapshot ID` là chuỗi ID, **không phải số block chốt VP**. |
| `Created` trong votes | Thời điểm gửi phiếu; không phải thời điểm tạo đề xuất hoặc chốt VP. |
| `Started`, `Ended` | Cửa sổ bỏ phiếu; chưa đủ để xác định chính xác block snapshot. |
| `Proposal Title`, `Title` | Tiêu đề ghi ở phiếu / bảng đề xuất. Có khác biệt giữa các bản ghi cùng khóa; không dùng làm khóa. |
| `Choice #`, `Choice` | Chỉ số lựa chọn và nhãn. Chỉ số phụ thuộc đề xuất; không được gán 1=Yes, 2=No cho mọi đề xuất. |
| `Vote Weight` | Giá trị **phần trăm**: ở toàn bộ 52.902 phiếu ghép được, khớp `100 * Total VP(phiếu) / Total VP(đề xuất)` trong sai số 1e-6 điểm phần trăm; không phải tỷ lệ từ 0 đến 1. |
| `Total VP` trong votes | VP của lá phiếu theo file; gồm đủ sáu thành phần bên dưới về mặt số học. Thời điểm tính phải kiểm chứng bằng metadata Snapshot. |
| `MANA VP`, `Names VP`, `LAND VP`, `L1 Wearables VP`, `Delegated VP`, `Rental VP` | VP theo nguồn tài sản/ủy quyền/thuê như `DATA.md`; không phải số token hay giá USD. `Rental VP` có 49 phiếu dương, không được bỏ mặc định. |
| `Total VP`, `MANA VP`, `LAND VP`, `NAMES VP`, `DELEGATED VP` trong proposals | Tổng VP tham gia và thành phần công bố ở cấp đề xuất, theo `DATA.md`; không phải toàn bộ VP đủ điều kiện của cộng đồng. Bảng này không có cột tổng wearables/rental riêng. |
| `Threshold` | Ngưỡng chấp thuận theo tài liệu gói; chưa xác minh đại lượng được so với ngưỡng, phiên bản quy tắc, cách xử lý hòa và ngoại lệ cho từng thời kỳ. |
| `Votes` | Số phiếu công bố theo tài liệu; khác số quan sát thực tế ở nhiều đề xuất. Phải xác minh tiêu chí tính và bộ lọc. |
| `Status`, `Type`, `Forum Topic` | Trạng thái tại bản xuất, loại đề xuất, mã chủ đề diễn đàn. `enacted` là nhãn trạng thái, chưa có transaction hash để chứng minh thực thi từng đề xuất. |
| `Date`, `Open`, `High`, `Low`, `Close`, `Adj Close`, `Volume` | Ngày, giá mở/cao/thấp/đóng/điều chỉnh, khối lượng của chuỗi Yahoo Finance MANA-USD theo `DATA.md`. Đơn vị chính xác của Volume và giờ chốt nến chưa được kiểm chứng từ metadata nhà cung cấp. |

Các trường bổ sung/đổi tên trong processed, căn cứ script:

| Trường | Ý nghĩa / nguồn |
|---|---|
| `voter`, `choice`, `vp`, `delegated_vp`, `created` | Ví chữ thường; nhãn strip/lower; Total VP sang số; Delegated VP sang số; Created sang UTC (`clean_data.py`). |
| `proposal_id` | Snapshot ID trong các bảng clean/binary/concentration/simulation; riêng bản joined/final giữ cả hai khóa gốc. |
| `proposal_title`, `proposal_type`, `threshold`, `status`, `started`, `ended` | Các trường đề xuất được đổi tên trong nhánh clean. |
| `choice_clean` | Nhãn Choice strip/lower (`prepare_binary_data.py`); không chứng minh danh sách lựa chọn của đề xuất chỉ có hai phần tử. |
| `_merge` | Kết quả ghép pandas; `left_only` ở bảng unmatched. |
| `metric`, `value`, `Metric`, `Value` | Tên phép đếm và kết quả trong báo cáo pipeline; không phải quan sát ví. |
| `voters`, `total_vp`, `top1_wallet` | Số ví quan sát, tổng VP đã bỏ, ví có VP lớn nhất mỗi đề xuất (`analyze_governance.py`). |
| `top1_share`, `top5_share`, `top10_share`, `hhi` | Tỷ phần VP quan sát của các ví lớn nhất; HHI = tổng bình phương tỷ phần. Không đo tất cả ví đủ điều kiện. |
| `yes_vp`, `no_vp`, `actual_majority` | Tổng VP Yes/No và bên có đa số theo phép so sánh đơn giản trong script cũ. `actual_majority` không đồng nghĩa Status chính thức. |
| `without_top_majority`, `sqrt_majority` | Đa số sau khi bỏ ví lớn nhất / biến đổi căn bậc hai trong kết quả có sẵn. |
| `changed_without_top`, `changed_sqrt` | Cờ thay đổi bên đa số so với phép tính trên mẫu cũ; không phải cờ tấn công thành công. |

Không có định nghĩa bổ sung nào cho dữ liệu ngoài các trường đã kiểm kê. Xem phần 2 để biết chỗ tài liệu không khớp dữ liệu.

## 2. Đánh giá chất lượng dữ liệu

### 2.1. Các kiểm tra đã đạt và giới hạn

- Không phát hiện trùng toàn dòng trong 19 CSV. Không trùng khóa đề xuất trong raw; không trùng cặp ví–Snapshot sau chuẩn hóa ví trong raw hoặc các bảng phiếu được kiểm tra.
- 53.533 địa chỉ ví ở phiếu đúng mẫu `0x` và 40 ký tự hex. Đây là kiểm tra định dạng, không kiểm tra danh tính, quyền kiểm soát, checksum hoặc Sybil.
- Không thiếu/sai kiểu/âm/zero ở `Total VP` của phiếu; không âm hoặc thiếu ở các thành phần VP. VP nhỏ nhất khoảng 5.00000023. **Không suy ra đây là ngưỡng chính thức hoặc lý do bị thiếu phiếu.**
- Cả 53.533 phiếu khớp `Total VP = MANA VP + Names VP + LAND VP + Delegated VP + L1 Wearables VP + Rental VP`; sai lệch lớn nhất 4.66e-10 VP do số thực. Xác nhận cấu trúc cộng gộp, chưa xác nhận quyền sở hữu/tính đúng của chiến lược scoring tại block lịch sử.
- Không có timestamp phiếu không phân tích được. Với 52.902 phiếu ghép được, không phát hiện phiếu trước Started hoặc sau Ended; không có cửa sổ Started > Ended. Không kiểm tra được cửa sổ của 631 phiếu không ghép.
- Cả 37.713 phiếu final có khóa và Total VP khớp raw, metadata Proposal ID/Type/Status/Threshold khớp bảng đề xuất. 521 khác biệt chính xác máy ở Vote Weight và 15 ở MANA VP có biên độ <1e-16, là khác biệt biểu diễn số khi xuất CSV, không có căn cứ coi là sửa giá trị thực chất. Không dùng số 37.177 dòng khớp tuyệt đối mọi số float làm số phiếu hợp lệ.

“Hợp lệ” theo kiểm tra lõi (khóa liên kết, ví đúng định dạng, VP dương, thời gian trong cửa sổ, khóa không trùng): **52.902 phiếu**. Con số này **không xác nhận đầy đủ lựa chọn, tổng phiếu hoặc quy tắc quyết định**. Không thể gán một số “bản ghi hợp lệ nghiên cứu” duy nhất cho mọi bài toán. Các bảng tổng hợp, file rỗng và bảng giá được đánh giá theo tiêu chí riêng ở dưới.

### 2.2. Phát hiện cần xử lý

| Ưu tiên / ảnh hưởng | Phát hiện, vị trí kiểm chứng | Hướng xử lý |
|---|---|---|
| P0 – cản trở tái dựng kết quả đầy đủ | 631 phiếu thuộc 129 Snapshot ID không có trong proposals; 283 ví có ít nhất một phiếu như vậy. Danh sách và `source_record` trong `audit_dao/unmatched_raw_votes.csv`. | Xin metadata của 129 ID và quy tắc loại đề xuất; cách ly khi phân tích cần ngưỡng/trạng thái, giữ nguyên raw. |
| P0 – mẫu phiếu chưa được xác nhận đầy đủ | Tổng `proposals.Votes` = 102.924; phiếu ghép quan sát = 52.902; chênh 50.022. 1.566/1.689 đề xuất khác số phiếu, tất cả chênh theo hướng ít quan sát hơn. Xem `proposal_reconciliation.csv`, `votes_difference`. | Xác minh quy trình xuất, bộ lọc VP, phiếu thay thế, thời điểm các bản xuất và phạm vi số Votes; không tự bù bằng phiếu giả hay khẳng định nguyên nhân. |
| P0 – chênh VP | 1.555/1.689 đề xuất lệch tổng VP vượt dung sai đã nêu; chênh tuyệt đối lớn nhất 239.8015785173 VP. Trung vị chênh tuyệt đối trên toàn bộ 1.689 đề xuất khoảng 9.89594 VP. Chênh nhỏ về VP không giải quyết vấn đề thiếu số phiếu. | Truy vết cùng nguồn với dòng trên; xin tổng theo từng lựa chọn và phiếu đầy đủ. Giữ riêng VP quan sát và VP công bố. |
| P0 – thiếu quy tắc lịch sử | Có Threshold nhưng thiếu snapshot block, strategy/version/params, danh sách lựa chọn chuẩn, hàm quyết định và lịch sử cấu hình. | Bổ sung trước khi gọi kết quả tính lại là kết quả DAO chính thức hoặc kiểm định flash loan. |
| P1 – lỗi chọn mẫu nhị phân ở nhánh cũ | `votes_binary.csv` có 37.752 phiếu/1.166 đề xuất; final có 37.713/1.165. Chênh đúng 39 phiếu của Snapshot `QmfAdm4kP578M4VL9ENdZhW4wBt7FuRxQXX81drBNnQKUG`, Proposal ID `0a7109a0-5d80-11ec-8188-4352ce3d30e7`, poll “Add more LANDs to reduce market price”. Raw bản ghi 9784 và 9807 là `Choice = N/A`, `Choice # = 3`. pandas mặc định coi N/A là thiếu và `clean_data.py` bỏ null khi xác định tập nhãn, khiến đề xuất đa lựa chọn được nhận nhầm. | Đọc nhãn với chính sách NA tường minh; xác định nhị phân từ metadata toàn bộ choices, không từ những lựa chọn quan sát. Bản final đã loại đề xuất này; không sửa raw trong nhiệm vụ. |
| P1 – kết quả cũ phụ thuộc mẫu sai | `simulation_results.csv` có 1.166 dòng, cùng nhánh binary cũ; concentration có 1.667 dòng từ clean. Script dùng đa số Yes/No, không áp dụng đầy đủ Threshold/loại/trạng thái. | Không dùng simulation_results làm bằng chứng ABM, QV hoàn chỉnh, kết quả chính thức hay tấn công thành công. Chỉ ghi nhận là đầu ra cũ; chưa chạy lại. |
| P1 – nhị phân chưa chứng minh | Final có 287/1.165 đề xuất chỉ quan sát một nhãn Yes hoặc No. Có thể đồng thuận thật hoặc còn lựa chọn không được quan sát; chưa phân biệt được. | Xin danh sách choices và hệ thống bỏ phiếu cho từng đề xuất. Không tự xem nhãn không xuất hiện là 0 phiếu trong tổng thể. |
| P1 – sai ánh xạ số lựa chọn nếu dùng toàn cục | Có 33 phiếu ở 3 Snapshot mà nhãn Yes/No tương ứng chỉ số 3, 4 hoặc 5. Chi tiết trong `extra.json`, `numeric_label_conflicts`. | Ánh xạ lựa chọn theo từng Snapshot. Không áp dụng câu mô tả “1=Yes, 2=No” trong DATA.md cho mọi dòng. |
| P1 – mẫu chưa tách ràng buộc pháp lý | Final chứa 3.484 phiếu poll và 1.798 phiếu draft; còn 32.431 phiếu/995 đề xuất thuộc 6 loại binding theo tài liệu gói. | Quy định rõ mẫu cho phân tích quyết định ràng buộc và mẫu tham vấn; 995 không tự động là mẫu đã kiểm chứng đầy đủ. |
| P1 – thiếu mạng ủy quyền | Có Delegated VP nhưng không có người ủy quyền → người nhận, block hiệu lực, ghi đè phiếu trực tiếp, đường đi tài sản. | Không cộng thêm Delegated VP lên Total VP; cần đồ thị và logic scoring để loại đếm trùng ở cấp tài sản. |
| P1 – thiếu người không tham gia và thông tin kinh tế | Chỉ có ví bỏ phiếu, giá MANA theo ngày; không có toàn bộ ví đủ điều kiện, thanh khoản, chi phí vay/thuê/hối lộ hoặc lợi ích đề xuất định lượng. | Bổ sung hoặc công bố rõ tham số giả định; không tính turnout toàn cộng đồng và USD/VP tổng hợp từ file này. |
| P2 – mô tả giá không đúng phạm vi | `MANA-USD.csv` kết thúc 08/05/2023; hai ngày 06–07/05/2023 thiếu toàn bộ OHLC/Volume. Không trùng ngày, không thiếu ngày lịch, không phát hiện OHLC mâu thuẫn. | 1.826 bản ghi có Close; giữ hai ngày thiếu, không tự nội suy. Toàn bộ ngày có phiếu gốc đều có Close. Khi dùng intraday, không dùng giá đóng cuối ngày cho quyết định đầu ngày mà không công bố nguy cơ nhìn trước. |
| P2 – tiêu đề không ổn định | 149 phiếu ghép có `Proposal Title` khác `Title`; xem khóa để kiểm tra chỉnh sửa/định dạng. | Dùng Snapshot ID; không kết luận đây là ghép sai chỉ vì tiêu đề khác. |
| P2 – thiếu bước tạo candidate đã đóng | Có `votes_binary_completed_candidate.csv`, nhưng không thấy script riêng tạo file này; finalize chỉ kiểm tra rồi sắp xếp. | Xin quy trình tạo, hash và nhật ký lọc. Hiện có thể xác minh quan sát của final khớp raw nhưng chưa xác nhận đầy đủ lịch sử tạo file. |

Ví dụ đối soát cụ thể: bản ghi đề xuất 1, Snapshot `0xfdde0828f8539d88c26556896b418402a6ee0f70db5f26ccf57ee592a8db0e39`, công bố 17 phiếu, quan sát 9, thiếu tương đối 8; tổng VP quan sát thấp hơn khoảng 0.64489 VP. Đây là ví dụ cho thấy số phiếu có thể lệch nhiều trong khi VP lệch nhỏ; chưa chứng minh nguyên nhân là loại phiếu nhỏ.

Hai đề xuất không có phiếu trong raw là `QmUoisuF7Ch6nVdzUxUZCDJu3MZsFW5nWKxR7Fuobs9PWw` và `QmShVn7aD7fmQGBa8UHhed5KdzWecdzo4wY7w8UmENSgSC`; cả hai rejected, công bố Votes=0 và Total VP=0. Đây là **đề xuất không có phiếu theo cả hai bảng**, không phải bằng chứng file bỏ sót phiếu ở hai trường hợp này.

### 2.3. Mức đầy đủ của mẫu final

Trong 1.165 đề xuất final, đếm lại số phiếu từ raw trùng số phiếu của final cho từng đề xuất: không thấy final tự bỏ bớt phiếu thuộc các ID đã chọn. Tuy nhiên, đối với tổng công bố, 1.082 đề xuất lệch số phiếu và 1.074 lệch VP; chỉ **83 đề xuất** khớp đồng thời số phiếu và VP trong dung sai, trong đó **68 đề xuất thuộc nhóm binding** theo gói. Các số này là điều kiện đối soát, không đủ chứng minh metadata/quy tắc hay tính nhị phân. Không tự xuất “mẫu sạch cuối cùng” dựa trên 83 hoặc 68 trường hợp.

### 2.4. VP, snapshot, flash loan và thực thi: đối chiếu nguồn ngoài

Nguồn ngoài được đọc ngày 17/11/2026, chỉ để kiểm tra cơ chế, **không thay thế bằng chứng cho từng đề xuất 2021–2023**:

- [Decentraland DAO User Guide](https://docs.decentraland.org/dao/dao-userguide): mô tả VP theo tài sản và số dư tại lúc tạo đề xuất. Nguồn này giúp nhận diện cơ chế chốt trước bỏ phiếu; để xác nhận từng quan sát vẫn cần block và strategy lịch sử.
- [Snapshot – Vote on a proposal](https://github.com/snapshot-labs/snapshot-docs/blob/master/user-guides/voting/vote.md): quyền bỏ phiếu và VP tùy strategy của space và snapshot; không thể suy ra strategy chỉ từ địa chỉ ví hoặc tên tài sản.
- [Decentraland – How does the DAO work](https://docs.decentraland.org/dao/dao/how-does-the-dao-work): mô tả bỏ phiếu off-chain bằng Snapshot và thực thi bằng multisig; có cơ chế trì hoãn 24 giờ và khả năng hủy của Committee/SAB trong tài liệu. Cần lịch sử hợp đồng để xác nhận áp dụng theo đề xuất.

`DATA.md` gọi dữ liệu là hoạt động “on-chain”; cách gọi này không phân biệt tầng phiếu ký off-chain và giao dịch thực thi. Đầu vào cần phân biệt hai tầng, đặc biệt khi nghiên cứu độ trễ và time-lock.

**Suy luận kỹ thuật có điều kiện:** nếu VP được lấy từ trạng thái cuối block snapshot đã cố định, khoản flash loan được vay và trả trong cùng giao dịch không để lại số dư vay tại trạng thái đó; vay sau snapshot cũng không tăng VP của đề xuất đã chốt. Vì vậy không được mặc định tấn công flash loan khả thi. Khả năng của strategy tùy chỉnh, tài sản bọc, delegation/rental và trạng thái ở block cụ thể hiện **Chưa kiểm chứng**. Khoản vay giữ qua block là bài toán vay khác, không nên gắn nhãn flash loan tự động.

Ngưỡng: `DATA.md` gọi Threshold là ngưỡng Yes-VP, trong khi User Guide mô tả acceptance threshold gắn với VP tham gia rồi so sánh ủng hộ/phản đối. Hai diễn giải phải được đối chiếu với mã nguồn/cấu hình lịch sử. Không áp dụng một công thức duy nhất cho mọi Type dựa vào đoạn mô tả chung. Ví dụ grant có nhiều mức Threshold, poi/poll/ban_name có cả giá trị 0 và 500.000; không dùng một ngưỡng hiện tại thay cho toàn bộ quá khứ.

## 3. Ma trận đáp ứng yêu cầu nghiên cứu

### 3.1. Các yếu tố đầu vào cơ bản

| Mục nghiên cứu | Dữ liệu cần thiết | Dữ liệu hiện có | Trạng thái | Thiếu gì | Hướng xử lý |
|---|---|---|---|---|---|
| Khóa, loại đề xuất | ID chuẩn, Type | Hai ID, Type trong proposals | Đủ một phần | Metadata 129 Snapshot không ghép | Xin bổ sung, giữ quan hệ hai khóa |
| Tạo/mở/đóng đề xuất | created/start/end | Started, Ended; Created của phiếu | Đủ một phần | Thời điểm tạo đề xuất | Không dùng Created(phiếu) thay created(đề xuất) |
| Chốt VP | block, chain, strategy | Chỉ có Snapshot ID | Chưa đủ | Block/timestamp/hash lịch sử | Lấy metadata Snapshot và block header |
| Ví và lựa chọn | voter, choices, vote | Member, Choice #, Choice | Đủ một phần | Danh sách lựa chọn chuẩn, phiếu đầy đủ | Giữ literal N/A, ánh xạ theo đề xuất |
| VP từng phiếu | score và thành phần | Total VP, 6 thành phần | Đủ một phần | Kiểm chứng lịch sử scoring | Đẳng thức nội bộ đạt, kiểm chứng ngoài còn thiếu |
| Tổng theo lựa chọn | scores từng option | Có thể cộng từ phiếu | Đủ một phần | Tổng công bố theo option và phiếu thiếu | Ghi rõ tổng quan sát; đối soát từng option |
| Quy tắc/ngưỡng | rule, quorum, tie, phiên bản | Threshold, Type, Status | Chưa kiểm chứng | Quy tắc theo thời gian | Khôi phục trước khi tái dựng outcome |
| Ủy quyền | edges, hiệu lực, override | Delegated VP tổng mỗi phiếu | Đủ một phần | Đồ thị, quyền ưu tiên | Không cộng VP hai lần |
| Thông qua/thực thi | outcome, execution tx/time | Status | Đủ một phần | Giao dịch và thời điểm thực thi/hủy | Phân biệt passed và enacted |
| VP không tham gia | Tất cả ví đủ điều kiện | Không có | Chưa đủ | Phân bố VP tại snapshot | Không suy từ tổng VP đã bỏ |
| Giá trị và huy động VP | Payoff, giá/khối lượng/chi phí vay | Giá MANA ngày | Đủ một phần | Payoff, order book, LAND/NAME/rental, phí | Chỉ định giá phần MANA có căn cứ; phần khác bổ sung/giả định |

### 3.2. Chương 3: từng mục và giới hạn khoa học

| Mục nghiên cứu | Dữ liệu cần thiết | Dữ liệu hiện có | Trạng thái | Thiếu gì | Hướng xử lý |
|---|---|---|---|---|---|
| 3.1.1 Không gian tác tử, hàm lợi ích | Ví, VP, vai trò, lựa chọn, lợi ích và chi phí cơ hội | Ví bỏ phiếu, thành phần VP, Type, lựa chọn | Đủ một phần | Ví không tham gia, chủ thể thực, utility | Dùng ví làm đơn vị quan sát. Phân bố VP tham gia tính được; utility phải giả định và kiểm tra độ nhạy. Bắt buộc bổ sung tổng thể nếu tuyên bố đại diện DAO; hành vi cá nhân không được nhận diện từ ví. |
| 3.1.2 Ngân sách và chi phí tấn công | VP huy động được, giá/độ sâu, vay/thuê, gas, ngân sách | Giá MANA ngày, VP theo nguồn | Đủ một phần | Chi phí các kênh và tài sản, ngân sách | Có thể lập cấu trúc chi phí lý thuyết. Bổ sung bắt buộc cho ước lượng USD thực nghiệm; giả định được cho kịch bản công bố rõ, không gọi là giá thực tế. |
| 3.2.1 Nash khi hối lộ công khai | Chiến lược, payoff, reservation bribe, cam kết/thực thi, thông tin | Lựa chọn và VP đã quan sát | Chưa đủ | Mọi tham số lợi ích/hối lộ và bằng chứng chuyển khoản liên quan | Có thể thiết lập trò chơi giả định sau này, chưa giải trong nhiệm vụ này. Không bắt buộc có dữ liệu hối lộ để nghiên cứu lý thuyết, nhưng bắt buộc có bằng chứng riêng nếu kết luận đã hối lộ. Hành vi đồng thuận không xác định động cơ. |
| 3.2.2 Flash loan | Snapshot block, strategy và lịch sử, giao dịch vay/trả, thanh khoản | Thành phần VP và timestamp phiếu; tài liệu ngoài về snapshot | Chưa kiểm chứng | Cơ chế lịch sử từng đề xuất và đường huy động khả thi | Xác minh điều kiện khả thi trước. Có thể dùng làm đối chứng lý thuyết khi công bố giả định; không hiệu chỉnh kịch bản flash loan như sự kiện thực tế nếu chưa vượt kiểm tra này. |
| 3.3.1 VP biên để đảo kết quả | Tổng từng lựa chọn đầy đủ, quy tắc, ngưỡng, nguồn VP mới/chuyển phe | Tổng quan sát tính được, Threshold | Đủ một phần | Phiếu thiếu, rule lịch sử, giá huy động | Có thể tính chênh VP mô tả; chưa xác nhận mức tối thiểu chính thức. Bắt buộc khắc phục completeness/rule cho kết luận thực nghiệm. Giá USD cần dữ liệu thêm hoặc giả định riêng. |
| 3.3.2 Điểm tới hạn | Biên đa số, khoảng cách ngưỡng, tập trung, quy tắc | VP tham gia, loại, cửa sổ, tổng quan sát | Đủ một phần | Tổng thể đủ điều kiện, rule, tổng đầy đủ | Tính tập trung/biên trên mẫu quan sát; với mẫu đã xác minh mới xét ngưỡng tới hạn. Không gọi điểm tập trung hoặc biên nhỏ là bằng chứng thao túng. |

### 3.3. Chương 4: khả năng hiệu chỉnh và kiểm chứng

| Mục nghiên cứu | Dữ liệu cần thiết | Dữ liệu hiện có | Trạng thái | Thiếu gì | Hướng xử lý |
|---|---|---|---|---|---|
| 4.1.1 Khởi tạo tác tử | Ví, VP tại mỗi snapshot, cấu trúc quan hệ | Ví bỏ phiếu, VP từng phiếu | Đủ một phần | Ví không tham gia, đồ thị ủy quyền, chủ thể | Khởi tạo mẫu ví tham gia có điều kiện; tổng thể DAO cần bổ sung. Không cộng VP của cùng ví qua nhiều đề xuất làm tài sản. |
| 4.1.1 Tái hiện phân bố VP | Phân bố từng snapshot | VP đã bỏ, 6 nguồn | Đủ một phần | Toàn bộ số dư đủ điều kiện | Hiệu chỉnh phân bố có điều kiện tham gia; không xem là phân bố cộng đồng. |
| 4.1.2 Tỷ lệ tham gia | Số tham gia và tổng số đủ điều kiện mỗi snapshot | Số ví quan sát, lịch sử phiếu | Chưa đủ | Mẫu số đủ điều kiện, tiêu chí eligibility | Chỉ tính hoạt động lặp lại trong mẫu; turnout thật bắt buộc có mẫu số. |
| 4.1.2 Luật hành vi | Lựa chọn, thời gian, thông tin sẵn có, payoff | Vote, Created, cửa sổ | Đủ một phần | Động cơ/đáp ứng hối lộ, thông tin ngoài chuỗi | Hiệu chỉnh thời gian bỏ phiếu trên mẫu; luật chiến lược phải giả định. Tránh dùng thông tin tương lai. |
| 4.2.1 Baseline token-weighted | Choices, rule, snapshot và phiếu đầy đủ | VP theo tài sản, Threshold, Status | Đủ một phần | P0 tại phần 2 | Có thể chuẩn bị schema; chưa xác nhận Baseline tái hiện lịch sử. |
| 4.2.2 Quadratic Voting | Credits, chi phí vote, identity, quy tắc phân bổ/ủy quyền | VP từng ví tham gia | Đủ một phần | Cơ chế credits và chống Sybil | Biến đổi sqrt(VP) chỉ là đối chứng trọng số nếu chưa định nghĩa ngân sách và chi phí quadratic. Phải công bố giả định và đánh giá chia ví. |
| 4.2.3 Vote-Escrow | Tài sản khóa, thời hạn, hàm decay, lịch sử unlock | Không có lịch sử khóa | Chưa đủ | Toàn bộ lock data và tham số | Cơ chế giả định, không hiệu chỉnh thực nghiệm từ phiếu đơn thuần. |
| 4.2.3 Capping | Đơn vị cap, mức cap, cách tính theo người/ví/đại biểu | VP ví đã tham gia | Đủ một phần | Định nghĩa cap, chủ thể và phản ứng chia ví | Dùng kịch bản giả định sau khi chốt đơn vị; không ngầm coi cap ví là cap người. |
| 4.2.x Sybil | Cụm cùng chủ, chi phí lập ví/chia tài sản, eligibility | Địa chỉ ví | Chưa đủ | Liên kết chủ thể có căn cứ | Không nhận diện Sybil thực tế; mô hình số ví/chi phí chia phải giả định và phân tích độ nhạy. |
| 4.3.1 Tỷ lệ thành công | Tiêu chí thắng, đối thủ, ngân sách, phân phối hành vi, số lần thử | Outcome lịch sử ở dạng Status | Chưa đủ | Thiết kế thực nghiệm mô phỏng | Chỉ thiết kế sau khi Baseline đạt kiểm chứng; outcome quan sát không phải xác suất tấn công. |
| 4.3.1 Chi phí tấn công | Huy động VP và cost curves | MANA price ngày và VP | Đủ một phần | Vay/thuê/bribe/liquidity/payoff | Tách VP tối thiểu khỏi chi phí tiền; chưa tính USD như kết quả thực nghiệm. |
| 4.3.2 Gini | Định nghĩa đối tượng và phân bố VP | Ví tham gia từng đề xuất | Đủ một phần | Tổng thể ví đủ điều kiện, identity | Gini/HHI theo ví tham gia tính được; không diễn giải là bất bình đẳng toàn DAO hoặc theo người. |
| 4.3.2 Độ trễ | Mở, gửi phiếu, đóng, xếp hàng, thực thi/hủy | Started/Created/Ended | Đủ một phần | Queue/execute/cancel timestamps | Tính trễ bỏ phiếu; trễ thực thi và time-lock cần dữ liệu thêm. |
| 4.4 Độ nhạy | Miền hợp lý, nguồn tham số, tiêu chí đo | Một phần phân bố VP và thời gian | Đủ một phần | Miền tham số kinh tế/hành vi | Lập kế hoạch biến thiên; chưa chạy Monte Carlo hoặc chọn miền số tùy ý. |
| 4.5.1–4.5.2 DAO Risk Simulator | Schema chuẩn, provenance, flags, units, rules, contract metadata | Raw và báo cáo kiểm tra | Đủ một phần | Bộ đầu vào đã duyệt và phạm vi áp dụng | Chuẩn bị hợp đồng dữ liệu, chặn kết quả khi thiếu rule/snapshot/cost; chưa viết công cụ trong nhiệm vụ. |

**Time-lock:** Đề cương hiện chỉ nêu hai nhóm phòng thủ QV và Vote-Escrow/Capping; không có mục time-lock riêng. Đề xuất xử lý mặc định ở mức thiết kế: phân biệt (i) khóa tài sản trước/cùng snapshot để xác định VP và (ii) trì hoãn thực thi sau biểu quyết. Đây là hai cơ chế khác nhau. Time-lock thực thi nên là một lớp quy trình của Baseline có đối chứng bật/tắt hoặc có thay đổi tham số; chỉ trở thành “kịch bản phòng thủ riêng” khi nhóm chính thức bổ sung vào đề cương. Dữ liệu hiện có chưa xác nhận trạng thái lớp này trong 2021–2023; không tự thêm kịch bản hay đồng nhất với vote-escrow.

## 4. Các chỉ số có thể tính toán ngay

Chỉ sử dụng quan sát đã kiểm tra và ghi rõ mẫu:

1. **Quy mô và mức đối soát:** số phiếu/ví/đề xuất, số khóa không ghép, chênh Votes và tổng VP; báo cáo đã tính ở phần 1–2. Chênh lệch là kết quả kiểm tra, không phải ước lượng thao túng.
2. **Tổng VP theo nhãn quan sát:** `S[j,c] = sum(Total VP của phiếu thuộc đề xuất j và nhãn c)`. Giữ nguyên lựa chọn ngoài Yes/No và literal N/A. Với final, đếm chuẩn hóa có 27.628 phiếu Yes, 10.085 No; đây là **số phiếu**, không phải số VP.
3. **Tập trung VP tham gia:** theo từng đề xuất, `s_i = VP_i / sum(VP_i)`; top-k = tổng k tỷ phần lớn nhất, HHI = tổng `s_i²`. Gini có thể dùng `2*sum(i*x_i)/(n*sum(x_i)) - (n+1)/n` với VP tăng dần, n>0 và tổng VP>0. Phải ghi mẫu ví tham gia; không cộng VP của một ví qua nhiều snapshot để đo tài sản.
4. **Cấu phần VP:** tỷ trọng VP theo MANA/LAND/Names/Wearables/Delegated/Rental trên mẫu quan sát. Delegated VP dương ở 9.893 phiếu gốc; không cộng lại vào Total VP.
5. **Thời gian:** khoảng `Created-Started`, độ dài `Ended-Started`, trễ tương đối `(Created-Started)/(Ended-Started)` khi mẫu số dương; phân phối theo loại/đề xuất. Đây là trễ gửi phiếu, không phải trễ thực thi. Giữ timestamp đầy đủ, không tự chặn giá trị sai về [0,1].
6. **Lịch sử hoạt động:** số phiếu quá khứ trước mỗi timestamp và lặp lại tham gia trong mẫu. Không gọi tần suất này là xác suất tham gia của tất cả ví đủ điều kiện; tránh dùng phiếu tương lai để xác định lịch sử hiện tại.
7. **Chênh lệch và khoảng cách ngưỡng mô tả:** chênh tổng VP Yes–No của mẫu đã nhận diện nhãn, khoảng cách giữa đại lượng quan sát và Threshold với ghi chú chưa xác minh đại lượng ngưỡng. Chưa gọi đây là chi phí tấn công.

Để chuẩn bị 3.3.1, có thể ghi trước **công thức có điều kiện**, không tính kết quả tấn công trong nhiệm vụ này: nếu rule nhị phân thật sự là Yes thắng khi `Y>N`, phe No muốn vượt bằng VP mới cần `x>Y-N`; nếu chuyển VP đang ở Yes sang No thì cần `x>(Y-N)/2`. Điều kiện hòa, threshold, tập ví có thể chuyển, độ chia nhỏ của VP và tính khả thi phải được thêm vào trước khi gọi là mức tối thiểu. Với VP liên tục và bất đẳng thức nghiêm ngặt, điểm biên có thể chỉ là cận dưới, không phải mức tối thiểu đạt được. Không nhân x với giá MANA để định giá toàn bộ VP.

Không tính tỷ lệ tấn công, cân bằng Nash hay mô phỏng các cơ chế trong báo cáo này. Những đầu ra cũ có tên simulation được phân loại theo nguồn, không chạy lại hoặc xem là kết quả mới.

## 5. Các thông số cần giả định

Không chọn giá trị số khi chưa có căn cứ. Các giả định sau thuộc bước thiết kế về sau, không phải dữ liệu quan sát:

| Tham số | Vì sao chưa quan sát được | Hướng kiểm tra độ nhạy sau này |
|---|---|---|
| Utility/lợi ích từ kết quả, chi phí đạo đức và cơ hội | Phiếu không cho biết sở thích/cardinal payoff | Thay cấu trúc utility và mức tương đối; không chỉ thay trung bình |
| Giá chấp nhận hối lộ, xác suất chấp nhận, cam kết thanh toán | Không có giao dịch hoặc hợp đồng hối lộ được gắn sự kiện | So sánh dạng hàm và mức dị biệt; tách giả định hối lộ khỏi bằng chứng thực tế |
| Ngân sách, mục tiêu và thông tin của phe tấn công | Không được công bố trong file | Biến thiên theo quy mô VP/lợi ích có nguồn; xét thông tin đầy đủ và hạn chế |
| Chi phí mua/vay/thuê, thanh khoản và trượt giá | Chỉ có OHLC MANA ngày | So sánh đường chi phí và giới hạn khả dụng; gắn khoảng sau khi có dữ liệu |
| Phân bố VP của người không bỏ phiếu | Không có tổng thể số dư | Ưu tiên thu thập; nếu dựng tổng thể giả định phải tách khỏi mẫu thực và so nhiều họ phân bố |
| Hành vi tham gia và đáp ứng tín hiệu | Không quan sát phản thực tế, tin ngoài chuỗi | So luật hành vi, dị biệt tác tử và điều kiện đề xuất; giữ tập kiểm định theo thời gian |
| Số ví cùng chủ, chi phí chia ví và chuyển tài sản | Ví không phải người; thiếu nhãn chủ thể | Quét cấu trúc cụm và chi phí; không gán nhãn Sybil cho ví thật |
| QV: credits, giá vote, nạp lại, ngân sách và identity | Không phải cơ chế có sẵn trong dữ liệu | Thử các quy tắc cấp credits và mức chống Sybil; phân biệt sqrt trọng số với cơ chế quadratic đầy đủ |
| Vote-escrow: thời hạn, hàm trọng số/decay, tỷ lệ khóa | Không có lock history | Thay dạng hàm, điều kiện khóa và phản ứng tham gia; không chọn thời hạn tùy tiện |
| Capping: mức, đơn vị và xử lý ủy quyền | Không có đặc tả cơ chế phản thực tế | Cap ví/đại biểu/chủ thể và phân chia trước snapshot; giữ ngân sách nhất quán |
| Time-lock: độ trễ, xác suất phát hiện/hủy và hành vi giám sát | Thiếu sự kiện queue/execute/cancel trong mẫu | Tách thời gian chờ bắt buộc khỏi phản ứng phát hiện; dùng lịch sử thực thi khi có |
| Nguồn ngẫu nhiên, số lần lặp và tiêu chí thành công | Chưa thiết kế mô phỏng | Chọn theo độ chính xác ước lượng/độ hội tụ sau này, không tự gán trong kiểm tra dữ liệu |

Block snapshot và rule lịch sử là sự kiện thực tế cần thu thập, **không nên thay bằng giả định nếu mục tiêu là tái dựng Decentraland thực tế**. Có thể giả định chúng trong một mô hình lý thuyết riêng với phạm vi được công bố rõ.

## 6. Các vấn đề cần My bổ sung

Theo thứ tự phụ thuộc:

1. **P0 – Hồ sơ thu thập và completeness:** URL/API/truy vấn xuất, ngày giờ thu thập từng bảng, schema, bộ lọc VP/loại/trạng thái, phân trang, tiêu chí Votes, chính sách phiếu thay thế, checksum và nhật ký lỗi. Cần giải thích chênh 50.022 lượt phiếu công bố so với quan sát và 631 phiếu không ghép, không chỉ xác nhận “đã làm sạch”. Xin metadata cho 129 Snapshot ID trong danh sách chẩn đoán.
2. **P0 – Proposal metadata lịch sử:** `Proposal ID`, `Snapshot ID`, `space`, `created`, `start`, `end`, `snapshot` block, network/chain ID, block hash/timestamp, `choices[]`, voting system/type, strategies/version/params, validation, quorum/threshold và điều kiện áp dụng, tie-break, total score và `scores[]` theo từng option, thời điểm lấy kết quả. Cần để tái dựng đúng phiên bản và kiểm định flash loan.
3. **P0 – Phiếu chuẩn:** vote ID, voter, proposal key, created, choice payload nguyên gốc, vp và vp_by_strategy, chữ ký/IPFS nếu có, trạng thái thay thế/thu hồi và bản xuất không bỏ lựa chọn N/A. Không mặc định 33 xung đột nhãn/chỉ số là lỗi nhập; cần choices chuẩn.
4. **P1 – Lịch sử ủy quyền và số dư:** delegator/delegate, chain/space, block bắt đầu/kết thúc, revoked/override; số dư tài sản đủ điều kiện của **cả ví bỏ phiếu và không bỏ phiếu** tại snapshot; lịch sử rental và scoring để tránh cộng trùng. Không yêu cầu tự suy ra người sở hữu từ địa chỉ.
5. **P1 – Tài liệu Chương 2 và pipeline:** bản Chương 2, codebook và tiêu chí mẫu mà My thực sự dùng; script tạo completed_candidate; xác nhận khác biệt giữa mẫu bài gốc 32.085 và mẫu final 37.713; quyết định về binding/poll/draft. Nếu cần tái lập bài gốc, xin `.dta` hoặc môi trường Stata cùng log, không chạy hồi quy chỉ để có một file “đầy đủ”.
6. **P1 – Kinh tế:** số tiền/đơn vị của grant hoặc lợi ích mục tiêu có căn cứ; giá và thanh khoản tài sản ở thời điểm thích hợp, thị trường vay/thuê, kỳ hạn/lãi/phí, gas thực tế cho giao dịch có liên quan. Giá MANA đóng ngày chưa đủ cho mọi loại VP hoặc chi phí quyết định intraday.
7. **P1 – Thực thi:** execution transaction hash, contract và version, queue/execute/cancel timestamps, kết quả hủy/phủ quyết, time-lock thực áp dụng. Cần đo độ trễ đầy đủ và thống nhất phạm vi time-lock trong đề cương.
8. **P2 – Bằng chứng hành vi nếu có:** khảo sát, giao dịch/contract hối lộ gắn sự kiện, nhãn cụm ví có phương pháp và mức tin cậy. Không có thì ghi là không quan sát được, dùng giả định lý thuyết và tránh cáo buộc thao túng.

## 7. Kết luận về mức độ sẵn sàng

**Chương 3:** Đủ để chuẩn bị không gian ví tham gia, mô tả VP theo nguồn, thời gian và cấu trúc trò chơi ở mức lý thuyết. Mục 3.1 triển khai được một phần nếu utility và chi phí chưa được gắn nhãn thực nghiệm. 3.2.1 chỉ có thể là trò chơi hối lộ giả định; dữ liệu này không chứng minh hối lộ. 3.2.2 chưa đủ để khẳng định flash loan khả thi. 3.3 có thể mô tả tập trung và biên VP trên mẫu quan sát; kết luận về ngưỡng lật kết quả chính thức và chi phí tiền tệ phải chờ xử lý P0 và dữ liệu kinh tế.

**Chương 4:** Đủ để chuẩn bị schema và dữ liệu hiệu chỉnh có điều kiện cho **các ví đã bỏ phiếu**. Chưa đủ hiệu chỉnh turnout toàn cộng đồng, Sybil theo chủ thể, hành vi hối lộ, vote-escrow, chi phí tấn công hay độ trễ thực thi. Những tham số này cần dữ liệu mới hoặc giả định và độ nhạy. Phân tích Gini theo ví tham gia được, Gini toàn DAO chưa được.

**Có thể bắt đầu Baseline hay chưa?** Có thể bắt đầu bước thiết kế đầu vào và tiêu chí nghiệm thu, nhưng **chưa nên xây dựng/chạy Baseline và công bố là tái hiện Decentraland thực tế**. Trước hết cần khép chênh phiếu/VP và xác minh choices, snapshot, rule. Ngay cả 68 đề xuất binding final khớp số phiếu/tổng VP mới chỉ là ứng viên cho bước xác minh tiếp, chưa phải mẫu đạt đầy đủ mọi điều kiện. Không triển khai Baseline trong nhiệm vụ này theo yêu cầu.

Tập trung VP cao, thắng sát nút, delegated VP lớn hoặc chênh dữ liệu đều **không phải bằng chứng đã xảy ra thao túng**. Mọi kết quả chỉ liên quan giai đoạn dữ liệu 2021–2023; không đại diện tự động cho hệ thống hiện tại năm 2026.

## 8. Kế hoạch triển khai tiếp theo

1. Dùng ngay `audit_dao/proposal_reconciliation.csv` và `unmatched_raw_votes.csv` để gửi yêu cầu dữ liệu cụ thể cho My. **Bước kỹ thuật đầu tiên:** chốt đặc tả bản xuất và lập bảng đối soát ở cấp Snapshot ID với `observed_votes`, `published_votes`, `observed_vp`, `published_vp`, lý do chênh và bằng chứng. Bảng chênh đã được tạo; tiếp theo cần tìm nguồn giải thích, chưa cần ABM.
2. Bổ sung metadata lịch sử và danh sách lựa chọn; xác định chính sách parse N/A, hai loại ID, đơn vị %, UTC, phiên bản rule và scoring. Không dùng chính sách NA mặc định cho trường nhãn lựa chọn.
3. Thiết kế bảng chuẩn độc lập với raw: proposal, vote, scoring snapshot, delegation, price và execution. Mỗi dòng phải mang source file/hash/record, thời điểm thu thập, thời điểm hiệu lực, quality flags. Không đặt `proposal_id` cho hai loại khóa khác nhau.
4. Định nghĩa tập đủ điều kiện bằng cờ thay vì xóa: ghép khóa, VP đúng, thời gian đúng, không trùng, choices được kiểm chứng, vote coverage được giải thích, rule lịch sử xác nhận, trạng thái đủ điều kiện và phạm vi binding. Tập excluded giữ nguyên lý do và số lượng.
5. Tái dựng kết quả chính thức trên các đề xuất đã đủ điều kiện, đối chiếu score từng option, threshold và Status. Trước khi có dữ liệu thực thi, không coi việc dự đoán passed là dự đoán enacted. Đây là việc kiểm chứng dữ liệu tiếp theo, không phải mô hình tấn công.
6. Chốt phạm vi tổng thể tác tử và thu thập số dư/delegation của người không bỏ phiếu nếu mục tiêu là mô phỏng toàn DAO. Chốt nguồn giá, khả năng huy động, utility giả định, QV, cap, vote-escrow và vai trò time-lock.
7. Chỉ sau khi người dùng yêu cầu giai đoạn tiếp theo và đầu vào đạt tiêu chí mới đặc tả ODD, xây Baseline, kiểm định rồi thiết kế các kịch bản và Monte Carlo. Đầu vào tách thông tin lịch sử dùng hiệu chỉnh khỏi giai đoạn kiểm chứng; không dùng tổng kết cuối cuộc bỏ phiếu làm tín hiệu sẵn có đầu cuộc.

### Hồ sơ kiểm chứng đi kèm

- [Kiểm kê và SHA-256](audit_dao/inventory.csv).
- [Schema, kiểu dữ liệu và phạm vi từng trường](audit_dao/profiles.md).
- [Đối soát từng đề xuất](audit_dao/proposal_reconciliation.csv).
- [Phiếu không liên kết được](audit_dao/unmatched_raw_votes.csv).
- [Kết quả kiểm tra chính](audit_dao/results.json) và [kiểm tra bổ sung](audit_dao/extra.json).

Các nguồn ngoài chỉ hỗ trợ giải thích cơ chế ở mục 2.4; mọi số lượng trong báo cáo được lấy từ file cục bộ và phép kiểm tra, không lấy từ tài liệu web. Không có dữ liệu gốc bị sửa/xóa, không có chương luận văn hoặc mô hình ABM/tấn công được tạo.
