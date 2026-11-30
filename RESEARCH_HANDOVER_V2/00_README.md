# Bàn giao nghiên cứu Decentraland DAO giai đoạn 2

Đọc CHATGPT_HANDOVER_V2.md trước, rồi ROOT_CAUSE_ANALYSIS.md, GOVERNANCE_RULE_EVIDENCE.md và TEMPORAL_VALIDATION_REPORT.md. V1 được giữ nguyên, các kết quả thử đã phát hiện lỗi không dùng làm bằng chứng cuối.

Sổ research_results_v2.xlsx là bản chụp từ tables CSV, có nguồn cho từng sheet. data/model_runs chứa kết quả từng seed và dự báo từng proposal; data/development_model_runs_precheck giữ bản thử đã thay thế. Nguồn mới nằm trong data/raw và data/git_sources. Các feature NumPy giữ VP float64, counts int32 và index ví; bản JSON lớn trung gian không cần đưa vào ZIP.

Tái lập từ workspace: python -m qc1_v2.sources; python -m qc1_v2.data build; python -m qc1_v2.data replay; python -m qc1_v2.models features; python -m qc1_v2.models; python -m qc1_v2.analysis; python -m qc1_v2.verify; python -m qc1_v2.deliver. Chạy sources là tác vụ mạng, cần tôn trọng rate limit; cached 403/429 không đủ chứng minh triển khai. Khi thay nguồn/code mô hình, dùng version/output mới, không ghi đè V1 hoặc checkpoint cũ.

Để kiểm lại nhanh dữ liệu bàn giao: python -m qc1_v2.verify. Để dựng feature mới cần raw V1 trong RESEARCH_RAW_DATA.zip và qc1_research/core.py; để truy lịch sử Git đầy đủ cần clone công khai vào artifacts/v2_governance. configs lưu preregistration, precision amendment, seed, tham số và hash. Các package/runtime được liệt kê trong logs/ENVIRONMENT_V2.json.

