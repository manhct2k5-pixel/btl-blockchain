# Danh mục hình, bảng và công thức

## Hình trong nội dung chính

| Hình | Tệp và nguồn | Đơn vị và giới hạn |
|---|---|---|
| 4.1 | FIG_4_1_SPLIT_DEPENDENCE.png/.svg; FIG_4_1_SOURCE.csv từ MC_MAIN_RESULTS.csv | Policy success/eligible (%); MAIN 709, SPLIT 257, OTHER 452; nhãn ghi K/E; không có VE |
| 4.2 | FIG_4_2_POINTWISE_BANDS.png/.svg; FIG_4_2_SOURCE.csv với 204 dòng từ 4.4 V2 | p là tỷ trọng SPLIT trong eligible; chênh lệch là điểm %; khoảng pointwise 95%, không phải dải đồng thời hoặc CI của p* |
| 4.3 | FIG_4_3_DISCRETE_SENSITIVITY.png/.svg và FIG_4_3_SOURCE.csv từ sensitivity | Cap tính bằng nghìn VP, số ví k; tỷ lệ trên eligible; chỉ vẽ mức đã chạy, trái 709 eligible và phải 257 |
| 4.4 | FIG_4_4_APP_RELEASE.png | Ảnh app thực từ ZIP giải nén tại cổng 8502, chụp bằng Playwright; nhãn 505 là kiểm thử phần mềm, không xác nhận rủi ro thực tế |

Tất cả hình và bảng nguồn nằm trong figures/. Hình 4.1 và 4.3 được vẽ lại từ dữ liệu đã chốt bằng render_figures.py, không sinh world mới. Hình 4.2 sao nguyên từ kiểm toán 4.4 V2. Hình 4.4 được chụp trong kiểm tra xuất/nhập thật; thông tin trình duyệt và hash JSON ở PLAYWRIGHT_DOWNLOAD_CHECK.json. Các ảnh đã được xem trực quan để kiểm chữ, trục và vùng vẽ.

SVG dùng cho biểu đồ cần đổi kích thước khi dàn Word; PNG dùng để xem/nhúng. Ảnh ứng dụng giữ PNG. Chú thích và nguồn phải đi cùng hình khi chuyển định dạng. Không chèn toàn bộ ảnh kiểm thử hoặc log vào nội dung chính.

## Bảng và công thức

Bản tích hợp có bảy bảng: 4.1 phạm vi; 4.2 outcome dưới chính sách chung; 4.3 tỷ lệ Monte Carlo; 4.4 chênh lệch ghép cặp; 4.5 số ca theo họ; 4.6 tiền ròng trên success; 4.7 ngân sách. Nguồn và mẫu số ghi ngay sau bảng.

Công thức 4.1 là tally; 4.2 trọng số TW/QV/CAP; 4.3 VE; 4.4 hai tỷ lệ chính; 4.5 đường hỗn hợp và nghiệm điểm. Đây là số trong bản tích hợp, không thay số ở tệp nguồn. Các tiểu mục giữ theo các bản đã chốt.

## Nội dung nên đưa vào phụ lục

- Nhóm A: ODD đầy đủ, biến trạng thái, utility, lịch tiền và schema JSON.
- Nhóm B: Mismatch lịch sử, cờ DEFAULT/deployment/budget, 80 đề xuất chưa đánh giá và bảng theo proposal.
- Nhóm C: Phân phối Monte Carlo, seed stream, bảng bất đồng cặp, Wilson/bootstrap và chi phí đầy đủ.
- Nhóm D: 56 ô độ nhạy, 27.034 dòng world, 10.000 bootstrap draw, 600 cặp trạng thái VE và 1.200 dòng bổ sung riêng.
- Nhóm E: Collection/log 505, kiểm runtime 24, manifest/hash, demo trace và ảnh giao diện phụ.

Đây là đề xuất tổ chức phụ lục, chưa gán số trang hoặc thay mục lục chính thức chưa được cung cấp.
