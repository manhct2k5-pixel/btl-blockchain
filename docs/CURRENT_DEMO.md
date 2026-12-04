# Demo Adaptive Delegation Governance hiện hành

Ngày cập nhật 03/12/2026. Demo mở trực tiếp phiên bản sửa đổi, với ba tab: Mạng DAO, Đối chứng & kết quả và Đề xuất cho DAO. M0/QC1 trong đối chứng là các cơ chế tham chiếu của mô hình, không phải đường dẫn sang ứng dụng cũ.

## Chạy và sử dụng

```powershell
python project.py run
```

Mở http://127.0.0.1:8501. Nếu cổng bận, thêm `--port 8510`. Trong môi trường hiện có có thể dùng `.\.venv-v3\Scripts\python.exe project.py run`.

1. **Khởi tạo mạng** với preset 24 chủ nguồn và 8 đại diện.
2. Dùng **Một bước** để xem từng pha, **Một vòng** để hoàn tất proposal hoặc **Chạy liên tục** rồi **Tạm dừng** để giải thích.
3. Bật trần và **Áp dụng chính sách cho vòng kế** tại ranh giới phân bổ. Mạng và lịch sử được giữ.
4. Chọn ví để xem VP sở hữu/gửi/nhận/kiểm soát/đã bỏ; đọc nhật ký và xuất JSON.
5. Chạy đối chứng năm cơ chế và xem toàn bộ kết quả validation trong tab chính sách.

Không cần chọn phiên bản. Đối chứng và bằng chứng lịch sử được trình bày trong cùng ứng dụng mới.

## Gói chuyển máy

```powershell
python tools/package_btl_demo.py
```

ZIP: `artifacts/current_demo/DAO_Governance_Simulator.zip`. Giải nén, tạo môi trường, cài `requirements-streamlit.txt` rồi chạy `project.py run`. Gói có đúng tập module runtime, mọi bảng tổng hợp chính sách cần hiển thị và hình liên quan; không có UI cũ hoặc per-world runs trùng lặp.

Các lệnh nghiên cứu `delegation`, `qc2`, `test`, `check` cần repository đầy đủ. ZIP runtime chỉ phục vụ chạy `project.py run` và bí danh `qc2-ui`.

## Lưu trữ và khôi phục

Bản trước dọn: `D:/BTL_Blockchain_backups/cleanup_20261203_082855/before_cleanup.zip`. Tệp `manifest.json` cạnh ZIP lưu hash từng tệp và phần đã dọn. Khi cần, chỉ khôi phục từng tệp thay vì giải nén đè toàn bộ lên phiên bản đang dùng.

Đã lưu trữ các màn hình cũ, công cụ dựng/hợp gói cũ, kiểm thử riêng của các màn hình đó, kết quả smoke/superseded và ZIP/ảnh demo cũ. Giữ kiểm thử backend, nguồn Snapshot, hồ sơ V3, kết quả nghiên cứu chính và ZIP tư liệu báo cáo.

Xem `artifacts/current_demo/cleanup_report.json` và kết quả kiểm chứng cùng thư mục. Chứng nhận bảy màn hình/823 test trước đây mô tả đúng bản tại mốc phát hành, không phải chứng nhận mới của giao diện một phiên bản. Các kiểm thử UI đã nghỉ được thay bằng kiểm tra entrypoint hiện hành; không xem thay đổi số test do nghỉ màn hình là thay đổi chất lượng mô hình.
