# Rà soát nguồn và trích dẫn

## Nguyên tắc

Tài liệu lý thuyết giải thích thiết kế, không thay chứng cứ dữ liệu Decentraland. Mã nguồn công khai chỉ được dùng theo đúng commit hoặc vai trò tham khảo; một trang hiện tại không chứng minh phiên bản đó đã triển khai trong quá khứ. Số liệu thực nghiệm của chương phải trỏ đến JSON/CSV cục bộ đã kiểm, không chỉ trích một bản thảo tổng kết.

## Các nguồn dùng trong bản tích hợp

| Nhãn | Nguồn đã kiểm | Nội dung được hỗ trợ | Điều không suy ra |
|---|---|---|---|
| T1 | Grimm và cộng sự, 2020, JASSS 23(2), 7, DOI10.18564/jasss.4259 | Cấu trúc ODD và mục đích tăng rõ ràng/tái lập | Không tự chứng nhận ABM đạt hiệu lực thực nghiệm |
| T2 | Lalley và Weyl, 2018, AEA Papers and Proceedings 108,33–37, DOI10.1257/pandp.20181002 | Cơ sở QV với chi phí tín dụng bình phương | Không đồng nhất biến thể căn VP theo ví với toàn bộ QV cổ điển |
| T3 | Snapshot quadratic.ts, commit 2c1198f5ead59cff427f2bd63cdb56336cdf351d; bản lưu và SHA trong SOURCE_MANIFEST4.2.2 | Đối chiếu quy trình căn/bình phương/chuẩn hóa của thư viện | Không chứng minh Decentraland đã dùng mã đó trong từng proposal |
| T4 | Tài liệu Curve vote-escrow và mã VotingEscrow.vy commitfa127b1cb7bf83e4f3d605f7244b7b4ed5ebe053 | Nguyên lý quyền suy giảm theo remaining của tài sản khóa | Không kế thừa thời lượng bốn năm hoặc áp thẳng CRV vào MANA |
| T5 | Tài liệu Streamlit AppTest chính thức | Cách kiểm ứng dụng bằng pytest/AppTest | Không thay kiểm browser, ZIP hoặc hiệu lực khoa học của mô hình |

Các trang T1, T2, T4 và T5 đã mở kiểm trực tiếp trong đợt này; tên bài, tác giả chính, DOI và vai trò được đối chiếu. T3 và mã Curve có bản lưu theo commit và SHA cục bộ. Không dùng một bài thứ cấp chưa được viện dẫn trong nội dung chính để kéo dài danh mục tham khảo.

Liên kết gốc: [ODD](https://www.jasss.org/23/2/7.html), [QV](https://www.aeaweb.org/articles?id=10.1257/pandp.20181002), [Snapshot theo commit](https://raw.githubusercontent.com/snapshot-labs/snapshot.js/2c1198f5ead59cff427f2bd63cdb56336cdf351d/src/voting/quadratic.ts), [Curve](https://curve.readthedocs.io/dao-vecrv.html), [Streamlit](https://docs.streamlit.io/develop/concepts/app-testing).

## Nguồn dữ liệu nội bộ

Khởi tạo dùng nguồn phiếu/metadata đã có provenance của data_enrichment và đối soát Baseline. Kết quả trọng số lấy bảng 4.2; Monte Carlo lấy MC_MAIN_RESULTS/MC_MAIN_SUMMARY và PAIRED_COMPARISONS; độ nhạy dùng bản V2 mới nhất cùng dữ liệu world; ứng dụng dùng mã/hợp đồng và các kiểm thực thi trong đợt này. CH4_NUMERICAL_REFERENCE.md liệt kê khóa, mẫu số và số liệu cụ thể.

Các URL công khai không được dùng để hợp thức hóa quyền, ngân sách, deployment hoặc thực thi chưa biết. Những trường đó giữ cờ trong dữ liệu. Ảnh ứng dụng là ảnh chạy thật từ gói giải nén, không ảnh minh họa sinh tự động.

## Việc còn lại khi dàn Word

Giữ nhãn T1–T5 hoặc chuyển đồng loạt sang chuẩn trích dẫn chung của nhóm. Cần đồng bộ chúng với thư mục tài liệu tham khảo toàn báo cáo khi ghép Chương 3; không tạo hai số tài liệu khác nhau cho cùng DOI. Chưa có mẫu Word/chuẩn trích dẫn chính thức của nhóm trong repository, nên không tự nhận đã hoàn tất biên tập kiểu APA/IEEE theo một quy định chưa được cung cấp. Các liên kết và nguồn hiện đủ để chuyển định dạng mà không thay nội dung khoa học.
