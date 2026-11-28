# Kiểm tra khả năng chạy và phát hành

## Điều kiện kiểm chứng

Đã tạo venv Python mới tại đường dẫn tạm, với Python 3.12.10, include-system-site-packages=false và PYTHONNOUSERSITE=1 khi chạy kiểm. Đây là môi trường thư viện cô lập trên cùng Windows 11, không phải máy ảo, hệ điều hành mới hoặc máy khác. Không tuyên bố đã kiểm mọi nền tảng.

Năm thư viện trực tiếp giữ đúng phiên bản của ứng dụng: Streamlit 1.64.0, pandas 3.0.6, numpy 1.26.3, Plotly 7.1.0 và pytest 9.1.1. Toàn bộ phụ thuộc gián tiếp thực cài nằm trong requirements-lock.txt. pip check trả “No broken requirements found”. CLEAN_ENV_INSTALL_LOG.txt lưu quá trình cài; FULL_REPOSITORY_VERIFICATION.json ghi interpreter, prefix/base_prefix, phiên bản và phạm vi kiểm.

## Hai lớp kiểm phần mềm

| Lớp | Thực thi | Kết quả |
|---|---|---|
| Repository đầy đủ trong venv mới | 15 phạm vi pytest, mỗi phạm vi trong tiến trình mới | 505/505 bài; 0 lỗi, 0 skip, không collection 0 |
| ZIP giải nén sang đường dẫn khác | 8 bài đóng gói/runtime và 16 bài UI có trong gói | 24/24 lượt; đường dẫn import đều ở bản giải nén |
| Demo đã chốt | Chạy lại 5 demo với 8 biến thể, so kết quả/summary và roundtrip config | Khớp chính xác dữ liệu đã lưu, không ghi đè thư mục demo cũ |

Hai đợt pytest có các bài UI lặp; không gọi 529 là số bài khác nhau. Checksum không được dùng thay cho thực thi. Test logic, dữ liệu, UI và giải nén là các bằng chứng riêng.

## Thao tác ứng dụng thực tế

Streamlit được khởi động bằng interpreter venv từ thư mục giải nén, không thêm repository ban đầu vào PYTHONPATH. Lệnh theo README runtime, chỉ thêm --server.port 8502 để tránh cổng 8501 đang dùng. URL kiểm là http://127.0.0.1:8502. Đã kiểm sáu khu vực, lịch sử 1.023/63.662/6.004 và 943 đối chứng, cấp grant, thực thi TW, đối chứng TW/QV/Capping, Type B đổi số ví và chạy VE từ JSON demo.

Luồng tải/nhập lại được kiểm độc lập bằng Playwright: tải native scenario.json thành công, 22.888 byte, SHA-256 b481f05e6fc9871b257740165b6bcc883a5de8a5c89225ede2925a7e3bc90896; nội dung JSON bằng cấu hình VE đã chốt. Upload nhận HTTP 204; thực thi lại cho cùng input hash a9710ce606213a5a73aeec1430f35200a4dd8d2bf1bd9e36049d3380130b2f9f. Chi tiết ở PLAYWRIGHT_DOWNLOAD_CHECK.json và PLAYWRIGHT_EXECUTION_LOG.txt.

agent-browser từng báo hủy tải và lỗi EOF khi đọc cây truy cập. Các lỗi đó không được ghi là pass. Một lượt Playwright đầu cũng dùng locator input radio bị lớp giao diện chặn; đã đổi sang nhãn mà người dùng bấm. Log thử chưa đạt giữ tiền tố DEVELOPMENT. Kiểm Playwright cuối thành công, không cần sửa mã mô hình hoặc ứng dụng. Không kết luận một nguyên nhân nội bộ trình duyệt chưa được chứng minh.

## Kiểm gói ZIP

DAO_Risk_Simulator_Runtime.zip có 170 tệp, 11.564.507 byte nén, khoảng53,4 MB khi giải nén. Đã kiểm CRC, đường dẫn không tuyệt đối/không có dấu .., và 169hash trong manifest khớp byte bản giải nén. Tệp manifest không tự băm chính nó.

Mã model được giữ nguyên. Các tệp metadata/phiếu/Baseline được cắt đúng tập Snapshot ID của B binding, giữ mọi cột và giá trị; tổng 63662 phiếu/6004 ví và 943assessed được kiểm lại. RELEASE_SOURCE_MANIFEST.json phân biệt các tệp sao nguyên với năm tệp cắt dẫn xuất. Không gọi các bản cắt là toàn bộ nguồn gốc. Không đóng gói cache, venv, kho raw JSON lớn hoặc các ZIP cũ trùng lặp.

Gói này đủ chạy app và kiểm runtime chọn lọc, không chứa mọi đầu vào của các runner nghiên cứu cũ. Hồi quy505 bài cần repository đầy đủ cùng final_delivery. README runtime không yêu cầu chạy những runner sẽ tìm manifest/tệp ngoài gói.

## Kết luận

Ứng dụng đủ điều kiện trình diễn cục bộ từ gói bàn giao trong môi trường đã nêu. Năm demo và các luồng chính đã thực thi. Các giới hạn khoa học, chức năng NOT_READY và khác biệt giữa kiểm venv với OS độc lập phải tiếp tục được giữ trong báo cáo. Hồ sơ không xác nhận khả năng dự đoán rủi ro thực tế hoặc độ tương thích mọi máy.
