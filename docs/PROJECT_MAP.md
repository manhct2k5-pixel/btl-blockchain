# Bản đồ dự án

## Ứng dụng hiện hành

`app.py` ở gốc gọi giao diện tại `research/chapter4/dao_risk_simulator/app.py`. Giao diện gọi `service.py`; service dùng các module khoa học và dữ liệu trong cùng cây `research/`. Việc gom thư mục không đổi các đường dẫn tương đối giữa mô hình và dữ liệu.

## Nội dung nghiên cứu

| Thư mục trong `research/` | Nội dung |
|---|---|
| `Decentraland/` | Bộ nguồn và dữ liệu bên ngoài ban đầu |
| `audit_dao/`, `audit_dao*.py` | Kết quả và mã kiểm toán dữ liệu |
| `data_enrichment/` | Dữ liệu bổ sung, nguồn và kiểm chứng |
| `baseline/` | Baseline biểu quyết và bộ kiểm thử |
| `CH3_*.md` | Đặc tả các mục Chương 3 theo từng chủ đề |
| `ch3_3_2_2_evidence/` | Bằng chứng cho mô hình flash loan |
| `ch3_3_3_1/`, `ch3_3_3_2/` | Chi phí lật kết quả và điểm tới hạn |
| `chapter3_final/` | Bản tổng hợp và kiểm toán Chương 3 |
| `chapter4/initialization/`, `behavior/` | Khởi tạo và luật hành vi tác tử |
| `chapter4/mechanisms/` | TW, QV, Vote-Escrow và Capping |
| `chapter4/experiments/` | Mô hình tấn công, Monte Carlo và phân tích độ nhạy |
| `chapter4/dao_risk_simulator/` | Giao diện, service, kiểm thử và hồ sơ UI |
| `chapter4/final_delivery/` | Bản bàn giao nghiên cứu trước đây |
| `security-audit-20261120/` | Hồ sơ kiểm tra máy trước đây; không thuộc runtime ứng dụng |

Các tệp ZIP là bản phát hành lịch sử, được giữ nguyên byte. Mã và ứng dụng đang sửa nằm trong các thư mục đã giải nén; ZIP cũ không chứa những bản sửa lỗi mới.

## Ranh giới bảo trì

- Không thay công thức, tham số khoa học, dữ liệu hay kết quả mô phỏng trong lần bảo trì này.
- `RELOCATION_MANIFEST.json` đối chiếu vị trí cũ với tiền tố `research/` và SHA-256 ban đầu.
- `SOURCE_CHANGES.json` kê riêng thay đổi service và snapshot trước sửa. Hai chứng nhận làm việc được tái tạo sau khi kiểm thử toàn bộ.
- Hợp đồng UI V2 cũ yêu cầu service bất biến chỉ đúng cho lần nâng cấp UI trước. Bộ kiểm chứng hiện hành giữ tám kiểm thử hành vi UX, thay kiểm tra bất biến service cũ bằng đối chiếu toàn vẹn và danh mục thay đổi tường minh.
