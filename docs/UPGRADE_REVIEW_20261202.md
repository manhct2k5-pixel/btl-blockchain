# Báo cáo rà soát và nâng cấp demo Decentraland DAO

Ngày 02/12/2026. Phạm vi: ứng dụng đang dùng, các pipeline V1/V2/V3 và QC2, dữ liệu nguồn, phương pháp và kết quả đóng băng, kiểm thử mô hình kế thừa, đóng gói và hướng dẫn trình diễn. Không tái hiệu chỉnh mô hình V3 hoặc viết lại dữ liệu nghiên cứu.

## Kết quả chính

Đã bổ sung năm phần trình diễn, khảo sát tích Descartes T×α×tập trung×tham gia×phản ứng×seed, tổng hợp theo mọi kịch bản, ma trận có trạng thái thiếu điều kiện, khoảng bootstrap seed cặp, xuất dữ liệu tái lập và hồ sơ đề xuất thật. Các chức năng bài học, ABM từng lượt và toàn bộ 133 đề xuất được giữ lại.

Lưới chốt trước chạy trong [giao thức](EXPERIMENT_T_ALPHA_PROTOCOL.md): ba T, sáu α, 27 điều kiện, 50 seed, 30 đề xuất/seed, tổng 729.000 dòng cặp. Có 486 ô kịch bản và 18 ô T×α. Thời gian tính toán trên máy này 75,91 giây, không gồm xuất ZIP/Word. Không có α đủ cả hai chỉ tiêu ở mọi điều kiện tại cả ba T. Không có ô R thiếu ở cấp tổng hợp 50 seed; các seed riêng vẫn có thể không xác định R.

| T VP | α đủ mọi điều kiện | Ví dụ đánh đổi tại α 1/5 |
|---|---|---|
| 500.000 | Không tìm được trong sáu mức | R thấp nhất −137,89%; L cao nhất 80,13 đpt |
| 1.000.000 | Không tìm được trong sáu mức | R thấp nhất −88,42%; L cao nhất 66,53 đpt |
| 6.000.000 | Không tìm được trong sáu mức | R thấp nhất 21,56%; L cao nhất 46,73 đpt |

Hai cực trị trong một ô có thể thuộc hai kịch bản khác nhau; không diễn giải thành cùng một quan sát. Có những kịch bản riêng lẻ đạt cả hai nhưng không ổn định trên toàn bộ tập đã chọn. Kết quả này không chứng minh mọi mức α liên tục hoặc mọi chính sách đều bất khả thi. Kết luận chính sách V3 vẫn chưa xác định được α tối ưu cho DAO.

## Những thiếu sót và lỗi đã xử lý

| Vấn đề trước nâng cấp hoặc phát hiện khi triển khai | Nguyên nhân và cách xử lý | Kiểm chứng |
|---|---|---|
| Phải đổi từng T/α, phụ thuộc một seed | Thêm bộ chạy tích tổ hợp, nhiều seed, các luồng ngẫu nhiên phụ thuộc seed chứ không phụ thuộc chính sách | Test thêm T/α không đổi kết quả cũ; tái lập toàn bảng |
| Chưa có lựa chọn α theo mọi điều kiện | Thêm cổng theo số đếm chính xác, trả mọi mức rời rạc, R thiếu thì xám; phân biệt chưa đủ điều kiện với không khả thi | Test baseline 0, cổng 20%/5 đpt, kịch bản bất lợi |
| Backend ABM cũ âm thầm cắt phần lẻ số ví/lượt và thiếu kiểm tra xác suất | Xác thực trước cấp phát mảng; từ chối số lẻ, âm, không hữu hạn, seed sai; giữ nguyên luồng mặc định hợp lệ | Test input không hợp lệ; đường α cũ và cơ chế không đổi |
| Thiếu tên/nội dung/nguồn ở ví dụ lịch sử chính | Join chính xác Snapshot ID với raw metadata và UUID governance; không lấy nhầm liên kết tiền đề trong body | Đủ 133 metadata; kiểm tra UUID của ví dụ |
| Cache tham chiếu có thể lưu None trước khi kết quả được tạo | Khóa cache theo mtime tệp; nhận dữ liệu mới khi xuất hiện | Kiểm tra trực tiếp khi tạo bộ tham chiếu |
| Nguy cơ ZIP cũ đi cùng kết quả chạy mới | Chỉ đóng gói khi nhấn nút; xóa bytes đã chuẩn bị khi chạy mới thành công; chạy lỗi giữ kết quả đã commit | Hai test giao diện mới |
| Dễ nhầm giảm pivotality do chặn với cải thiện quản trị | Xuất riêng blocked, new_pivotal, lost_pivotal_blocked và lost_pivotal_other | Oracle Fraction và tổng hợp từ từng dòng |
| Khó phân biệt mô phỏng lớp học và ABM V3 | Gắn nhãn mô hình tổng hợp, ngân sách giả định, phản ứng chỉ thay tham gia, khác mô hình quá khứ có điều kiện V3 | Giao thức, UI, Word và báo cáo cùng phạm vi |
| Phản ứng làm thay tập người tham gia có thể đổi whale | Giữ định nghĩa V3 cho chỉ tiêu chính từng cơ chế; xuất identity_changed và phép rút địa chỉ whale M0 bổ sung | Cơ học response 0 không đổi danh tính; nhánh giả định được chú thích |
| Hướng dẫn cũ nói Python 3.11 trong khi Num Py chốt mới yêu cầu 3.12 | Chốt Num Py 2.5.5 theo môi trường thực nghiệm; cập nhật hướng dẫn 3.12+, thử môi trường 3.14 mới | Metadata Requires-Python, dependency resolution và smoke bản giải nén |

Không tìm thấy lỗi toán khiến kết quả lịch sử V3 phải thay đổi. Đường pivotality có thể không đơn điệu theo α; đây là tính chất của chỉ tiêu, không phải bằng chứng lỗi biểu đồ. Với phiếu cố định, thông qua QC1 đơn điệu khi α giảm, còn tính quyết định có thể tăng rồi giảm vì phát sinh phụ thuộc hoặc đề xuất bị chặn.

## Đề xuất thật và nguồn

Snapshot `QmchxF8CU2ehk9svKfZUSUCpzqwEsFG6ZDEanQhmdiaEaL`, Draft “Establish a Formal Process for Adding/Removing DAO Committee Members”. UUID `5fd09520-ae73-11ec-87a7-6d2a41508231`. Dữ liệu quan sát:25 ví, T1 triệu, Yes 2.078.227,968961805 VP, No 0; whale 1.056.124,22 VP xấp xỉ 50,82%VP tham gia. Trạng thái hồ sơ `passed`, không đồng nhất với đã thực thi (`enacted=false`).

Nguồn: [hồ sơ gốc](https://decentraland.org/governance/proposal/?id=5fd09520-ae73-11ec-87a7-6d2a41508231), [báo cáo DAO ngày 07/02/2022](https://decentraland.org/blog/project-updates/dao-committee-report-16-2), registry V3 và raw Snapshot/governance đóng băng. Trang governance xác nhận tên đề xuất nhưng không trả body đọc được cho công cụ web; nội dung và phiếu của demo lấy bản lưu raw, không gọi đó là lần thu thập trực tuyến mới. Nguồn POIforum 24018 không truy cập lại được qua công cụ web trong phiên này; dùng bản lưu V3 và SOURCE_REFRESH_V3, không nâng cấp bằng chứng.

Ở α 1/3, QC1 đầy đủ 1.242.749,73 VP qua; sau rút đúng whale, M0 còn 1.022.103,75 VP qua nhưng QC1 còn 909.416,40 VP trượt. Đây là phản thực tế QC1 trên đề xuất thật, không phải QC1 đã triển khai. Bảng sáu α và mô phỏng cùng vector VP/T nằm trong experiments. Mô phỏng cho phép vắng mặt, No và trắng trong khi lịch sử 25 ví đều Yes, nên khác biệt không bị che và không dùng để xác nhận dự báo.

Replay 133 đề xuất được tái tính: tại α 1/3, pass 110→97, pivotal 25→28, blocked 13, new 16, R=−12%, L=9,7744 đpt, đúng V3. Không chỉnh dữ liệu hoặc tiêu chí để tìm nghiệm.

## Kiểm tra dữ liệu và bảo toàn

Đã đọc 2.856 metadata đề xuất và 177.802 phiếu:0 IDđề xuất trùng,0 phiếu trùng theo đề xuất–ví,0 VP không hợp lệ,0 lệch tổng thành phần chiến lược,0 phiếu sau hạn. Đối chiếu từng địa chỉ/VP/lựa chọn của 133 cards với raw:0 sai khác. Mẫu gồm 37 Draft,32 Governance,64 POI.

Ủy quyền: sử dụng `vp` cuối cùng của Snapshot đúng một lần; `vp_by_strategy` chỉ đối chiếu, không cộng tiếp. Không suy ra chủ sở hữu hoặc tách principal/delegate. Không gộp bộ dữ liệu mới chồng lấn. 1.758 bản đặc trưng quá khứ đều có max_observed_end<start. Mô hình minh họa mới không học từ kết quả lịch sử, nên không có vòng tối ưu dùng tương lai.

11.195 tệp nghiên cứu/dataset/archives được bảo vệ theo SHA256 trước/sau không đổi. Kiểm tra relocation riêng đạt 2.117 hash;2 chứng chỉ sinh trước đây được xử lý theo quy ước có sẵn, không ghi lại. Bản sao mã nguồn trước nâng cấp nằm ở artifacts/demo_upgrade_20261202/baseline/working_state.zip. Git đã có thay đổi từ công việc trước; danh sách đợt này so với manifest sao lưu, không coi toàn bộ git diff là thay đổi mới.

## Kiểm thử và giới hạn xác minh

- Đã chạy 734 bài kiểm thử đạt trong 17 nhóm:513 bài mô hình/giao diện kế thừa và 221 bài dự án hiện hành. Không nhóm lỗi. Một kiểm tra đóng băng UI-V2 cũ được deselect theo quy ước từ trước vì mô tả bất biến service đã hết hiệu lực sau bản sửa trước; không gọi đây là chạy mọi assertion không ngoại lệ. Log/XML và lý do nằm trong review/test_results.json.
- Oracle Fraction độc lập so với bộ tính vector nguyên,1/3, đúng T, T0, không ví, không Yes, trắng, zero VP, khôngwhale, hòa VP, rút No, monotonic pass, α 1, M0 piv 0, mẫu số, pairedseed, thêm T/α, export và trạng thái UI đều có kiểm thử.
- Đánh giá thiết kế độc lập: PASS trên 1440 px,768 px,375 px; đã chạy batch bằng trình duyệt, xem bộ tham chiếu, rút ví thật trên mobile; không ghi nhận browsererror. Cùng nhà cung cấp mô hình do môi trường không cung cấp nhà cung cấp khác; không gọi là đánh giá đa nhà cung cấp.
- Pip đã giải được dependency từ môi trường trống; kết quả sạch và offline/ZIP được ghi riêng vào review/portable_verification.json sau khi đóng gói. Chỉ khẳng định trên Windows/Python đã chạy; không xác nhận mọi OS/máy chiếu.
- Word được dựng và phải kết xuất kiểm tra từng trang trước bàn giao. Không có runtime tạo tài liệu chuẩn/Libre Office trong môi trường này, nên dùng python-docx sẵn có và Word native trên Windows để kết xuất EMF/PNG. Không tuyên bố có PDF nếu không tạo thành công.

Chưa thực hiện: thử phần cứng máy khác/điện thoại vật lý/máy chiếu thật; thí nghiệm triển khai DAO; kiểm định hành vi mới ngoài mẫu; bổ sung nhãn đề xuất bình thường; bằng chứng triển khai cấp A; suy luận miền α liên tục mới; CI chính sách có hiệu chỉnh nhiều phép thử. Bộ mới là khảo sát giả định có bất định Monte Carlo, không giải quyết những thiếu hụt này.

## Cập nhật báo cáo V3 được đề xuất

1. Giữ nguyên bảng, kết luận, protocol và các cổng kiểm định V3 đã đóng băng. Thêm phụ lục “Độ nhạy tổng hợp T×α” với ngày chốt, cấu hình, sốseed, thuật toán và toàn bộ đầu ra.
2. Phân biệt nguồn T có căn cứ lịch sử theo loại/thời kỳ với quần thể VP tổng hợp. Thay đổi T trong mô phỏng là câu hỏi độ nhạy mới, không thay T quan sát của từng đề xuất lịch sử.
3. Trình bày mọi mức α đủ điều kiện trong lưới, tránh gọi tối ưu khi chưa xét liên tục/độ ổn định/bằng chứng chính sách. Ghi rõ không có phương án bền vững trong bộ tham chiếu này.
4. Đưa ví dụ DAO Committee và phép rút cùng whale vào phần giải thích cơ chế; đối chiếu tất cả 133 cards để tránh chọn mẫu thuận lợi.
5. Tách H2 đầy đủ và chỉ tiêu đại diện; H3 đại diện trong mô hình tổng hợp không là H3 đã kiểm định thực tế. Khoảng seed 95% không thay bootstrap cụm tháng/hiệu chỉnh V3.
6. Thảo luận đổi danh tính whale khi người tham gia thay đổi, phụ thuộc mới và mất pivotality do chặn; cần mô hình hành vi vượt cổng trước khi khuyến nghị triển khai.

## Đầu ra và tái lập

Mã chính: dao_demo/batch.py, cases.py, batch_views.py, case_views.py, views.py, engine.py. Metadata và bộ tham chiếu nằm ở dao_demo/data. Toàn bộ bảng/ZIP/3 PNG tại artifacts/demo_upgrade_20261202/experiments. Gói chạy trên máy khác tại artifacts/streamlit_demo/Decentraland_BTL_Streamlit.zip. Word mới tại artifacts/demo_upgrade_20261202/Huong_dan_demo_T_Alpha.docx. Danh sách chính xác tệp thêm/sửa cùng hash được tạo ở review/changed_files.json sau hoàn thiện.

Lệnh kiểm tra: `python tools/verify_demo_upgrade.py`; kiểm tra dữ liệu/bảo toàn: `python tools/audit_demo_upgrade.py`; chạy lại lưới: `python tools/run_demo_grid.py`; dựng 3 PNG: `python tools/plot_demo_grid.py` cần Matplotlib; đóng gói: `python tools/package_btl_demo.py`. Các script tạo Word/plot cần bộ thư viện authoring riêng, không cần cho chạy demo. Chi tiết cài và thuyết trình xem [DEMO_BTL.md](DEMO_BTL.md) và Word.
