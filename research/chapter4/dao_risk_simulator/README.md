# DAO Risk Simulator · Mục 4.5

> Giao diện V2: cấu hình ba bước, ví dụ nhanh, kết quả ưu tiên trạng thái và biểu đồ, cùng điều hướng phù hợp màn hình nhỏ. Xem [hướng dẫn và kiểm chứng UI V2](ui_upgrade_v2/README.md). Hồ sơ phát hành V1 trong `chapter4/final_delivery` được giữ nguyên.

Ứng dụng nghiên cứu tiếng Việt chạy cục bộ. Thực thi mô hình Python đã kiểm toán, không kết nối ví hay gửi giao dịch. Các mô phỏng là Cấp A theo giả định, không dự báo xác suất thao túng thực tế.

Từ thư mục gốc repository, dùng Python 3.12:

~~~powershell
python -m pip install -r chapter4/dao_risk_simulator/requirements.txt
python -m streamlit run chapter4/dao_risk_simulator/app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
~~~

Mở **http://127.0.0.1:8501**. Streamlit và các thư viện trên đã có trong môi trường bàn giao; không cần cài lại để chạy ngay. Tệp ứng dụng phụ thuộc các module/dữ liệu trong repository; không di chuyển riêng app.py ra ngoài rồi chạy.

## Trình diễn nhanh

1. Vào **Cấu hình & thực thi**, chọn SPLIT, seed4302027, world9. Đây là ví dụ minh họa đã chọn, không phải một mẫu ước lượng rủi ro.
2. Đánh dấu **Cấp grant thông tin ngoại sinh cho kịch bản**. Grant là giả định tổng hợp có actor/role/content/timeline, không chứng cứ proposer thật.
3. Bấm **Thực thi kịch bản**, hoặc sang **So sánh cơ chế** và bấm **Chạy đối chứng**. TW/QV/Capping dùng cùng nguồn lực và world; VE tách riêng.
4. Sang **Độ nhạy**, chọn Type B, số ví1/2/4/8, bấm chạy lưới. Type A chỉ tái trọng số kết quả 4.4, không sinh world mới.
5. **Tái lập & xuất** cung cấp JSON cấu hình, CSV từng lượt/tổng hợp, manifest, báo cáo Markdown và biểu đồ SVG. JSON có thể nhập lại bằng tệp hoặc ô văn bản, rồi bấm thực thi cấu hình đang nạp.

Các trường advanced JSON chấp nhận đúng schema của mô hình. Muốn chỉnh riêng beliefs/utility/lịch sử khóa từng ví, tải JSON, sửa các trường đã khai báo rồi nhập lại. Không tự điền quyền, tiền hoặc tài sản thiếu.

## Kiểm chứng và tái lập

~~~powershell
python chapter4/dao_risk_simulator/demos.py
python chapter4/dao_risk_simulator/verify.py
~~~

`demos/` gồm năm demo, các biến thể cấu hình/kết quả và điều kiện kỳ vọng. `verify.py` chạy kiểm thử ứng dụng và các phạm vi hồi quy bằng tiến trình mới, ghi log trong thư mục này, không gọi runner ghi kết quả cũ. `PROTECTED_INPUTS.json` được đóng băng một lần; không chạy lại `provenance.freeze()` để thay bằng chứng nguồn. `VERIFICATION.json` ghi số bài thực tế và fingerprint; giao diện báo chưa xác minh nếu mã thay đổi.

Không có cache kết quả mô hình. Kết quả trong phiên chỉ được hiển thị khi phù hợp cấu hình và fingerprint; thay tham số cần bấm chạy lại. Batch1–30 world, lưới2–8 giá trị; không tự chạy Monte Carlo lớn khi kéo thanh điều chỉnh. Thời gian elapsed là thời gian thực thi phần mềm, khác thời gian sự kiện mô phỏng.

Đọc `APP_LIMITATIONS.md`, `DATA_AND_PROVENANCE.md` và `SIMULATION_SERVICE_CONTRACT.md` trước khi diễn giải. Để trống/null giữ nghĩa chưa biết/không áp dụng; tỷ lệ mẫu số0 hiển thị **Không xác định**. Không coi ví lịch sử là người đã xác minh hay kẻ tấn công.

Tài liệu kỹ thuật đối chiếu: [chạy Streamlit](https://docs.streamlit.io/develop/concepts/architecture/run-your-app), [kiểm thử AppTest](https://docs.streamlit.io/develop/concepts/app-testing). Thực thi và kiểm thử dùng phiên bản cài đặt được ghi trong requirements/VERIFICATION, không giả định API của phiên bản khác.

Ảnh giao diện đã kiểm tra: [desktop](screenshots/desktop_overview.png), [đối chứng](screenshots/desktop_comparison.png), [mobile](screenshots/mobile_overview.png). Xem APP_FINAL_REVIEW.md để đối chiếu đầy đủ15 câu hỏi kết luận và LOG_INDEX.md để phân biệt log chính thức với log phát triển.
