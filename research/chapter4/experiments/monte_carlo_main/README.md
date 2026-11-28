# HƯỚNG DẪN TÁI LẬP VÀ MÔ TẢ BỘ HỒ SƠ MONTE CARLO CHÍNH THỨC CẤP A (MỤC 4.3)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Thư mục nghiên cứu:** `chapter4/experiments/monte_carlo_main/`

---

## 1. CẤU TRÚC BỘ HỒ SƠ VÀ TÀI LIỆU

Thư mục chứa đầy đủ 16 đầu mục tài liệu, mã nguồn, bài kiểm thử và dữ liệu mô phỏng:

| Tên tệp | Nội dung và vai trò |
|---|---|
| `MC_MAIN_DESIGN.md` | Thiết kế thí nghiệm, câu hỏi nghiên cứu, cấu trúc 2 nhóm (MAIN và VE). |
| `MC_ESTIMANDS.md` | Định nghĩa toán học của 4 chỉ tiêu đo lường, phân loại 6 trạng thái và công thức Wilson. |
| `MC_SNAPSHOT_TIMING_AUDIT.md` | Kiểm toán chi tiết 5 mốc thời gian snapshot và bản sửa đổi thời gian V2. |
| `MC_SAMPLE_SIZE.md` | Lập luận khoa học về cỡ mẫu (1.000 MAIN + 200 VE) và độ chuẩn xác thống kê. |
| `MC_ASSUMPTIONS_LOCKED.md` | Sổ đăng ký các phân phối ngẫu nhiên và giả định tổng hợp đã đóng băng. |
| `MC_MAIN_CONTRACT.json` | Hợp đồng thí nghiệm chính thức Cấp A niêm phong tham số và mã băm. |
| `MC_MAIN_RESULTS.csv` | Bảng dữ liệu chi tiết 3.200 lượt chạy với 34 cột thuộc tính chuẩn hóa. |
| `MC_MAIN_SUMMARY.md` | Báo cáo tổng hợp số liệu, bảng phân bổ theo cơ chế và 4 chỉ tiêu. |
| `MC_PAIRED_ANALYSIS.md` | Phân tích đối đầu ghép cặp, bảng liên hiệp và Bootstrap 95% CI. |
| `MC_COST_TIME_ANALYSIS.md` | Phân tích tách bạch chi phí tài chính (`TEST_COIN`), thỏa dụng (`CHI`) và thời gian. |
| `MC_VALIDATION.md` | Báo cáo kiểm định kỹ thuật, 18 tiêu chí bất biến và toàn vẹn dữ liệu. |
| `MC_LIMITATIONS.md` | Phân định 5 nguồn bất định và các giới hạn khoa học của Cấp A. |
| `CH4_4_3_REPORT_DRAFT.md` | Bản thảo hoàn chỉnh Mục 4.3 cho Luận văn (tiếng Việt học thuật chuẩn mực). |
| `MC_MAIN_REVIEW.md` | Phản biện độc lập và đánh giá mức sẵn sàng chuyển sang Mục 4.4. |
| `main_generator.py` | Bộ sinh thế giới `LEVEL_A_WORLD_GENERATOR_V2` với bản sửa snapshot thời gian. |
| `main_patch.py` | Trình điều khiển mô phỏng `ATTACK_MODEL_MAIN_V2` ghi nhận sự kiện và thời gian. |
| `main_metrics.py` | Bộ tính toán thống kê 4 estimands, Wilson intervals và cluster bootstrap. |
| `run_main.py` | Kịch bản thực thi chính thức mô phỏng ngoại tuyến 1.200 thế giới. |
| `verify_main.py` | Kịch bản kiểm tra cổng kiểm thử, xác minh manifest và tái lập dữ liệu. |
| `tests/test_main_mc.py` | Bộ 10 bài kiểm thử đơn vị và tích hợp bao phủ 18 tiêu chí hệ thống. |
| `WORLDS.json` | Cấu hình nguyên bản của 1.200 thế giới độc lập. |
| `MC_RESULT_DETAILS.json` | Nhật ký chi tiết toàn bộ các sự kiện mô phỏng của 3.200 lượt. |
| `SEEDS.json` | Bảng danh bạ các dòng seed tất định của 1.200 thế giới. |
| `MC_MAIN_SUMMARY.json` | Dữ liệu thống kê tổng hợp dạng máy đọc được. |
| `PAIRED_COMPARISONS.json` | Dữ liệu so sánh ghép cặp chi tiết và bootstrap dạng máy đọc được. |
| `RUN_METADATA.json` | Siêu dữ liệu thực thi và môi trường tính toán. |
| `CODE_MANIFEST.json` | Mã băm SHA-256 của toàn bộ mã nguồn thực thi. |
| `RESULT_MANIFEST.json` | Mã băm SHA-256 của toàn bộ các tệp kết quả đầu ra. |
| `EXECUTION_LOG.json` | Nhật ký thực thi thời gian thực của máy chủ mô phỏng. |

---

## 2. HƯỚNG DẪN TÁI LẬP (REPRODUCIBILITY INSTRUCTIONS)

Để tái lập toàn bộ quy trình kiểm toán, kiểm thử cổng và chạy lại mô phỏng chính thức, thực hiện lệnh duy nhất trong PowerShell từ thư mục gốc của dự án:

```powershell
python chapter4/experiments/monte_carlo_main/verify_main.py
```

### Các bước được tự động thực hiện:
1. **Kiểm tra 1.654 tệp tin cũ:** Xác minh mã băm SHA-256 trong `PROTECTED_INPUTS.json` bảo đảm không có mã nguồn cũ nào bị thay đổi trái phép.
2. **Chạy bộ kiểm thử tự động (377 bài kiểm thử):** Chạy toàn bộ 367 bài kiểm thử của các mô-đun trước đó cùng 10 bài kiểm thử mới của Mục 4.3.
3. **Thực thi mô phỏng ngoại tuyến (Offline Execution):** Ngắt kết nối mạng qua cổng giả lập, sinh 1.000 thế giới MAIN và 200 thế giới VE độc lập từ Master Seed `4302027`.
4. **Kiểm tra bất biến và manifest:** Xác minh bảo toàn dòng tiền, bảo toàn quyền biểu quyết nguồn, tính độc lập theo trật tự cơ chế và so khớp từng byte với mã băm niêm phong trong `RESULT_MANIFEST.json`.
