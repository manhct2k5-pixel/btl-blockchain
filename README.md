# Decentraland DAO · Research & Risk Simulator

## DAO Governance Simulator với mạng ủy quyền qua nhiều vòng

Mở **Adaptive Delegation Governance** (mục thứ bảy) bằng `python project.py run`.
Mạng QC2 giữ trạng thái, tin cậy và lịch sử; xử lý cạnh tranh sức chứa, trả VP đúng chủ,
chuyển đại diện hoặc không tham gia. Có chạy từng pha/vòng/liên tục, tạm dừng,
kiểm tra tác nhân, nhật ký và đối chứng năm cơ chế.

[Hướng dẫn demo và bài nói 4 phút](docs/DELEGATION_DEMO.md) ·
[Mô hình và giao thức](docs/DELEGATION_MODEL.md) ·
[Rà soát nền tảng](docs/DELEGATION_AUDIT.md) ·
[Báo cáo và đề xuất chính sách](docs/DELEGATION_REPORT.md).

Kết quả nhiều seed: `artifacts/adaptive_delegation/`. Gói ứng dụng mới:
`artifacts/adaptive_delegation/DAO_Governance_Simulator.zip`.
[Tải ZIP đã kiểm chứng từ GitHub Release](https://github.com/manhct2k5-pixel/btl-blockchain/releases/tag/v2026.12.03-adaptive-delegation).
Tái lập: `python project.py delegation --seeds 30 --rounds 50 --workers 6`.
Mạng và hệ số hành vi là giả định tổng hợp; khả năng triển khai thực tế cần kiểm chứng strategy,
snapshot và chống Sybil. Kết quả lịch sử Draft 33/37, pivotal 6→1 được kiểm tra từ phiếu gốc
và tách khỏi đánh giá mạng động. Dữ liệu và kết quả V3 được giữ nguyên.

## Demo Streamlit báo cáo BTL (Nhóm 06 · PTIT)

Nhánh mới **Adaptive DAO Governance** là mục thứ sáu, sàng lọc theo từng loại bằng điểm gãy Alpha chính xác, Pareto và bốn cơ chế. Xem [kết quả và giới hạn](docs/ADAPTIVE_RESULTS.md), [giao thức](docs/ADAPTIVE_PROTOCOL.md) và Word mới `artifacts/adaptive_governance/Huong_dan_Adaptive_DAO_Governance.docx`. Các phần cũ được giữ nguyên.

Chạy ứng dụng thuyết trình V3 và phần mở rộng minh họa T × α:

```powershell
python project.py run
```

Sau đó mở **http://127.0.0.1:8501** (hoặc **http://localhost:8501**).

Xem [hướng dẫn và kịch bản thuyết trình 5–7 phút](docs/DEMO_BTL.md).
Bản gọn để chuyển máy: `artifacts/streamlit_demo/Decentraland_BTL_Streamlit.zip`.
Demo dẫn qua năm phần: cơ chế → khảo sát hàng loạt → ma trận T × α → đề xuất thật
→ kết luận. Có bộ tham chiếu 50 seed, 729.000 kết quả cặp, xuất ZIP/CSV/JSON,
và đối chiếu đầy đủ 133 đề xuất cấp B. Nếu cổng 8501 bận, thêm `--port 8503`.
Phần mở rộng là mô phỏng độ nhạy tổng hợp, không thay mô hình nghiên cứu V3.
Xem [giao thức thực nghiệm](docs/EXPERIMENT_T_ALPHA_PROTOCOL.md) và
[báo cáo rà soát](docs/UPGRADE_REVIEW_20261202.md).

Giai đoạn 2: [bàn giao V2](RESEARCH_HANDOVER_V2/CHATGPT_HANDOVER_V2.md) và
[trạng thái V2](RESEARCH_HANDOVER_V2/COMPLETION_STATUS_V2.json).
V2 bổ sung registry bằng chứng, replay mức B và so sánh ba M0 mới theo thời gian.
Chưa có mô hình đạt toàn bộ gate để xác nhận hiệu quả QC1 thực tế; kết quả V1 được giữ nguyên.

Điểm bắt đầu của dự án: chạy ứng dụng, kiểm thử và tra cứu tài liệu tại đây. Mã nghiên cứu, dữ liệu và các bản bàn giao trước được giữ trong `research/` với cấu trúc nội bộ cũ để bảo toàn khả năng tái lập.

## Chạy ứng dụng

Nghiên cứu QC1 mới: [bàn giao](RESEARCH_HANDOVER/CHATGPT_HANDOVER.md),
[kết quả kiểm định](RESEARCH_HANDOVER/tables/Hypothesis_Testing.csv) và
[trạng thái hoàn thành](RESEARCH_HANDOVER/logs/COMPLETION_STATUS.json).
Trong demo, chọn **Khám phá cơ chế** để thử từng ví, **Mô phỏng nhiều lượt** để
điều chỉnh α/mức tập trung/tham gia, hoặc **Đối chiếu thực tế** để xem phiếu cấp B.
ABM là mô hình giả định chưa được xác nhận hiệu quả cho DAO thực tế. Công cụ và
kết quả nghiên cứu cũ được lưu để tái lập; xem `RESEARCH_HANDOVER/15_REPRODUCIBILITY_GUIDE.md`.

Chỉ chạy demo: Python 3.12 trở lên, dùng danh sách thư viện gọn; môi trường đã kiểm tra là Python 3.14 trên Windows.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
.\.venv\Scripts\python.exe project.py run
```

Nếu môi trường hiện tại đã có thư viện, dùng `python project.py run`. Mở http://127.0.0.1:8501. Đổi cổng bằng `python project.py run --port 8503`. Có thể chạy trực tiếp `python -m streamlit run app.py`.

Để chạy bộ nghiên cứu và toàn bộ kiểm thử, dùng Python 3.12 và `requirements.txt`.
Môi trường `.venv-v3` hiện tại tiếp tục dùng được.

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `app.py` | Điểm chạy Streamlit ổn định |
| `project.py` | Lệnh chạy, kiểm thử, kiểm tra tính toàn vẹn và dọn cache |
| `dao_demo/` | Giao diện năm phần, mô phỏng cặp và dữ liệu tham chiếu ngoại tuyến |
| `qc1_v3/` | Cơ chế QC1 chính xác và pipeline nghiên cứu V3 |
| `qc1_research/`, `qc1_v2/`, `qc2/` | Các pipeline còn được dùng để tái lập và chạy thí nghiệm |
| `tools/` | Công cụ dữ liệu, đóng gói và bảo trì |
| `tools/documents/` | Mã dựng và kết xuất tài liệu Word |
| `tests/` | Kiểm thử hồi quy cho các lỗi được sửa và công cụ vận hành |
| `docs/` | Hướng dẫn, bản đồ dự án và ảnh nguồn tài liệu |
| `datasets/` | Dữ liệu thu thập phục vụ nghiên cứu |
| `research/` | Dữ liệu, mô hình, tài liệu và các bản bàn giao nghiên cứu |
| `RESEARCH_HANDOVER*` | Hồ sơ nghiên cứu và bản phát hành có kiểm tra toàn vẹn |
| `artifacts/streamlit_demo/` | ZIP demo và ảnh giao diện hiện tại |
| `artifacts/huong_dan_demo/` | Bản Word hướng dẫn cuối cùng và hồ sơ kiểm tra |
| `artifacts/maintenance/` | Nhật ký, mã băm, snapshot và kết quả kiểm chứng lần bảo trì này |

Xem [bản đồ nghiên cứu](docs/PROJECT_MAP.md) và [các lỗi đã sửa](docs/MAINTENANCE.md).

## Kiểm thử và dọn cache

```powershell
python project.py check
python project.py test --quick
python project.py test
python project.py clean
python project.py clean --apply
```

`test` chạy từng nhóm bằng tiến trình riêng để tránh xung đột các module nghiên cứu cùng tên. `--quick` chỉ kiểm ứng dụng, UX và bảo trì; không cấp chứng nhận cho toàn bộ mô hình. `clean` mặc định chỉ liệt kê; `--apply` chỉ xóa thư mục cache Python, không xóa dữ liệu, báo cáo hay ZIP.

Các README và chứng nhận cũ trong `research/` mô tả bản bàn giao tại thời điểm tạo. Khi tài liệu cũ yêu cầu chạy từ gốc repository, dùng `research/` làm thư mục gốc tương ứng. Trạng thái hiện hành nằm trong [VERIFICATION.json](artifacts/maintenance/VERIFICATION.json).

## QC2 — giới hạn VP nhận ủy quyền

QC2 giới hạn **VP ủy quyền mỗi ví nhận** theo tỷ lệ ngưỡng thông qua của đề xuất. Không cắt VP tự có. Phần vượt được trả đúng người ủy quyền trước khi quyết định tham gia và chốt phiếu.

```powershell
python -m pip install -r requirements.txt
python project.py qc2
python project.py qc2-ui
```

`qc2` chạy 5 trần × 3 phản ứng × 3 chính sách trả × QC1 bật/tắt, mỗi cấu hình 30 seed độc lập và 6 đề xuất/seed. Kết quả trong [artifacts/qc2/main](artifacts/qc2/main/): CSV từng đề xuất, trung bình từng seed, trung bình/SD/CI 95%, ba nhóm hình PNG/SVG, README diễn giải và manifest mã nguồn/seed/cấu hình. Giao diện QC2 mở tại http://127.0.0.1:8502. Giao diện hiện có vẫn chạy bằng `python project.py run` trên cổng 8501.

Chạy riêng một cấu hình:

```powershell
python project.py qc2 --single --delegation-cap 0.25 --return-policy pro_rata --reaction 0.4 0.3 0.3 --seeds 30 --output artifacts/qc2/custom
python project.py qc2 --single --delegation-cap 0.25 --qc1-cap 0.25 --output artifacts/qc2/combined
python project.py qc2 --single --disabled --output artifacts/qc2/disabled
```

Cấu hình mẫu: [qc2/config.example.json](qc2/config.example.json). Các giá trị:

| Tham số | Ý nghĩa |
|---|---|
| `enabled` | Bật/tắt QC2; tắt đi thẳng vào baseline của world, không thêm draw ngẫu nhiên |
| `delegation_cap` | `1`, `.5`, `.33`, `.25`, `.2` tương ứng 100%, 50%, 33%, 25%, 20% ngưỡng; **100% là ký hiệu tắt**, không cắt ở một ngưỡng |
| `return_policy` | `pro_rata`: mọi người bị cắt cùng tỷ lệ; `latest_first`: trả người vào sau trước; `largest_first`: trả khoản lớn trước. Hai chính sách sau cho phép trả một phần khoản ở biên |
| `reaction` | `[p_self_vote,p_redelegate,p_abstain]`, tổng đúng 1. Mặc định `[.4,.3,.3]`; thận trọng `[.1,.3,.6]`; lạc quan `[.6,.3,.1]` |
| `qc1_cap` | `null` để tắt QC1; ví dụ `.25` giới hạn đóng góp Yes của mỗi ví vào ngưỡng ở 25% ngưỡng. Đa số Yes > No vẫn dùng toàn VP |
| `sybil_enabled`, `sybil_k` | Tắt mặc định; một người nhận lớn chia nguồn vào 1/2/5 ví cùng chủ. Không tạo thêm VP, lựa chọn hoặc xác suất tham gia độc lập |
| `world.self_vote_probability` | Xác suất tác tử tham gia khi tự bỏ phiếu, mặc định giả định `.75`; phản ứng self_vote còn phải vượt bước này |
| `world.receiver_vote_probability` | Xác suất người nhận tham gia, mặc định giả định `.9`. Ủy quyền sang người nhận vắng mặt vẫn được theo dõi là VP không tham gia |
| `world.proposal_threshold` | Ngưỡng Yes tuyệt đối của đề xuất. Thông qua cần đồng thời đóng góp Yes ≥ ngưỡng và Yes > No; hòa bị từ chối |
| `world.delegated_share` | Tỷ trọng **nguồn VP** trong mạng tổng hợp: `.574`; `.901` là tùy chọn stress. Không phải cam kết tái tạo chính xác tỷ trọng VP đã dùng lịch sử |

Lõi cũ không có QC1 và không có đủ cạnh người ủy quyền → người nhận, số VP, thứ tự ủy quyền tại snapshot. `CappingWeightPolicy` cũ giới hạn toàn bộ trọng số ví, nên không dùng thay QC1/QC2. Phần mở rộng [qc2](qc2/) sinh mạng ủy quyền có kiểm toán sổ nguồn từ các tỷ trọng tổng hợp người dùng cung cấp: 104 người nhận, top1 18,2%, top5 57,0%. Các tỷ trọng này là **đầu vào giả định chưa kiểm chứng độc lập**, không phải dữ liệu người điều khiển hay mạng lịch sử phục hồi. 57,4% áp vào nguồn mạng; tỷ trọng VP thực tham gia còn phụ thuộc hành vi.

Lõi `behavior.decide` hiện có quyết định bằng utility khai báo và không có xác suất tự tham gia phổ quát. QC2 dùng hồ sơ Bernoulli riêng được khai báo trong config; các hồ sơ giống nhau giữa các cấu hình và seed-stream ghép cặp. Uy tín mặc định đồng đều; đầu vào `Agent.reputation` khác nhau được dùng làm trọng số khi tái ủy quyền. Nếu hết chỗ nhận, phần còn lại không tham gia; tự bỏ phiếu dùng lựa chọn của chủ nguồn, tái ủy quyền dùng lựa chọn của người nhận mới. Không có chu kỳ tái ủy quyền lặp lại sau lần xử lý này.

Chạy Sybil hoặc stress 90,1%:

```powershell
python project.py qc2 --config qc2/config.sybil.json --sybil --seeds 30 --no-figures --output artifacts/qc2/sybil
python project.py qc2 --delegated-share 0.901 --output artifacts/qc2/stress_901
```

Config Sybil mẫu chỉ khảo sát pro_rata/phản ứng cơ sở/QC1 tắt ở mọi trần và k=1/2/5. Dùng `--sybil` với config chính để mở rộng toàn bộ lưới. Không coi việc giảm tập trung theo ví là giảm tập trung theo chủ: CSV xuất cả hai đơn vị. Chi phí thực hiện Sybil chưa xác định.

Các chỉ số:

- `top1_share`, `nakamoto`: tính trên VP cuối cùng đang tham gia; Nakamoto là số ví ít nhất nắm **hơn 50%** VP này. Tập rỗng giữ null.
- `participating_vp`, `participation_share`: VP tham gia và tỷ lệ so với toàn nguồn VP đã khai báo.
- `threshold_reached` và `proposal_passed`: đạt ngưỡng và thông qua được báo riêng.
- `lost_vp_share`: phần VP mất khỏi tham gia **do xử lý VP bị trả**, chia tổng nguồn. Không cộng sự vắng mặt vốn có ở baseline. `returned_loss_rate` dùng VP bị trả làm mẫu số và giữ null nếu không có VP trả.
- `explicit_abstain_vp`, `no_capacity_vp`, `self_declined_vp`, `redelegated_uncast_vp`: bốn nguyên nhân mất VP. Nguồn vẫn được bảo toàn, không có token bị đốt.
- `min_attack_cost`: để trống kèm lý do; lõi cũ hạch toán kế hoạch tấn công khai báo, chưa tối ưu chi phí tiền tối thiểu cho mạng QC2. Không đổi VP thành USD hoặc ghi thiếu bằng 0.

CI 95% dùng phân phối t trên trung bình từng seed; không coi sáu đề xuất của cùng seed hay các cấu hình ghép cặp là mẫu độc lập. Tiêu chí gợi ý mức cân bằng trong báo cáo là giảm top1 trong khi giữ ít nhất 95% mức VP tham gia baseline; đây là tiêu chí quyết định công khai, không phải tối ưu thực tế đã xác minh.

Kiểm thử riêng và kiểm tra hồi quy:

```powershell
python -m pytest tests/test_qc2.py tests/test_project_tools.py tests/test_request_validation.py -q
```

Kiểm thử bao gồm bảo toàn VP theo chủ nguồn, trần nhận sau tái ủy quyền, ví dụ ba chính sách, thứ tự hòa, đủ/thiếu chỗ nhận, xác suất self_vote, QC1, Sybil và no-op trên 30 seed. `legacy_bridge` kiểm tra tắt QC2 trả đúng kết quả `audited_simulate` của lõi cũ; bật QC2 với request cũ thiếu mạng sẽ báo thiếu đầu vào thay vì suy diễn người ủy quyền.

Kiểm tra CSV, hash nguồn, bảo toàn và tái lập kết quả đã bàn giao:

```powershell
python tools/verify_qc2_results.py
python tools/compare_qc2_results.py
```

Lệnh so sánh tạo thêm hình QC1 × QC2 và Sybil trong `artifacts/qc2/comparison/`. Hồ sơ mã đúng lúc chạy và các kiểm tra bổ sung được lưu trong `artifacts/qc2/RUN_SOURCE.json` và `VALIDATION.json`.
# Nghiên cứu V3

V3 giới hạn phạm vi ở quyền biểu quyết cấp ví và khả năng vận hành DAO. Xem [bàn giao V3](CHATGPT_HANDOVER_V3.md), [trạng thái hoàn thành](COMPLETION_STATUS_V3.json) và [kết quả Excel](research_results_v3.xlsx). Mã và đầu vào được đóng gói trong `RESEARCH_HANDOVER_V3.zip`; V1/V2 được giữ nguyên.

Chạy `.venv-v3/Scripts/python -m streamlit run app.py`, chọn **Kết quả V3**, hoặc chạy `app_v3.py` để mở riêng luồng V3. Tái lập theo `RESEARCH_HANDOVER_V3/REPRODUCIBILITY_GUIDE.md`.

Kết luận chính sách hiện là `insufficient_evidence`. Các kết quả phản thực tế lịch sử và mô phỏng giả định được phân biệt trong bảng bàn giao.

