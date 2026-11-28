# Baseline Decentraland DAO

Kiểm phiếu độc lập từ 177.729 phiếu/2.852 proposal; quy tắc Governance ứng viên chỉ áp bộ lịch sử đủ điều kiện. Đọc BASELINE_DESIGN.md và BASELINE_RESULTS.md trước khi dùng tỷ lệ khớp. ABM_INPUT_SPEC.md mô tả đầu vào được chuẩn bị, chưa có mô phỏng hành vi.

## Chạy lại từ workspace

```powershell
python baseline/run_baseline.py
python baseline/verify.py
python baseline/render_reports.py
```

Core dùng Python 3.12+ với thư viện chuẩn, không cần pip hoặc mạng. Đã kiểm tra trên Python 3.12.10. Kiểm chứng thực thi source TypeScript dùng Node v24.11.1 (Node 24 hỗ trợ stripTypeScriptTypes); đây là oracle offline, không phải dependency của core kiểm phiếu.

Các lệnh trên chỉ ghi trong baseline/. Không chạy các script data_enrichment. Mặc định đọc nguyên thư mục enrichment đã có, gồm recent/, raw_downloads/, source_log và replay_verification. ZIP nguồn nếu có được kiểm đường dẫn và file chính, không giải nén đè. SHA nguồn và các báo cáo/mã cũ được giữ trong INPUT_MANIFEST.json.

Có thể chạy riêng unit tests:

```powershell
python -m unittest discover -s baseline/tests -v
```

Có thể đổi nơi ghi **trong** baseline/, ví dụ:

```powershell
python baseline/run_baseline.py --output baseline/replay
```

Lỗi khóa trùng, choice/VP sai, malformed CSV, số strategy sai, source hash thay đổi hoặc vote ngoài cửa sổ làm chương trình dừng với mã lỗi và thông báo, không tự sửa nguồn. Pending VP, thiếu rule hay thiếu metadata được giữ trong kết quả với cờ ngoài phạm vi; không chuyển thành thành công hoặc zero giả.

## Đầu ra chính

- BASELINE_VALIDATION.csv: một dòng/proposal, tổng từ phiếu, so Snapshot, outcome tính độc lập, nhãn đối chiếu, cờ A/B/C, nguồn rule và lý do chưa đủ điều kiện.
- BASELINE_CHOICE_VALIDATION.csv: theo Snapshot ID + choice_index; so sánh cả nguồn Snapshot và bảng choice_reconciliation cũ (chỉ tham chiếu).
- BASELINE_MISMATCHES.csv: sự kiện sai lệch và thiếu chứng cứ; có nhiều dòng/proposal. Lọc GOVERNANCE_OUTCOME_DIFF để lấy đúng tập không khớp outcome.
- BASELINE_SUMMARY.json, METRICS_BY_GROUP.csv, GOVERNANCE_CONFUSION.csv: các mẫu số/độ khớp trước outcome filter, theo thời gian/loại/rule.
- RULE_CATALOG.json: bản chuyển nghĩa được review theo commit, checksum, phụ thuộc và giả định còn lại.
- SOURCE_PARITY.json, SYNTHETIC_PARITY.json: kiểm Python so với hàm TypeScript gốc được cô lập I/O; cùng giả định DEFAULT chưa đủ chứng cứ.
- TEST_RESULTS.json, TEST_LOG.txt, REPLAY_VERIFICATION.json: kiểm thử và phát lại chặn socket; replay/ chứa bản dữ liệu dùng đối chiếu byte.
- abm_inputs/: actor-wallet, vote, VP theo strategy, proposal/rule, features sau đóng và quantile fit chỉ development.

Mức B không lọc theo outcome khớp, không loại điều chỉnh thủ công/ngân sách để làm đẹp tỷ lệ. Mức C đã được chọn theo outcome từ trước, nên không dùng tỷ lệ C làm accuracy tổng thể. CORE không truyền scores_json/official labels vào tally hoặc govern; official status chỉ dùng khi đánh giá, riêng source flag C được giữ để tái hiện mẫu đã chọn.

verify.py chạy kiểm thử và hai phép parity, sau đó chạy toàn pipeline với Python socket bị chặn, so SHA của từng CSV với lần chạy gốc. render_reports.py từ chối báo cáo nếu chứng cứ replay không còn khớp file CSV. Khi sửa mã, chạy lại cả ba lệnh để không trộn kết quả cũ/mới.

Không có chiến lược tấn công, phòng thủ, utility hoặc Monte Carlo. Không có tuyên bố tái lập production tuyệt đối; missing DEFAULT definition, deployment, budget ledger và lịch sử vote thay thế được nêu rõ trong báo cáo.
