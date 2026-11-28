# DAO Risk Simulator — UI V2

Giao diện nghiên cứu được tinh chỉnh theo hướng nhẹ, rõ thứ tự thao tác và dễ đọc trên màn hình nhỏ. Mô hình, service và dữ liệu được giữ nguyên; bản phát hành nghiên cứu V1 vẫn nằm trong `chapter4/final_delivery`.

## Sử dụng

Từ thư mục gốc:

```powershell
python -m streamlit run chapter4/dao_risk_simulator/app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

Mở http://127.0.0.1:8501. Chọn ví dụ nhanh ở Tổng quan, kiểm tra ba bước cấu hình rồi chủ động thực thi. Ví dụ nhanh chỉ chuẩn bị đầu vào; grant thông tin vẫn cần người dùng xác nhận. Khi nhập sai, dùng Khôi phục mẫu để trở về cấu hình hợp lệ.

## Thay đổi

- Nền sáng, chữ xanh đậm, điểm nhấn xanh ngọc; phân cấp thông tin và khoảng cách nhất quán.
- Tổng quan có lối tắt; cấu hình chia ba bước, thiết lập nâng cao được thu gọn.
- Kết quả ưu tiên trạng thái, chỉ số và biểu đồ; bảng dữ liệu và JSON nằm trong phần mở rộng.
- Tra cứu lịch sử, so sánh và nhập/xuất dùng nhãn dễ hiểu; ngữ cảnh kịch bản hiện xuyên suốt.
- Giá trị chưa xác định vẫn được giữ nguyên; VE tách riêng và phạm vi Cấp A được trình bày rõ.

## Kiểm chứng và bàn giao

`VERIFICATION_UI_V2.json` ghi số kiểm thử thực tế và fingerprint của ứng dụng. `IMMUTABLE_RESEARCH_FILES.json` bảo vệ 2.060 tệp nghiên cứu trước khi sửa UI; `verify_upgrade.py` kiểm tra lại sau từng nhóm kiểm thử. Mã V1 được lưu trong `app_v1_snapshot.py.txt`.

`DAO_Risk_Simulator_UI_V2.zip` là gói chạy độc lập có mã nguồn, dữ liệu cần thiết và hướng dẫn. Xem `PACKAGE_ZIP_VERIFICATION.json` để kiểm tra SHA-256 của gói. Ảnh giao diện nằm trong `screenshots/`.

Đánh giá thiết kế dùng tác tử triển khai và tác tử đánh giá độc lập trong cùng môi trường; không phải đánh giá chéo giữa các nhà cung cấp mô hình.
