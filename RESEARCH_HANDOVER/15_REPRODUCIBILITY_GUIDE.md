# Tái lập

Python 3.12; phiên bản thư viện trong logs/ENVIRONMENT.json. Từ thư mục chứa project.py:

```powershell
python -m qc1_research.verify
python -m qc1_research.pipeline sources
python -m qc1_research.pipeline data
python -m qc1_research.pipeline pilot
python -m qc1_research.pipeline main
python -m qc1_research.pipeline sensitivity
python -m qc1_research.deliver
python -m qc1_research.reproduce
```

Thu mới chỉ khi cần thay thời điểm cutoff: python tools/collect_dao_live.py --output <thư_mục_mới> --start 2020-01-01T00:00:00+00:00. Pipeline hiện dùng datasets/decentraland_2020_2026_research; thay bộ dữ liệu đòi hỏi fork protocol/output và không ghi đè checkpoint chính. Cache sources giữ ngày truy xuất cũ; không nói rằng chạy offline là thu thập lại.

Muốn phục hồi trong thư mục trống: giải nén RESEARCH_RAW_DATA.zip giữ đường dẫn datasets/... và research/baseline/engine.py, RULE_CATALOG.json; sao chép code/qc1_research về gốc cùng các bảng/configs đúng RESEARCH_HANDOVER. Baseline metadata cũ chỉ là evidence, không cộng lại votes. Dùng code snapshot trong gói để đọc/check core và generate figures; để chạy toàn bộ test hồi quy cần workspace gốc có các module cũ trong inventory. Gói bàn giao tự chứa thí nghiệm mới, không chứa toàn bộ project cũ nhiều GB.

Checkpoint mỗi seed gắn config và SHA core. Lệnh main resume không làm thêm lượt mới đã hoàn tất; số lượt log là ô đã có kết quả, không phải số lần gọi lại simulate khi verify. Chỉ thay đổi code sửa lỗi cần ghi changelog và tái chạy ô bị ảnh hưởng. logs/REPRODUCIBILITY.json đối chiếu trực tiếp kết quả tính lại với file gốc, không chỉ hash lại đầu ra. Data/raw checksum và MANIFEST là hai lớp riêng.

Chạy UI hiện tại bằng python project.py run; chọn Nghiên cứu QC1 ở thanh bên. Bản workbook static không thực thi mô hình; CSV và code là nguồn tái lập. Không có API key hoặc token cần cấp để đọc artifact hiện tại.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
