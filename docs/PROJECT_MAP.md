# Bản đồ dự án hiện hành

Demo mặc định chỉ còn Adaptive Delegation Governance. Các pipeline và dữ liệu nghiên cứu được giữ để truy vết báo cáo.

## Luồng chạy

```text
project.py run
  app.py
    dao_demo/delegation_views.py
      qc2/dynamic.py
        qc2/simulator.py
        qc2/mechanism.py
    dao_demo/style.py
    artifacts/adaptive_delegation/summary.csv
    artifacts/adaptive_delegation/selection.json
    artifacts/adaptive_delegation/protocol.json
```

Không còn bộ chọn bảy màn hình hoặc standalone `qc2/app.py`. `project.py qc2-ui` mở cùng `app.py`.

## Các nhóm tệp

| Nhóm | Vị trí | Cách dùng |
|---|---|---|
| Giao diện hiện hành | `app.py`, `dao_demo/delegation_views.py`, `dao_demo/style.py` | `project.py run` |
| Engine | `qc2/dynamic.py`, `simulator.py`, `mechanism.py` | Trạng thái, nguồn VP, trần, hành vi và chỉ số |
| Gói chạy | `artifacts/current_demo/DAO_Governance_Simulator.zip` | Chỉ phiên bản hiện hành |
| Thực nghiệm mới | `artifacts/adaptive_delegation/` | Kết quả đầy đủ; runtime chỉ cần các bảng tổng hợp |
| Tư liệu báo cáo | `artifacts/report_materials_20261203/` | ZIP đã giao, không sửa |
| Mô hình và chính sách | `docs/DELEGATION_MODEL.md`, `DELEGATION_REPORT.md` | Nội dung nghiên cứu mới |
| Lịch sử T/Alpha | `artifacts/adaptive_governance/`, `dao_demo/adaptive.py` | Bằng chứng đối chiếu; UI riêng đã lưu trữ |
| Lưới và phiếu tham chiếu | `dao_demo/batch.py`, `cases.py`, `engine.py`, `data/` | Backend nghiên cứu và regression, không được app mới import |
| QC1/V2/V3 | `qc1_*`, `RESEARCH_HANDOVER*`, `research_results_*.xlsx` | Hồ sơ đóng băng và tái lập từng giai đoạn |
| Dữ liệu gốc | `datasets/` | Nguồn viết báo cáo và kiểm chứng lịch sử |
| Nghiên cứu kế thừa | `research/` | Giữ cấu trúc và hash |
| Vận hành | `tools/package_btl_demo.py`, `verify_portable_demo.py`, `clean_caches.py` | Đóng gói, kiểm tra và dọn cache |

Các tài liệu có tên V3/T×Alpha/upgrade ghi nhận phiên bản tại thời điểm tạo. Hướng dẫn thao tác hiện tại ở [CURRENT_DEMO.md](CURRENT_DEMO.md).

## Những phần đã dọn

Bốn module UI cũ của `dao_demo`, UI QC2 độc lập, công cụ dựng/hợp gói demo cũ, kiểm thử riêng của màn hình đã nghỉ, các thư mục smoke/superseded và ZIP/ảnh demo cũ đã sao lưu có hash ra ngoài workspace trước khi gỡ. Xem `artifacts/current_demo/cleanup_report.json` để biết danh sách và nơi khôi phục.

Không di chuyển dữ liệu gốc, hồ sơ V3, kết quả nghiên cứu chính hoặc ZIP tư liệu báo cáo. Các thành phần còn dùng để tái lập giữ đường dẫn gốc để không làm sai nguồn và hash.
