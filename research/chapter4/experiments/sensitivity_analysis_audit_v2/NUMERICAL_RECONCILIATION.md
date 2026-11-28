# Đối chiếu số liệu 4.4

Nguồn ưu tiên là tái thực thi trên world gốc và đối chiếu JSON/CSV; các tệp tổng kết cũ không được mặc định đúng. Bảng chi tiết **56 dòng** nằm trong `NUMERICAL_RECONCILIATION.csv`: mỗi ô có khóa thí nghiệm/tham số/cơ chế, số CSV, số JSON, số tính lại, tỷ lệ đúng và nguyên nhân. `TEXT_CLAIM_EXTRACTS.csv` ghi vị trí dòng văn bản liên quan; nhận định không có số trong bản cũ được chỉ rõ là không có nguồn văn bản tương ứng, không giả tạo số.

| Nội dung | Bản cũ/điểm nghi vấn | Giá trị cần dùng | Giải thích |
|---|---|---|---|
| Budget 2× | Báo cáo ghi 745 eligible | **733 eligible, 401 attempted; TW/QV/CAP 20/38/39** | Văn bản sai so với JSON/CSV và mã; không sửa dữ liệu cho khớp văn bản |
| Tỷ lệ budget 2× trên eligible | Mẫu số sai kéo theo tỷ lệ sai | 20/733=2,7285%; 38/733=5,1842%; 39/733=5,3206% | Tỷ lệ trên attempted riêng: 4,9875%; 9,4763%; 9,7257% |
| Capping 25k/50k/100k/200k | Cần xác minh | **75/59/36/22** success; mỗi ô eligible709, attempted388 | Đây là bốn thí nghiệm trên cùng 1.000 world |
| SPLIT | Dễ lẫn mẫu số | **282 world được sinh, 257 eligible, 138 attempted** | Không gọi 282 là cơ hội đủ điều kiện |
| VE | 4.3: 6/128; 4.4: 7/128 | Cả hai đúng cho hai cấu hình khác nhau | 4.4 đồng nhất thời hạn; 4.3 thời hạn dị biệt. Xem kiểm toán theo world |
| UNINFORMED/BLOCKED | 0% khi eligible=0 | **Không xác định** | Sáu ô không có mẫu số; không phải tỷ lệ thất bại đã thử |
| p* | 2,91% và khoảng hẹp | Điểm 2,9056%; bỏ tuyên bố khoảng hẹp | Khoảng nghiệm trên trục thực rộng, chỉ 75,65% nghiệm bootstrap trong miền |
| Seed Type B | Đăng ký/in log 4302028 | **4302027** | Nạp hợp đồng 4.3 và tái sử dụng world |

Các nhóm còn lại cần giữ nguyên số đếm, đọc đủ trong CSV 56 dòng:

| Alias k (SPLIT) | TW | QV | CAP |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 10 | 18 |
| 4 | 0 | 19 | 19 |
| 8 | 0 | 29 | 19 |

| Ngân sách | Eligible | Attempted | TW | QV | CAP |
|---|---:|---:|---:|---:|---:|
| 0,5× | 669 | 371 | 15 | 33 | 34 |
| 1× | 709 | 388 | 17 | 35 | 36 |
| 1,5× | 719 | 394 | 19 | 37 | 38 |
| 2× | 733 | 401 | 20 | 38 | 39 |

Tương tác alias–cap (cột cap25k/50k/100k/200k): k1=0/0/0/0; k2=35/28/18/4; k4=52/40/19/4; k8=52/40/19/4. Mỗi ô có 257 eligible và 138 attempted trên 282 world. Không xem các ô ghép cặp là các mẫu độc lập cộng dồn.

Tái chạy số đếm giữ luật hành vi/tài nguyên gốc. Riêng quyền SPLIT có điều kiện ngoại sinh công khai và metadata kết quả được sửa; vì vậy tái lập số đếm không chứng nhận nhãn quyền thông tin cũ là hợp lệ.
