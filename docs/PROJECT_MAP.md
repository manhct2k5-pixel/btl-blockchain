# Bản đồ dự án hiện tại

## Bắt đầu từ đây

Nhánh mới: `dao_demo/adaptive.py` tìm điểm gãy chính xác và phân rã chuyển trạng thái; `dao_demo/adaptive_views.py` là mục thứ sáu. `tools/run_adaptive_research.py` và `tools/run_adaptive_simulation.py` tạo kết quả trong `artifacts/adaptive_governance`; `dao_demo/data/adaptive_*` dùng cho bản đóng gói ngoại tuyến. Xem `docs/ADAPTIVE_PROTOCOL.md` và `docs/ADAPTIVE_RESULTS.md`.

- Chạy demo: `python project.py run --port 8503`, mở http://127.0.0.1:8503.
- Hướng dẫn thao tác và lời trình bày: [DEMO_BTL.md](DEMO_BTL.md).
- Word hướng dẫn mới: [bản năm phần có ảnh](../artifacts/demo_upgrade_20261202/Huong_dan_demo_T_Alpha.docx).
- Kết quả lưới mới: `artifacts/demo_upgrade_20261202/experiments/`.
- Báo cáo rà soát: [UPGRADE_REVIEW_20261202.md](UPGRADE_REVIEW_20261202.md).
- Đóng gói chuyển máy: `python tools/package_btl_demo.py`.
- Kiểm tra toàn vẹn nghiên cứu: `python project.py check`.
- Liệt kê cache: `python project.py clean`; xóa cache: `python project.py clean --apply`.

## Luồng của ứng dụng Streamlit

```text
app.py
  dao_demo/views.py       Điều hướng năm phần và bài học tương tác
  dao_demo/style.py       Định dạng giao diện
  dao_demo/engine.py      Ví dụ tính tay, ABM và đối chiếu lịch sử
  dao_demo/batch.py       Lưới T×α, seed cặp, tổng hợp cổng và bất định
  dao_demo/batch_views.py Ma trận, bảng phương án và kết luận từ kết quả
  dao_demo/cases.py       Hồ sơ thật, replay α và mô phỏng điều kiện tương ứng
  dao_demo/case_views.py  Minh họa đề xuất thật và 133 đề xuất nâng cao
  dao_demo/data/          Metadata 133 đề xuất và toàn bộ bộ chạy tham chiếu
    qc1_v3/mechanism.py   Quy tắc biểu quyết dùng phân số chính xác
    RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz
    RESEARCH_HANDOVER_V3 Các bảng và Excel kết quả tham khảo
```

`project.py run` mở ứng dụng ở gốc. Giao diện cũ tại
`research/chapter4/dao_risk_simulator/` được lưu cho kiểm thử và tái lập nghiên cứu
trước đây; nó không phải giao diện mặc định của demo.

## Vị trí của từng loại tệp

| Vị trí | Nội dung |
|---|---|
| Gốc dự án | Điểm chạy, cấu hình kiểm thử, danh sách thư viện và README |
| `.streamlit/` | Theme và cấu hình Streamlit |
| `dao_demo/` | Mã ứng dụng demo đang dùng |
| `qc1_research/`, `qc1_v2/`, `qc1_v3/` | Mã pipeline của từng giai đoạn nghiên cứu |
| `qc2/` | Pipeline và giao diện QC2; chạy qua `project.py qc2` và `qc2-ui` |
| `datasets/` | Dữ liệu đầu vào và mô tả nguồn |
| `RESEARCH_HANDOVER/`, `RESEARCH_HANDOVER_V2/`, `RESEARCH_HANDOVER_V3/` | Bằng chứng, dữ liệu đã xử lý, kết quả và manifest |
| `research/` | Các chương nghiên cứu, mô hình và kiểm toán kế thừa |
| `tools/` | Thu thập dữ liệu, đối chiếu kết quả, đóng gói và dọn cache |
| `tools/documents/` | Mã dựng Word và kết xuất trang để kiểm tra |
| `tests/` | Kiểm thử ứng dụng và các cơ chế nghiên cứu |
| `docs/assets/demo_guide/` | 13 ảnh nguồn được nhúng trong Word |
| `artifacts/huong_dan_demo/` | Word cuối cùng và `VERIFICATION.json` |
| `artifacts/streamlit_demo/` | ZIP demo, ảnh giao diện mới và hồ sơ xác minh |
| `artifacts/demo_upgrade_20261202/` | Bản sao trước nâng cấp, thực nghiệm mới, báo cáo kiểm tra, ảnh và Word mới |
| `artifacts/submission/` | Báo cáo BTL và bản mã nguồn tại thời điểm đóng gói trước |
| `artifacts/qc2/` | Kết quả chính, so sánh, replay và chứng nhận QC2 |
| `artifacts/maintenance/` | Nhật ký kiểm thử, mã băm và danh sách dọn dẹp |

## Thư viện và môi trường Python

`requirements-streamlit.txt` chỉ có các thư viện để chạy demo và là nguồn duy nhất
cho danh sách thư viện trong ZIP. `requirements.txt` phục vụ bộ nghiên cứu đầy đủ.
Các môi trường `.venv`, `.venv-v3`, `.venv-demo` hoặc thư mục có `pyvenv.cfg` được
lệnh dọn cache bỏ qua.

## Dựng lại hướng dẫn Word khi cần

Các công cụ tài liệu cần `python-docx`, `Pillow`; bước kết xuất trang dùng Microsoft
Word trên Windows. Chạy từ gốc bằng môi trường có các thư viện này:

```powershell
python tools/documents/build_demo_guide.py
powershell -NoProfile -ExecutionPolicy Bypass -File tools/documents/render_demo_guide.ps1
python tools/documents/rasterize_demo_guide.py
```

Word được tạo tại `artifacts/huong_dan_demo/`. Ảnh kiểm tra trang được sinh vào
thư mục `qa/` bên trong và không đưa vào Git. Đọc từng trang kiểm tra trước khi
giao một phiên bản Word mới.

## Hồ sơ dùng để tái lập

Các ZIP nghiên cứu, Excel và tệp bàn giao ở gốc vẫn được các pipeline kiểm chứng
tham chiếu bằng đường dẫn và SHA-256. Chúng là thành phần của hồ sơ tái lập.
Các bản module tương ứng và dữ liệu trong `research/` được đối chiếu với
`artifacts/maintenance/RELOCATION_MANIFEST.json` và `SOURCE_CHANGES.json`.

Gate bảo trì vẫn chạy tám kiểm thử hành vi UI V2 kế thừa. Kiểm tra bất biến
service của bản UI cũ được tách khỏi gate vì service đã có bản sửa được ghi rõ
trong `SOURCE_CHANGES.json`; xem lý do trong `docs/MAINTENANCE.md`.

Những ảnh xem thử, kết xuất Word tạm, lần chạy smoke/profile và công cụ di chuyển
một lần đã hoàn thành được dọn trong đợt ngày 02/12/2026. Danh sách chi tiết nằm
trong `artifacts/maintenance/WORKSPACE_CLEANUP_2026-12-02.json`.
