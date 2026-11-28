# Kiến trúc ứng dụng

## Lựa chọn công nghệ

Repository đã dùng Python, pandas, numpy và pytest; môi trường có sẵn Streamlit1.64.0 và Plotly7.1.0. Chọn Streamlit để giữ cùng tiến trình Python và gọi trực tiếp module hiện có, giảm lớp chuyển đổi số liệu và phục vụ trình diễn cục bộ bằng một lệnh. Plotly chỉ vẽ các điểm do Python tính; giao diện không tự quyết định outcome bằng JavaScript. Không cần backend giao dịch hay cơ sở dữ liệu mới.

## Ba lớp

| Lớp | Tệp/thành phần | Trách nhiệm |
|---|---|---|
| Mô hình giữ nguyên | initialization/model, behavior.expected_utility, policies, qv_numeric_v2, attack_core, main_patch, information_v2 | Kiểm tra nguồn quyền, hành vi hữu trí, sổ tiền, tính trọng số/outcome và điều kiện tấn công |
| Dịch vụ | service.py, provenance.py | Kiểm tra request, sinh/biến đổi world, gọi mô hình, chuẩn hóa trạng thái, tổng hợp ghép cặp và xuất dữ liệu |
| Giao diện | app.py | Sáu khu vực tiếng Việt, nhập tham số, nút thực thi, biểu đồ, lọc lịch sử, thông báo lỗi và tải tệp |

Luồng một lượt: `app -> service.run_scenario -> information_v2.audited_simulate -> main_patch.simulate -> attack_core.simulate`. attack_core tái sử dụng utility4.1.2 và các hộp phiếu/policy4.2; không sao chép thuật toán vào app. `main_generator.generate_world` tạo thế giới từ hợp đồng4.3 có điều kiện theo family người dùng chọn. Phép alias dùng `modify_alias_count`; VE dùng nguồn MANA/lịch sử khóa và quy tắc phần còn lại khả thi đã kiểm toán4.4. Type A đọc vector/draw bootstrap4.4 V2.

Lịch sử được đọc từ kết quả Baseline/TW/QV/Capping đã chốt, cùng metadata/phiếu nguồn. Chức năng này là khám phá kết quả đã có, không giả vờ vừa chạy lại Governance lịch sử. Không gọi runner lịch sử vì runner có thể ghi vào thư mục cũ.

## Trạng thái và lưu trữ

Request là dữ liệu JSON có schema rõ ràng. Kết quả giữ trong session; không có cache đầu ra mô hình, hàng đợi nền hoặc tính toán không đồng bộ. Batch chạy tuần tự và cập nhật tiến trình thật. Input hash và fingerprint mã kiểm soát kết quả phiên; mã đổi thì bỏ kết quả phiên. Lưu lâu dài qua các nút tải JSON/CSV/Markdown/SVG; các demo/test ghi trong thư mục4.5. Không tự lưu vào nguồn lịch sử.

`module_manifest()` băm mã các lớp phụ thuộc, app/service và hợp đồng sinh. `verify.py` chạy từng phạm vi trong subprocess để tránh xung đột các tên module ngắn của repository. Ứng dụng vẫn cần cấu trúc repository gốc để import, là giới hạn đóng gói của phiên bản này.
