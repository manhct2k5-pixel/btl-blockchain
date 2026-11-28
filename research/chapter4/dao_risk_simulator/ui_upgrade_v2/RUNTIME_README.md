# DAO Risk Simulator · Giao diện V2

Bản này cải tiến giao diện và thao tác, giữ nguyên service, mô hình và dữ liệu nghiên cứu. Bản phát hành Chương4 trước đó vẫn được lưu riêng.

Giải nén toàn bộ, mở terminal tại thư mục dao_risk_release rồi chạy với Python3.12:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run chapter4/dao_risk_simulator/app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
~~~

Mở http://127.0.0.1:8501. Có thể thêm --server.port 8503 nếu cổng đang dùng. Mô hình chạy cục bộ, không gửi giao dịch blockchain.

Từ màn hình đầu, dùng lối tắt để bắt đầu thiết lập, khám phá dữ liệu hoặc nạp JSON. Trang cấu hình nhóm các bước và đưa lịch/utility vào phần nâng cao. Quyền thông tin SPLIT vẫn phải cấp tường minh; chọn nhãn informed không tự cấp grant. Kết quả hiển thị kết luận, outcome và biểu đồ trước; bảng máy đọc/manifest nằm trong phần chi tiết.

TW/QV/Capping đối chứng cùng world; VE thuộc nhóm MANA/khóa riêng. TypeA tái trọng số dữ liệu đã có, TypeB chạy lại mô hình khi bấm nút. Không có điểm rủi ro thực tế0–100. Unknown/NOT_READY/INFEASIBLE và tỷ lệ không có mẫu số giữ đúng nghĩa.

Để kiểm runtime và luồng giao diện:

~~~powershell
.\.venv\Scripts\python.exe -m pytest release_tests chapter4/dao_risk_simulator/tests/test_ui.py -q -p no:cacheprovider
~~~

Các JSON demo trong chapter4/dao_risk_simulator/demos/ có thể nạp lại. Gói dữ liệu là tập cắt B binding cần cho explorer, có nguồn/hash trong RELEASE_SOURCE_MANIFEST.json. Đây không phải bản sao toàn bộ repository và không chứa mọi tệp cho các runner nghiên cứu cũ. Chỉ dùng lệnh kiểm ở trên trong gói tối thiểu.
