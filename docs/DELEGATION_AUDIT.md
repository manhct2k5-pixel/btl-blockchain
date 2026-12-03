# Rà soát nền tảng QC1 QC2 và Adaptive Governance

Phạm vi: mã đang làm việc trên `main`, ba nhánh nghiên cứu cục bộ, các bàn giao V1/V2/V3, cấu trúc dữ liệu và artifact thực nghiệm. Các nhánh nghiên cứu là mốc cũ; dùng kiểm tra lịch sử và khác biệt, không checkout hoặc gộp đè lên workspace đang có thay đổi.

| Thành phần | Khả năng đã có | Hạn chế liên quan yêu cầu | Cách xử lý |
|---|---|---|---|
| `qc1_research/core.py`, QC1/V2 | Phân tích phiếu, rút ví, tìm Alpha | Tập trung ở quy tắc trên phiếu/ABM theo kịch bản | Giữ để tái lập và làm tham chiếu |
| `qc1_v3/mechanism.py` | Fraction, điểm gãy chính xác, QC1 chỉ cắt đóng góp Yes vào ngưỡng | Không phải cơ chế ủy quyền | Tái sử dụng cho phản thực tế Draft; giữ nguyên |
| `qc1_v3/experiment.py` | Cùng draws theo seed/proposal, phản ứng xác suất theo mất trọng số | Không giữ một mạng cạnh thay đổi qua chuỗi | Tách khỏi thử nghiệm động, không gọi kết quả cũ là delegation |
| `qc2/mechanism.py` | Cạnh có chủ nguồn, trả theo ba chính sách, bảo toàn Fraction | API trần theo T, 1 là sentinel tắt | Tái dùng apply_cap qua adapter trần tuyệt đối; không đổi API cũ |
| `qc2/simulator.py` | Tái ủy quyền cạnh tranh sức chứa, self_vote có thể vắng, Sybil, stream ghép cặp | `simulate(world,proposal)` luôn bắt đầu từ `world.delegations`; không học sau proposal | Mở rộng bằng `qc2/dynamic.py` có state machine và lịch sử |
| `dao_demo/adaptive.py` | Baseline lịch sử T₀ cố định, genuine relief, Pareto T/Alpha | Là tìm chính sách trên phiếu cố định, chưa có cạnh lịch sử | Giữ mục thứ sáu; không suy diễn mạng từ VP tổng |
| `tools/run_adaptive_simulation.py` | Template phiếu lịch sử, stress và bộ seed riêng | Không khôi phục người ủy quyền, quan hệ không tiến hóa | Giữ artifact cũ; thêm pipeline động riêng trong cùng QC2 |
| `dao_demo/views.py` | Demo sáu phần | QC2 trước đây chỉ có `qc2/app.py` riêng | Thêm chương thứ bảy dùng chung entrypoint |
| `artifacts/qc2/main/README.md` | Công bố trung thực mọi cấu hình đạt ngưỡng 100% | Nguồn 10 triệu/T 1 triệu dư ngưỡng, thiếu stress đình trệ | Nguồn/T mới 4 triệu/1–2 triệu và tham gia thấp; công bố cả thất bại |

**Tương tác thật đã có trong QC2** là thay đổi nhận VP và cạnh tranh một sức chứa chung trong một lần xử lý. **Giả định độc lập** là attendance/choice Bernoulli theo tác nhân và các template phiếu. Trước mở rộng, trạng thái sau phân bổ không được dùng làm mạng khởi đầu proposal kế, danh tiếng mặc định không học qua vòng. Baseline của các pipeline cũ có phạm vi khác nhau; không ghép trực tiếp R của lịch sử và R của mạng tổng hợp. Pipeline mới dùng một M0 nhất quán cho cả bốn cải cách trong từng world và từng ablation.

Sao lưu trước sửa gồm cả file chưa commit và dữ liệu: `D:/BTL_Blockchain_backups/before_adaptive_delegation_20261202_224128/workspace_before.zip`, 6.385 file, kèm SHA256 từng file, trạng thái Git và binary diff. Không reset, stash hoặc loại bỏ thay đổi đang có của người dùng. Kiểm chứng dữ liệu bảo vệ sau bàn giao nằm trong `artifacts/adaptive_delegation/preservation.json`.

Phát hiện và sửa: QC2 chỉ có tương tác một lượt; chưa tích hợp demo chính; kết quả mọi cấu hình đạt ngưỡng chưa đủ kiểm tra đình trệ; chuyển VP có thể buộc hiểu nhầm là mất nguồn; tham số Alpha và trần nhận dễ bị đánh đồng. Sybil cũ chia Fraction dưới một VP nên pipeline động dùng stress phân nguyên theo phần dư, giữ tổng và cùng chủ thể. Một cạnh có thể xuất hiện nhiều lần trong mạng nhập; cập nhật trust theo cặp chủ–đại diện một lần mỗi vòng, tránh số lượng cạnh làm thay đổi tốc độ học.

Không coi việc thêm seed là sửa gate kiểm định V3 chưa đạt. Các nhãn chất lượng đề xuất, quần thể toàn DAO, mạng lịch sử đủ cạnh, nhận diện controller và hệ số phản ứng vẫn thiếu. Báo cáo mới là phụ lục nghiên cứu, không sửa kết luận đã đóng băng của V3.
