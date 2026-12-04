# DAO Governance Simulator

Ứng dụng chỉ dùng **Adaptive Delegation Governance**: mạng ủy quyền giữ trạng thái qua nhiều vòng, cạnh tranh sức chứa, trả VP đúng chủ và phản hồi tin cậy.

## Chạy demo

```powershell
python project.py run
```

Mở http://127.0.0.1:8501. Demo mở thẳng bản sửa đổi với ba tab:

- **Mạng DAO**: khởi tạo, chạy bước/vòng/liên tục, tạm dừng, đặt lại, xem tác nhân và nhật ký.
- **Đối chứng & kết quả**: năm cơ chế ghép cặp, R/L và Pareto.
- **Đề xuất cho DAO**: tổng hợp bằng chứng nhiều seed, điều kiện và giới hạn chính sách.

Máy chưa có môi trường:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
.\.venv\Scripts\python.exe project.py run
```

Môi trường `.venv-v3` hiện có vẫn dùng được. Đổi cổng bằng `--port 8510`. `project.py qc2-ui` là bí danh mở cùng ứng dụng hiện hành.

## Đóng gói và tài liệu

```powershell
python tools/package_btl_demo.py
```

Gói chạy hiện hành: `artifacts/current_demo/DAO_Governance_Simulator.zip`. Gói chỉ chứa mã runtime mới, bảng chính sách và hình liên quan.

[Tải demo hiện hành và ZIP tư liệu báo cáo từ GitHub Release](https://github.com/manhct2k5-pixel/btl-blockchain/releases/tag/v2026.12.04-current-demo).

[Hướng dẫn hiện hành](docs/CURRENT_DEMO.md) · [Kịch bản trình bày](docs/DELEGATION_DEMO.md) · [Mô hình](docs/DELEGATION_MODEL.md) · [Kết quả và chính sách](docs/DELEGATION_REPORT.md) · [Bản đồ dự án](docs/PROJECT_MAP.md).

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `app.py` | Mở trực tiếp demo mới, không điều hướng sang phiên bản cũ |
| `dao_demo/delegation_views.py`, `style.py` | Giao diện mạng, đối chứng và chính sách |
| `qc2/dynamic.py`, `simulator.py`, `mechanism.py` | Engine động và các thành phần QC2 dùng lại |
| `artifacts/current_demo/` | Gói chạy gọn và kiểm chứng sau dọn dẹp |
| `artifacts/adaptive_delegation/` | Kết quả động đầy đủ và protocol đã khóa |
| `datasets/`, `RESEARCH_HANDOVER*`, `research/`, `qc1_*` | Dữ liệu và pipeline nghiên cứu để viết báo cáo/tái lập |
| `dao_demo/engine.py`, `adaptive.py`, `batch.py`, `cases.py`, `data/` | Backend và dữ liệu tham chiếu, không tải thành màn hình cũ trong demo |

ZIP tư liệu viết báo cáo ở `artifacts/report_materials_20261203/` được giữ nguyên. Các bản giao diện, gói demo cũ và kết quả smoke/superseded đã sao lưu ngoài workspace trước khi gỡ; xem [CURRENT_DEMO.md](docs/CURRENT_DEMO.md).

## Kiểm thử và tái lập

```powershell
python -m pytest tests/test_dynamic_delegation.py tests/test_delegation_ui.py tests/test_current_demo.py -q
python project.py test --quick
python project.py check
```

`project.py test` chạy các phạm vi nghiên cứu bằng tiến trình riêng. Nghiên cứu động có thể chạy qua `python project.py delegation`; dùng thư mục đầu ra mới nếu đổi cấu hình để không ghi đè protocol đã khóa. `project.py qc2` giữ khả năng tái lập thí nghiệm trước đây.

Kết quả lịch sử Draft (33/37 qua, pivotal 6→1) là phản thực tế đổi T, tách khỏi mạng tổng hợp. C_D=2,5% nguồn chỉ là ứng viên theo các giả định đã công bố, chưa đủ bằng chứng triển khai thật. Chứng nhận cũ mô tả phiên bản tại mốc phát hành; kiểm thử sau dọn nằm trong `artifacts/current_demo/`.
