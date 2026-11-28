# Kiểm toán tính nhất quán Chương 4

Phạm vi là đối chiếu và biên tập, không thay cơ chế, hành vi hoặc kết quả đã chốt. Dùng CH3_MASTER_DRAFT/CH3_TO_CH4_INTERFACE, các bản 4.1–4.2 đã hoàn tất, 4.3 audit V2, 4.4 audit V2 và hồ sơ ứng dụng 4.5. Toàn bộ 1.967 tệp có trước đợt này được đóng băng bằng SHA-256.

| Mã | Vấn đề xuyên mục | Xử lý trong bản tích hợp |
|---|---|---|
| A01 | “Tác tử” đôi khi chỉ ví, đôi khi là bên có ngân sách | Ví i, đề xuất j, chủ thể nguồn lực p; nhiều ví có thể cùng p theo giả định; không suy danh tính thực |
| A02 | Token-weighted dễ bị hiểu chỉ dùng MANA | TW/CAP dùng Total VP của đề xuất, đã gồm strategy/delegation; VE mới dùng MANA khóa riêng |
| A03 | VP margin Chương 3 bị hiểu thành tiền tấn công | Giữ S1/S2/S3 là biên VP/cận có điều kiện; không chuyển thành USD hay chi phí tối ưu |
| A04 | Epsilon có thể bị tính thành chi phí thêm | Delta utility vượt epsilon mới hành động; epsilon là ngưỡng, không trừ hai lần |
| A05 | Cân bằng lý thuyết bị đồng nhất driver ABM | Chương 3 giữ điều kiện menu/hữu hạn và SPNE; driver 4.3 là chính sách hành vi khai báo, không bộ giải Nash tổng quát |
| A06 | Một outcome policy cho mọi kỳ lịch sử và phản thực tế | Tách Governance ứng viên lịch sử khỏi strict majority giả định không quorum của đối chứng cơ chế |
| A07 | QV floor căn ở tài liệu sớm | Dùng căn thực theo ví với chứng nhận số học; không đồng nhất QV cổ điển hoặc toàn bộ Snapshot QV |
| A08 | Trần theo ví bị gọi trần theo người | C_cap theo ví, 100.000 VP là giả định; không tự xác minh người hay chống Sybil |
| A09 | VE được xếp cùng MAIN hoặc kế thừa tham số Curve | VE có MANA/lịch riêng, Tmax31.536.000 giây theo nghiên cứu; không chuyển VP hỗn hợp thành MANA |
| A10 | Phân bổ tại snapshot và trước snapshot | Dữ liệu sinh dùng snapshot−1; grant V2 yêu cầu allocation<snapshot. Không suy bảo đảm pre-snapshot từ một nhãn |
| A11 | Interface 4.1 không công bố proposal sớm nhưng SPLIT biết kế hoạch | Grant kế hoạch là quyền ngoại sinh riêng, kiểm actor/content/timeline, không lấy archive như thông tin biết trước |
| A12 | So cơ chế bị diễn giải như tác tử tối ưu lại toàn bộ chiến lược | Giữ niềm tin/luật đã khai báo; chưa có phản ứng tối ưu nội sinh đầy đủ theo cơ chế hoặc learning |
| A13 | Không hành động và thất bại bị nhập | eligible/attempted/success/policy_success tách; ngoài eligible policy_success=null; mẫu số 0 không xác định |
| A14 | Seed4.4 đăng ký4302028 khác seed thực | Giữ seed 4302027 và việc dùng lại world 4.3; bootstrap4302029 tách riêng |
| A15 | Điểm2,91% được gọi ngưỡng chắc chắn/CI hẹp | Nghiệm điểm2,9056%, 75,65% bootstrap có nghiệm trong miền; bỏ CI hẹp, giữ dải chênh lệch pointwise |
| A16 | 282 SPLIT bị dùng thay257 eligible | Giữ generated282/eligible 257/attempted 138; pType A là tỷ trọng trong eligible |
| A17 | Bản 4.3 đã hiệu chỉnh vẫn nói “không SPLIT tương đương” | Bỏ kết luận tương đương; giữ số 17/16/17 và bất đồng cặp2/3,4/4. Không có kiểm định tương đương |
| A18 | TEST_COIN gọi dòng tiền thật/phí mạng; utility gộp tùy tiện | Gọi tiền tổng hợp và phí khai báo; tách utility cá nhân; không quy gas/USD thực |
| A19 | VE 6/128 và 7/128 bị coi mâu thuẫn | Khác cấu hình khóa dị biệt/đồng nhất; VE_0022 giải thích tăng1 success, hành vi không đổi |
| A20 | Gini giảm bị suy an toàn tăng | Chỉ mô tả tập phiếu/điểm, tách cấp ví và chủ thể giả định; không nhận diện nhân quả |
| A21 | Cộng các đợt 158/190/287/380/443/505 thành tổng bài độc lập | Chỉ báo505 bài ở đợt full-repository cuối và 24 lượt runtime/UI riêng; số cũ là các mốc hồi quy có chồng nhau |
| A22 | “Ứng dụng đã kiểm chứng độc lập” thiếu mô tả môi trường | Venv mới không system-site-packages, cùng Windows; ZIP giải nén đường dẫn khác; không gọi là VM/OS độc lập |
| A23 | Nút xuất tồn tại bị coi đủ bằng chứng tải | Đã kiểm native download bằng Playwright, HTTP upload204, JSON bằng nhau và rerun cùnghash; agent-browser cancellation được lưu như giới hạn công cụ |
| A24 | Kết luận4.2 trước đây “chưa MonteCarlo” lặp trong chương hoàn chỉnh | Giữ ý nghĩa kiểm cơ học, bỏ câu trạng thái công việc đã lỗi thời; nối mạch sang4.3 |

## Hệ thống đề mục

Không tìm thấy một mục lục toàn báo cáo độc lập có thể dùng làm chuẩn cao hơn trong hồ sơ được cung cấp. Bản tích hợp giữ 4.1.1–4.1.2, 4.2.1–4.2.3, 4.3.1–4.3.8, 4.4.1–4.4.5 và 4.5.1–4.5.6 theo các bản mới nhất. Tên năm mục chính theo yêu cầu hiện tại. Không tạo 4.2.4 riêng cho Capping hoặc đổi số các tiểu mục vì mục đích trình bày.

Các công thức 4.1–4.5, bảng 4.1–4.7 và hình 4.1–4.4 là hệ đánh số trong bản tích hợp mới. Tệp nguồn giữ nhãn cũ; không thay nội dung hoặc tham chiếu trong bản lưu. Khi ghép Word toàn báo cáo cần cập nhật trường tham chiếu chung theo mẫu của nhóm; đây là thao tác định dạng, không đổi kết quả khoa học.

## Mức kết luận

Không phát hiện mâu thuẫn số đếm còn chưa xử lý trong các bảng chính đã đối chiếu. Các giới hạn bằng chứng vẫn tồn tại và được công bố, không bị coi đã giải quyết nhờ kiểm thử. RQ2 được phục vụ bởi hành vi utility có điều kiện; RQ3 mới được khảo sát trong lịch sự kiện/không gian tổng hợp; RQ4 chỉ so cơ chế trong đối chứng tương thích. Không tuyên bố đã trả lời toàn bộ động lực dài hạn hoặc rủi ro thực tế của DAO.
