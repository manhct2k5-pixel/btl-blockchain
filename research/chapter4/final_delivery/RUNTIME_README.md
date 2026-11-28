# DAO Risk Simulator · Gói chạy tối thiểu

Giải nén toàn bộ ZIP, giữ nguyên cấu trúc. Dùng Python 3.12 từ thư mục chứa README này:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run chapter4/dao_risk_simulator/app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
~~~

Mở http://127.0.0.1:8501. Không cần quyền truy cập thư mục repository ban đầu. Cài thư viện cần package index hoặc bộ wheel tương ứng; sau cài đặt mô hình chạy cục bộ, không gửi giao dịch blockchain.

Để kiểm tra gói runtime:

~~~powershell
.\.venv\Scripts\python.exe -m pytest release_tests chapter4/dao_risk_simulator/tests/test_ui.py -q -p no:cacheprovider
~~~

Gói gồm mã mô hình giữ nguyên, dữ liệu B binding cần cho explorer, các cấu hình/đáp số demo và bộ kiểm runtime/UI. Metadata/phiếu/Baseline được cắt theo đúng 1.023 Snapshot ID, giữ tất cả cột và giá trị nguồn. Nguồn đầy đủ và SHA trước/sau cắt ghi trong RELEASE_SOURCE_MANIFEST.json; đây là bản cắt phục vụ chạy ứng dụng, không giả là tệp gốc đầy đủ.

Đây không phải bản sao toàn bộ repository nghiên cứu. Các runner nghiên cứu/manifest bảo vệ cũ có thể tham chiếu tệp nằm ngoài gói tối thiểu; không dùng chúng để ghi kết quả vào gói. Đợt hồi quy đầy đủ 505 bài được kiểm riêng trên repository đầy đủ trong venv sạch, có log trong bộ final_delivery. Kiểm runtime không thay thế đợt hồi quy đó.

Sáu khu vực của app gồm Tổng quan, Dữ liệu DAO, Cấu hình & thực thi, So sánh cơ chế, Độ nhạy, Tái lập & xuất. Để demo, chọn SPLIT/world9, cấp grant ngoại sinh, chạy đối chứng TW/QV/CAP; VE dùng mẫu MANA riêng. Các JSON demo nằm trong chapter4/dao_risk_simulator/demos/ và có thể nhập qua giao diện.

Kết quả là Cấp A theo giả định. Không phải xác suất tấn công thực tế; không có risk score0–100 hay giám sát thời gian thực. Phân bổ tổng quát và khoản vay nắm giữ chưa đầy đủ giữ NOT_READY. Type A tái trọng số dữ liệu cũ; Type B chỉ chạy khi bấm nút. Mẫu số0 hiển thị không xác định.
