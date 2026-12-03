# Các thay đổi của bản ủy quyền thích ứng

Danh sách máy đọc và SHA256 cuối cùng: `artifacts/adaptive_delegation/changed_files.json`. Danh sách này so với **workspace trước nhiệm vụ**, kể cả file chưa commit; không nhận các thay đổi Adaptive Governance trước đó là công việc mới của lần này.

| File | Thay đổi và mục đích |
|---|---|
| `qc2/dynamic.py` | Engine nhiều vòng tái dùng QC2; sổ nguồn, trần tuyệt đối, trả nguyên VP, cạnh tranh, attendance/trust, rút/chuyển, ablation, Sybil, thước đo và đối chứng |
| `dao_demo/delegation_views.py` | Mạng có hướng từ snapshot thật, pha/vòng/liên tục/tạm dừng/reset, chi tiết ví, replay có giới hạn bộ nhớ, nhật ký/JSON, 5 cơ chế, Pareto và tổng hợp chính sách |
| `dao_demo/views.py` | Tích hợp chương thứ bảy, giữ sáu chương cũ |
| `tests/test_dynamic_delegation.py` | Oracle tính tay, nguồn/trần/chủ, chu kỳ, nhiều vòng, vắng mặt, R/L, baseline ghép cặp, hai chiều turnout và Sybil nhiều seed |
| `tests/test_delegation_ui.py` | Đồng bộ mạng với model, session, điều khiển, Apply không reset, đầu vào lỗi, xuất, replay và tổng hợp đủ môi trường |
| `tools/run_delegation_research.py` | Protocol khóa trước, raw Draft replay, 32 ô, bộ seed riêng, 50 vòng, CI theo cụm, selection chỉ development, xuất từng vòng và preset |
| `tools/verify_delegation_delivery.py` | Kiểm nguồn/seed/đếm, replay chính xác 4 world, bất biến toàn bộ 480.000 dòng, benchmark 1.104 tác nhân và SHA256 dữ liệu bảo vệ |
| `tools/check_delegation_legacy.py` | Chạy 16 phạm vi kế thừa trong tiến trình riêng, không ghi lại chứng nhận cũ |
| `tools/plot_delegation_results.py` | Hình PNG/SVG và dữ liệu đường diễn biến từ CSV thật |
| `tools/build_delegation_report.py` | Dựng phụ lục nghiên cứu 12 phần và bảng chính sách từ kết quả đã chạy |
| `tools/package_btl_demo.py` | Cho chọn đầu ra ZIP mới, kèm QC2, dữ liệu, báo cáo, hình và nguồn kiểm thử; không ghi đè ZIP cũ trong lần bàn giao này |
| `tools/verify_portable_demo.py` | Kiểm tra đủ bảy mục, mạng động, so sánh và chính sách tự tổng hợp trong bản giải nén |
| `project.py` | Lệnh `delegation` để tái chạy nghiên cứu từ entrypoint ổn định |
| `README.md`, `docs/DELEGATION_*.md` | Hướng dẫn, ODD/giao thức, audit, báo cáo chính sách, kiểm thử và bài nói 4 phút |
| `artifacts/adaptive_delegation/` | Protocol, nguyên chuỗi/từng vòng/trung bình seed/CI, lựa chọn, preset, hình, UI QA, hash và ZIP cuối |

Kiểm tra sâu Sybil đã phát hiện các alias chung chủ dùng cùng latent draw nhưng khác ngưỡng xu hướng Thuận do khởi tạo theo địa chỉ. Đã sửa cả xu hướng theo controller; thêm hồi quy seed 3/12/36/59/91 trên 15 vòng. Chạy lại toàn bộ 120 world-sequence bị ảnh hưởng ở Sybil k=2/5. 1.800 world-sequence còn lại có controller=wallet ở mọi tác nhân/seed, nên biểu thức sửa đồng nhất chính xác và kết quả không đổi; chứng minh điều kiện, hash và nguồn trước sửa nằm trong `CORRECTION_PROVENANCE.json` và `dynamic_before_controller_fix.py`. Bản trước sửa nằm trong `artifacts/adaptive_delegation_superseded_controller_preference/`, không được dùng làm kết luận cuối.

Không sửa `qc2/simulator.py`, `qc2/mechanism.py`, pipeline QC1/V3, dữ liệu gốc hoặc kết quả nghiên cứu cũ. Snapshot trước nhiệm vụ và manifest nằm ở đường dẫn ghi trong `DELEGATION_AUDIT.md`.
