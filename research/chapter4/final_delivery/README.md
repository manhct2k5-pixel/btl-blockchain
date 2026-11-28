# Bàn giao Chương 4

Đọc trước CH4_INTEGRATED_DRAFT.md, FINAL_RESEARCH_REVIEW.md và CH4_LIMITATIONS.md. Hồ sơ này hoàn thiện lập luận và kiểm chứng kết quả đã chốt, không thêm cơ chế hoặc thí nghiệm.

## Các thành phần chính

- CH4_INTEGRATED_DRAFT.md: bản tích hợp 4.1–4.5, 7 bảng, 4 hình, 5 công thức.
- CH4_CROSS_SECTION_AUDIT.md: 24 điểm nhất quán, ranh giới thuật ngữ/thông tin/đơn vị.
- CH4_NUMERICAL_REFERENCE.md và NUMERICAL_AUDIT.json: số liệu chuẩn, khóa nguồn và đối chiếu.
- CH4_FIGURE_REGISTER.md, figures/: hình, SVG/PNG, CSV nguồn và đề xuất phụ lục.
- CH4_CITATION_REVIEW.md: nguồn lý thuyết/triển khai và ranh giới chứng cứ lịch sử.
- APP_RELEASE_CHECK.md: venv mới, 505 bài toàn repo, 24 lượt runtime/UI, 5 demo và xuất/nhập thật.
- REPRODUCIBILITY_MANIFEST.json: phiên bản, seed, hash và các bằng chứng.
- DEMO_PRESENTATION_SCRIPT.md: trình diễn khoa học 8–10 phút.
- DAO_Risk_Simulator_Runtime.zip: gói chạy tối thiểu đã giải nén và kiểm, không phải bản sao toàn bộ repository.

## Chạy ứng dụng từ ZIP

Giải nén toàn bộ, mở terminal tại dao_risk_release rồi chạy:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run chapter4/dao_risk_simulator/app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
~~~

Mặc định mở http://127.0.0.1:8501. Nếu cổng đang dùng, thêm --server.port 8502 và mở đúng 8502; đợt kiểm giải nén đã dùng cách này. Cài phụ thuộc cần package index hoặc wheel; chạy mô hình sau cài đặt là cục bộ, không gửi giao dịch blockchain.

Trong thư mục gói:

~~~powershell
.\.venv\Scripts\python.exe -m pytest release_tests chapter4/dao_risk_simulator/tests/test_ui.py -q -p no:cacheprovider
~~~

Kỳ vọng24 lượt kiểm runtime/UI. Các dữ liệu cắt giữ đúng 1.023 Snapshot ID, 63.662 phiếu và 6.004 ví. Manifest trongZIP ghi nguồn/hash trước và sau cắt, mọi cột và giá trị được giữ.

## Kiểm chứng repository đầy đủ

Từ gốc repository, dùng interpreter của venv không kế thừa system-site-packages:

~~~powershell
python -m venv .venv-ch4-audit
.\.venv-ch4-audit\Scripts\python.exe -m pip install -r chapter4/final_delivery/requirements-lock.txt
.\.venv-ch4-audit\Scripts\python.exe chapter4/final_delivery/verify_full_repository.py
.\.venv-ch4-audit\Scripts\python.exe chapter4/final_delivery/verify_demos.py
.\.venv-ch4-audit\Scripts\python.exe chapter4/final_delivery/numerical_audit.py
~~~

Các lệnh kiểm này ghi log tại final_delivery, không gọi runner ghi kết quả nghiên cứu cũ. Không chạy lại delivery_common.freeze() để thay manifest nguồn. Không cần chạy lại Monte Carlo để đọc hoặc dàn báo cáo. Muốn dựng hình từ dữ liệu đã lưu, cài thêm requirements-reporting.txt và chạy render_figures.py.

## Phạm vi tái lập và các log

FULL_REPOSITORY_VERIFICATION.json ghi505 bài/15 phạm vi; EXTRACTED_RUNTIME_TEST_LOG.txt ghi24 lượt riêng, không coi529 là bài độc lập. DEMO_REEXECUTION.json ghi5 demo/8 biến thể khớp đáp số cũ. PLAYWRIGHT_DOWNLOAD_CHECK.json ghi native download, upload204 và cùnghash sau nhập lại. Các log DEVELOPMENT là lần thử công cụ chưa đạt, không thay kết quả cuối.

PROTECTED_INPUTS.json giữhash 1.967 tệp trước đợt này. CHECKSUMS.json băm bộ bàn giao, không tự băm chính nó. Hash kiểm tính bất biến; thực thi kiểm đúng nằm trong log/test riêng. Venv và đường dẫn tạm không được đóng gói, có thể tạo lại bằng lockfile. Gói runtime không chứa mọi tệp cần cho các runner lịch sử, vì vậy hồi quy đầy đủ cần repository nguồn cùng final_delivery.

Nội dung đã sẵn sàng chuyển sang Word về mặt lập luận và nguồn. Chưa có mẫu Word hoặc chuẩn trích dẫn chính thức của nhóm; khi ghép toàn báo cáo cần cập nhật styles, mục lục, số trang và trường tham chiếu, không đổi kết quả. Xem danh mục hình để giữ nguồn/chú thích đúng.
