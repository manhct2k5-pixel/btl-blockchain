# Bộ bổ sung Decentraland DAO

Đọc BAO_CAO_BO_SUNG_DU_LIEU.md trước khi dùng. File ở gốc là cohort proposal tạo trước 01/05/2023 UTC; recent/ là cohort tạo từ ngày đó. Phiếu của proposal cuối tháng 4 có thể được gửi trong tháng 5; đừng dùng chúng cho ảnh chụp tháng 4.

votes_recovered.csv chứa tất cả phiếu truy xuất của cohort, gồm cả phiếu có đối ứng cũ. Chọn is_new_wallet_proposal_vs_legacy để lấy khóa mới; giữ vote_version_conflicts.csv riêng. Không nối chồng raw cũ với file mới để cộng VP.

Các cột *_json giữ cấu trúc nguồn. source_raw_file và các đường dẫn nguồn đều tương đối với data_enrichment/, kể cả khi bảng ở recent/. _utc là ISO 8601; Unix timestamps là giây. source_log.csv lưu request và checksum; raw_downloads giữ nguyên body, có file không phải JSON dù tên cache kết thúc .json.

Hãy dùng các cờ trong proposal_reconciliation_updated.csv đúng ý nghĩa: tally Snapshot, outcome có điều kiện phiên bản mã, và strict production là ba mức khác nhau. Không dùng eligible_tally như cờ đã thực thi.

Chuẩn hóa lại offline từ workspace:

```powershell
python data_enrichment/build_dataset.py
python data_enrichment/build_supporting.py
python data_enrichment/finalize.py
python data_enrichment/write_report.py
```

Python cần pandas, numpy, requests. Mã thu thập: enrich.py (HTTP/cache/log), discover.py (schema/pilot), collect.py (proposal/vote), rule_sources.py (lịch sử mã), extra_sources.py (orphan/NFT/rentals), block_recovery.py và retry_blocks.py (RPC), finish_sources.py (kiểm tra bổ sung). economic_execution.py giữ thử nghiệm ban đầu, có các batch vượt giới hạn đã thất bại; không dùng nó thay cho block_recovery.py. Các lần thất bại được giữ nhằm minh bạch giới hạn nguồn.

Giá thị trường, sổ lệnh và số tiền xin cấp không phải chi phí mua đủ VP hoặc private payoff. Chưa xác minh đơn vị giá NFT/rental cho từng giao dịch nên giữ integer nguyên gốc. Members/edges công bố là mẫu hiện tại chọn từ ví từng bỏ phiếu, không phải tổng thể eligible ở snapshot lịch sử.

Không có mô hình ABM hoặc mô phỏng tấn công được thực hiện trong bộ này.
