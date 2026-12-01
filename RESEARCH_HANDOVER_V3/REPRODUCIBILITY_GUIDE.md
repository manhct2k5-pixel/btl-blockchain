# Tái lập

Python3.14, thư viện đãkhóa phiên bản tại configs/requirements-v3-lock.txt. TrênWindows dùng .venv-v3/Scripts/python; trên hệ khác dùng Python đãcài đúngdependencies. Không chạy mã tải từ nguồn ngoài.

```text
python -m qc1_v3.register
python -m qc1_v3.collect --retry-network
python -m qc1_v3.replay
python -m qc1_v3.behavior
python -m qc1_v3.reform
python -m qc1_v3.experiment
python -m qc1_v3.report
python -m qc1_v3.deliver
python -m pytest tests --basetemp=.pytest-v3-new-temp -q
python -m qc1_v3.verify
python -m streamlit run app.py
```

Collect có thểbỏ qua khi tái lập offline trên nguồn đã đóng gói. REGISTER từchối lock khác hash; không sửa protocol để kiếm kết quả thuận lợi. Gói bao gồm data/inherited với cards, feature_metadata, past_only_features, wallet_index và bảng tham chiếu cần thiết. Để chạy gói độc lập, đặt QC1_V3_INPUTS và QC1_V3_OUTPUT vào đúng thư mục giải nén theo READMEbundle; nguồn raw nén có thể đọc gzip để kiểmtoán. Với repo hiện tại dùng vị trí mặc định.

Replay dùngFraction cho tất cảbiên vànghiệm. Behavioralfastmeasure chuyển sanghữu tỷkhi sátbiên; alpha 1/3 truyền chính xác dạngchuỗi. Seed streams tạo từSHA256(proposalID,seed), không phụ thuộc cơ chế. Pilot810000+, final820000+, calibration610000+, validation710000+, reform920000+, bootstrap73000+.

EXPERIMENT_RUNS_V3 có một dòng mỗi seed×response×alpha×cell, file.gz giữ từngresponse. Không được coi dòngseed là lịch sửmới. Nếu đãcó cache kết quả, experiment kiểm configs vàhashnguồn trước khi dùng lại; để thí nghiệm khác tạo outputdir riêng và protocol mới.

MANIFEST_V3.json giữSHA256 toàn bộ gói (trừ chínhmanifest). verify sohash nguồn V1/V2, lock, số liệu25/28/13, điều kiện khôngmởrộngquyền, filesworkbook và kết quả tests. Không ghi đè V1/V2. Chạy testsvới basetemp mới nằmtrongworkspace đểtránh lỗi quyềntemp hệthống.
