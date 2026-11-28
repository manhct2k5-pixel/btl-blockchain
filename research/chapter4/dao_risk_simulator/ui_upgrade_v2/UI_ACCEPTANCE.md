# UI V2 — nghiệm thu thao tác

Đánh giá trình duyệt độc lập đã đạt sau hai lượt chỉnh sửa. Lỗi phát hiện ở lượt đầu: khôi phục dữ liệu nhưng ô nhập phía trình duyệt giữ giá trị cũ. Bản cuối gán mặc định tường minh cho các widget và đã kiểm lại bằng trình duyệt thật.

- Desktop: điều hướng, lối tắt và bố cục kết quả đọc được; trạng thái NOT_READY được hiển thị đúng.
- Mobile: kiểm tra chiều rộng 375 và 390 px; bố cục một cột, không cắt nội dung.
- Khôi phục: cap -1 trở về 100000, budget 123 trở về 16, grant đang bật trở về tắt; thực thi sau khôi phục hoạt động.
- Bàn phím: Enter kích hoạt lối tắt lịch sử; Space thay đổi grant; nhập JSON có lối vào rõ ràng.
- Đánh giá do tác tử độc lập trong cùng môi trường thực hiện; không tuyên bố đánh giá chéo nhà cung cấp.

Ảnh nghiệm thu: `screenshots/evaluator_desktop_final.png`, `screenshots/evaluator_results_final.png`, `screenshots/evaluator_mobile375_final.png`, `screenshots/evaluator_mobile390_final.png`. Các ảnh mang tên candidate hoặc issue là bằng chứng quá trình, không phải bản nghiệm thu.

Số kiểm thử và mã băm bản cuối được ghi trong `VERIFICATION_UI_V2.json`; kiểm thử gói giải nén ghi trong `RUNTIME_TEST_LOG.txt`.
