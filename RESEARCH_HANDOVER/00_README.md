# Bàn giao nghiên cứu QC1 Decentraland DAO

Đọc `CHATGPT_HANDOVER.md` trước, sau đó `09_HYPOTHESIS_TESTING.md` và `13_DISCUSSION_AND_LIMITATIONS.md`. Trạng thái: **đã chạy thực nghiệm và đóng gói, chưa hoàn thành xác minh lịch sử/kiểm định thực chứng M0**.

Thu được **2,856 đề xuất, 177,802 phiếu còn lưu và 8,695 địa chỉ ví**. Có 2,852 tally cuối đầy đủ, 1,782 đề xuất nhị phân có ngưỡng để đối chứng khám phá, **0 đề xuất đủ bằng chứng triển khai quy tắc lịch sử cho E1 chính thức**. Nguồn: `data/collection_manifest.json`, `tables/Data_Funnel.csv`.

Pilot 1,800 lượt; MAIN 4,500 lượt (50 seed × 90 ô), 24 kỳ/lượt; tám nhánh độ nhạy 36,000 lượt. Tổng 42,300 lượt thành công, 0 lượt lỗi mô phỏng; không tính phát lại lịch sử, 1.200 kỳ kiểm định M0, hay structural stress vào số này. Log: `logs/*_execution.json`.

M0 không đạt kiểm định ngoài mẫu; kết luận mô phỏng chỉ có điều kiện trong mô hình giả định. Bảng Excel là bản chụp từ CSV, không phải công cụ tái hiệu chỉnh. Dữ liệu nguyên gốc nằm trong RESEARCH_RAW_DATA.zip; mã mới và các nguồn mã kế thừa cần thiết nằm trong `code/`. `configs/PREREGISTRATION.json` ghi giả thuyết trước thí nghiệm; `MANIFEST.json` chứa SHA-256.

Hình `figures/01` đến `16` có PNG 300 DPI, SVG và CSV tương ứng. `logs/COMPLETION_STATUS.json` ghi từng phần chưa xong. Nhánh cục bộ `research/qc1-alpha-20261201`; không push GitHub.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
