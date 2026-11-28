# HƯỚNG DẪN TÁI LẬP VÀ DANH MỤC HỒ SƠ PHÂN TÍCH ĐỘ NHẠY (MỤC 4.4)

**Đề tài nghiên cứu:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Phạm vi:** Mục 4.4 – Phân tích độ nhạy của mô hình ABM (Sensitivity Analysis).

---

## 1. CẤU TRÚC THƯ MỤC VÀ TỆP TIN ĐẦU RA

Thư mục `chapter4/experiments/sensitivity_analysis/` chứa toàn bộ hồ sơ phân tích độ nhạy:

```
chapter4/experiments/sensitivity_analysis/
├── SENSITIVITY_EXPERIMENT_CONTRACT.json   # Hợp đồng thực nghiệm đóng băng tham số và hạt giống
├── SENSITIVITY_RESEARCH_DESIGN.md        # Mục tiêu, 8 câu hỏi nghiên cứu và thiết kế phương pháp
├── SENSITIVITY_PARAMETERS.md             # Danh mục tham số, đơn vị, miền giá trị và căn cứ lý thuyết
├── SPLIT_MIXTURE_ANALYSIS.md             # Phân tích tái trọng số Loại A theo tỷ trọng SPLIT (p in [0, 1])
├── INFORMATION_CONDITION_ANALYSIS.md     # Phân tích Loại B về điều kiện tiếp cận thông tin đề xuất
├── ALIAS_COUNT_ANALYSIS.md               # Phân tích Loại B về số lượng ví phụ (k in {1, 2, 4, 8})
├── CAPPING_THRESHOLD_ANALYSIS.md         # Phân tích Loại B về mức trần Capping (25k to 200k VP)
├── ATTACK_BUDGET_ANALYSIS.md             # Phân tích Loại B về co giãn ngân sách tấn công (0.5x to 2.0x)
├── INTERACTION_ANALYSIS.md               # Phân tích tương tác ma trận 4x4 (số ví x mức trần Capping)
├── SENSITIVITY_RESULTS.csv               # Bảng dữ liệu định lượng tổng hợp tất cả cấu hình chạy
├── SENSITIVITY_SUMMARY.md                # Bảng tổng hợp xếp hạng độ nhạy và kiểm chứng kết luận
├── SENSITIVITY_STATISTICAL_ANALYSIS.md   # Phân tích bất định thống kê, đối chiếu ghép cặp và Bootstrap
├── SENSITIVITY_FIGURES.md                # Danh mục biểu đồ, thông số kỹ thuật và nguồn dữ liệu
├── SENSITIVITY_VALIDATION.md             # Kết quả kiểm thử, đối chiếu toàn vẹn và mã băm checksum
├── SENSITIVITY_LIMITATIONS.md            # Các giới hạn phương pháp luận và điều kiện biên
├── CH4_4_4_REPORT_DRAFT.md               # Bản thảo báo cáo khoa học hoàn chỉnh Mục 4.4
├── SENSITIVITY_REVIEW.md                 # Tự kiểm toán phản biện độc lập và mức độ hoàn thành
├── sensitivity_reweighting.py            # Mã nguồn phân tích tái trọng số Loại A và Bootstrap
├── sensitivity_simulator.py              # Mã nguồn hỗ trợ tái mô phỏng tham số Loại B
├── run_sensitivity.py                    # Mã điều phối thực thi toàn bộ các mô-đun thực nghiệm
├── verify_sensitivity.py                 # Bộ chạy kiểm thử 13 phạm vi với cơ chế fail-closed
├── SENSITIVITY_GATE.json                 # Cổng kiểm định chất lượng tự động hóa
├── tests/
│   └── test_sensitivity.py              # Bộ 20 bài kiểm thử theo đúng 20 tiêu chuẩn phương pháp luận
└── README.md                             # Tài liệu hướng dẫn tái lập này
```

---

## 2. QUY TRÌNH TÁI LẬP KẾT QUẢ TỪNG BƯỚC

Môi trường thực thi yêu cầu: Python 3.12+, `pytest`, `pandas`, `numpy`.

### Bước 1: Thực thi kiểm tra toàn bộ hệ thống kiểm thử (400 bài kiểm thử)
Lệnh kiểm tra 13 phạm vi độc lập với cơ chế fail-closed:
```bash
python chapter4/experiments/sensitivity_analysis/verify_sensitivity.py
```
Toàn bộ 400 bài kiểm thử phải đạt trạng thái `PASSED` 100% và tạo tệp `SENSITIVITY_GATE.json`.

### Bước 2: Chạy phân tích tái trọng số Loại A (Conditional Reweighting)
Lệnh phân tích tỷ trọng kịch bản SPLIT $p \in [0, 1]$ kèm Bootstrap ghép cặp 10.000 lần lặp:
```bash
python chapter4/experiments/sensitivity_analysis/sensitivity_reweighting.py
```
Kết quả được xuất ra `TYPE_A_REWEIGHTING_RESULTS.json`, `REWEIGHTING_BENCHMARKS.csv` và `REWEIGHTING_CURVE.csv`.

### Bước 3: Chạy tái mô phỏng tham số và hành vi Loại B
Lệnh thực thi tự động 6 mô-đun tham số trên 1.000 thế giới MAIN và 200 thế giới VE:
```bash
python chapter4/experiments/sensitivity_analysis/run_sensitivity.py --main-limit 1000 --ve-limit 200
```
Toàn bộ dữ liệu tổng hợp sẽ được lưu vào `SENSITIVITY_RESULTS.csv` và các tệp JSON chi tiết tương ứng.

---

## 3. CAM KẾT BẢO TOÀN DỮ LIỆU VÀ TÍNH KHÁCH QUAN KHOA HỌC

1. Các tệp dữ liệu gốc của Mục 4.3 (`MC_MAIN_RESULTS.csv`, `WORLDS.json`, `MC_MAIN_CONTRACT.json`) được bảo vệ ở chế độ chỉ đọc, hoàn toàn không bị sửa đổi.
2. Quá trình mô phỏng chạy hoàn toàn offline không kết nối mạng.
3. Không tự hiệu chỉnh tham số để tạo kết quả mong muốn; mọi cấu hình đều được khai báo trước trong hợp đồng `SENSITIVITY_EXPERIMENT_CONTRACT.json`.
