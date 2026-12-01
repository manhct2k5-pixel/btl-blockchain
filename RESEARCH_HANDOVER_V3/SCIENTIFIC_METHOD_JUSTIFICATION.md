# Cơ sở khoa học

V3 tổng hợp Empirically Anchored Conditional ABM with Robust Counterfactual Analysis. Không tài liệu nào dưới đây được quy là tác giả của toàn bộ kiến trúc này.

1. Goldberg và Schär (2023), DOI 10.1016/j.jbusres.2023.113764, cung cấp cách tiếp cận thực chứng về biểu quyết Decentraland. V3 tính phân bố VP và tập trung trên phiếu quan sát, không suy ra mức VP của toàn bộ người đủ quyền.
2. Ian Appel và Jillian Grennan (2023), DOI 10.1257/pandp.20231119, nghiên cứu quyền kiểm soát quyết định. V3 tách tỷ trọng VP và phép rút phiếu; chỉ tiêu một ví lớn không phải bản tái lập đầy đủ bộ ước lượng của họ.
3. Andrea Peña Calvín, David Duenas-Cid và Junaid Ahmed (2025), HICSS58, phân biệt quyền lực nắm giữ và được sử dụng. Tác giả Ahmed ở bài này khác Ali Ahmed ở tài liệu ủy quyền. Không tự tạo DOI khi trang nhà xuất bản không cung cấp.
4. Chuwen Lu, Tingru Cui, Libo Liu và Peng Wang (2023), PACIS159, sử dụng ERGM cho hành vi tham gia. V3 kế thừa tính dị biệt, không nhận là tái lập ERGM hoặc nhận diện quan hệ nhân quả của mức VP.
5. Ali Ahmed, Vote Delegation and Conformity in DAO Governance, CAIS59(58), được trang nhà xuất bản ghi “In press” tại thời điểm kiểm tra. V3 lưu metadata, commit và mã Stata, dùng phép tách strategy delegation và thông tin hiện thời; không nhập hệ số tương quan thành hệ số phản ứng chính sách.
6. Christian Troost và cộng sự (2023), DOI 10.1016/j.envsoft.2022.105559: tính hợp lệ gắn với mục đích và tiền đề. V3 tách độ đúng cơ học, dự báo theo thời gian và khả năng chuyển giao QC1. Một mô hình có điều kiện không chứng minh M0 toàn cục cũ đã đạt.
7. Volker Grimm và cộng sự (2005), DOI 10.1126/science.1116681: kiểm tra nhiều mẫu hình, không chỉ fit tỷ lệ pass. Grimm và cộng sự (2020), DOI 10.18564/jasss.4259: giao thức ODD cho mô tả mô hình. Văn bản ODD không thay kiểm định thực nghiệm.
8. Charles F. Manski (2011), DOI 10.1146/annurev-economics-061109-080359: lựa chọn chính sách khi hiểu biết không đầy đủ. V3 công bố tập giả định, không coi dải độ nhạy là khoảng tin cậy thực nghiệm cho hành vi QC1.

Tính đơn điệu và nghiệm tới hạn được chứng minh trực tiếp từ tổng các hàm min liên tục, tăng theo alpha. Bootstrap ghép cặp giữ cùng proposal và cơ chế, lấy tháng làm cụm để không coi từng phiếu hoặc seed là quan sát độc lập. Điều chỉnh Bonferroni cho 12 so sánh gộp đã định trước. Tất cả133 proposal có liên hệ qua mạng ví lặp lại; bootstrap tháng chưa giải quyết đầy đủ phụ thuộc dài hạn. Do đó CI cần giả định về phụ thuộc theo thời gian, không phải chứng nhận chính sách.

LITERATURE_MATRIX.csv/xlsx trình bày phương pháp gốc, phần kế thừa, triển khai và giới hạn. LITERATURE_BIBLIOGRAPHY.csv lưu metadata xác minh từ Crossref/trang nhà xuất bản. SOURCE_LOG và SOURCE_REFRESH_V3 cùng raw/meta lưu tình trạng truy cập, kể cả lỗi. Không coi abstract là đã đọc toàn văn; một số toàn văn DOI bị chặn và chưa kiểm chứng đầy đủ nội dung chi tiết.
