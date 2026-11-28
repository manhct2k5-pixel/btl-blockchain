# HỒ SƠ KIỂM CHỨNG HỆ THỐNG VÀ KHẢ NĂNG TÁI LẬP (MC VALIDATION REPORT)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Tài liệu:** Báo cáo kiểm định kỹ thuật chính thức cho đợt Monte Carlo Mục 4.3.

---

## 1. TỔNG HỢP KIỂM CHỨNG TRƯỚC VÀ SAU MÔ PHỎNG

Đợt Monte Carlo chính thức đã vượt qua 100% các tiêu chuẩn kiểm thử khắt khe được quy định trong thiết kế thí nghiệm:

- **Tổng số bài kiểm thử đơn vị & tích hợp đã chạy và đạt:** **377 / 377 bài kiểm thử (100% Passed)**.
- **Số bài kiểm thử của các mô-đun nền tảng (Chương 3, Baseline, Khởi tạo, Hành vi, 4 Cơ chế, Attack Core, Pilot):** 367 bài kiểm thử (không có bất kỳ hồi quy nào).
- **Số bài kiểm thử mới chuyên biệt cho Monte Carlo chính thức (`tests/test_main_mc.py`):** 10 bài kiểm thử (bao phủ 18 tiêu chí kiểm chứng hệ thống).
- **Số tệp mã nguồn và dữ liệu đầu vào cũ được bảo vệ nguyên vẹn:** 1.654 tệp (xác minh trùng khớp 100% mã băm SHA-256 qua `PROTECTED_INPUTS.json`).

---

## 2. ĐỐI CHIẾU 18 TIÊU CHÍ BẮT BUỘC (SECTION VIII VERIFICATION)

| STT | Tiêu chuẩn kiểm chứng | Kết quả thực tế | Bằng chứng kiểm tra mã nguồn & dữ liệu |
|---|---|:---:|---|
| 1 | Bộ kiểm thử cũ tiếp tục đạt | **ĐẠT** | 367/367 test cũ đạt trong 27,67s. |
| 2 | Các bài kiểm thử mới về mẫu số đạt | **ĐẠT** | Xác minh chính xác $k_1/n_1, k_2/n_2, k_3/n_3, k_4/n_2$ tại `test_10`. |
| 3 | SPLIT có thời điểm hiệu lực trước snapshot | **ĐẠT** | `allocation_at = g - 1 < g = snapshot_time`; xác nhận tại `test_03`. |
| 4 | Vote-Escrow có thời điểm khóa hợp lệ | **ĐẠT** | `CREATE` tại $g - 10 < g$; gia hạn $g + 1 > g$ không rò rỉ VP tại `test_04`. |
| 5 | Tổng VP nguồn được bảo toàn | **ĐẠT** | $\sum VP_{\text{voters}}$ bất biến; phân chia SPLIT không thất thoát VP tại `test_05`. |
| 6 | Hệ thống không tạo tiền hoặc cộng theo ví | **ĐẠT** | Mỗi controller có 1 ngân sách duy nhất dù sở hữu nhiều ví tại `test_06`. |
| 7 | Chi trả, hoàn lại và phí không trùng | **ĐẠT** | `peak_escrow = paid + refund`; `net_cash = paid + fees` tại `test_06`. |
| 8 | Quyền biểu quyết kiểm đúng snapshot | **ĐẠT** | Snapshot đọc đúng block/epoch tại thời điểm $g = 1700000000$. |
| 9 | Outcome mục tiêu không chọn lại | **ĐẠT** | Cố định trước `target_outcome = ACCEPTED` cho toàn bộ 1.200 thế giới. |
| 10 | Không sử dụng thông tin tương lai | **ĐẠT** | Quyết định dựa trên kỳ vọng ngoại sinh, không biết `no_attack_outcome` tại `test_08`. |
| 11 | Các cơ chế đọc đúng đơn vị | **ĐẠT** | TW: `VOTING_POWER`, QV: `ROOT_VP_POINT`, CAP: `CAPPED_VP`, VE: `VE_MANA_POINT`. |
| 12 | Cùng seed tạo cùng world | **ĐẠT** | Xác nhận qua mã băm SHA-256 đối chiếu tại `test_02`. |
| 13 | Đảo thứ tự cơ chế không đổi kết quả | **ĐẠT** | Chạy xuôi (`TW->QV->CAP`) và ngược (`CAP->QV->TW`) trùng từng byte tại `test_07`. |
| 14 | Chênh lệch ghép cặp từ đúng world | **ĐẠT** | Ghép cặp theo đúng `world_id` qua bảng liên hiệp 3 chiều. |
| 15 | Không có `NOT_READY` tính thành thất bại | **ĐẠT** | $N_{\text{not\_ready}} = 0$ trên toàn bộ 3.200 lượt chạy. |
| 16 | Tác tử từ chối không tính thành thất bại | **ĐẠT** | Khi `attempted = False`, `success = None`, xếp vào `declined` tại `test_09`. |
| 17 | Mọi world sinh ra đều được giữ | **ĐẠT** | Giữ nguyên 291 world infeasible nhóm MAIN và 72 world infeasible nhóm VE. |
| 18 | Không ghi đè kết quả pilot | **ĐẠT** | Thư mục `monte_carlo_pilot/` nguyên vẹn 100% tại `test_01`. |

---

## 3. BẢNG MÃ BĂM VÀ TOÀN VẸN DỮ LIỆU ĐẦU RA (RESULT MANIFEST)

Toàn bộ các tệp đầu ra trong `chapter4/experiments/monte_carlo_main/` được niêm phong với mã băm SHA-256 ghi nhận tại `RESULT_MANIFEST.json`:

| Tên tệp đầu ra | Kích thước | Mô tả nội dung | Mã băm SHA-256 |
|---|---:|---|---|
| `MC_MAIN_RESULTS.csv` | ~3,5 MB | Dữ liệu chi tiết 3.200 lượt chạy (34 cột thuộc tính chuẩn hóa) | Lưu vết tại manifest |
| `WORLDS.json` | ~9,5 MB | Cấu hình nguyên bản của 1.200 thế giới duy nhất | Lưu vết tại manifest |
| `MC_RESULT_DETAILS.json` | ~20,5 MB | Cây sự kiện và nhật ký mô phỏng đầy đủ của 3.200 lượt | Lưu vết tại manifest |
| `SEEDS.json` | ~1,3 MB | Danh bạ seed tất định từng dòng cho 1.200 thế giới | Lưu vết tại manifest |
| `MC_MAIN_SUMMARY.json` | ~50 KB | Báo cáo số liệu và khoảng tin cậy tổng hợp | Lưu vết tại manifest |
| `PAIRED_COMPARISONS.json` | ~12 KB | Kết quả so sánh ghép cặp và phân tích Bootstrap 10.000 mẫu | Lưu vết tại manifest |
| `RUN_METADATA.json` | ~2 KB | Siêu dữ liệu thực thi, môi trường Python và cấu hình cổng | Lưu vết tại manifest |
| `CODE_MANIFEST.json` | ~3 KB | Mã băm toàn bộ mã nguồn thực thi mô phỏng | Lưu vết tại manifest |

---

## 4. KHẢ NĂNG TÁI LẬP (REPRODUCIBILITY GUARANTEE)

Hệ thống cung cấp quy trình tái lập hoàn toàn khép kín thông qua lệnh duy nhất:
```powershell
python chapter4/experiments/monte_carlo_main/verify_main.py
```
Quy trình sẽ tự động kiểm tra chữ ký cổng kiểm thử, thực thi lại 1.200 thế giới trên môi trường cô lập mạng (`offline`), và xác nhận kết quả tạo ra trùng khớp từng byte với hồ sơ đã công bố.
