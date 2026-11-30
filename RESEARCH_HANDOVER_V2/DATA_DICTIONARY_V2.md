# Từ điển dữ liệu V2

VERIFIED_PROPOSALS có một dòng cho mỗi proposal nhị phân đủ tally/ngưỡng của V1, không phải mọi proposal đều được xác minh. evidence A/B/C là mức bằng chứng, không phải kết quả pass; rule_id nối registry. start/end là Unix UTC giây; year theo start. passed là M0 toán học exact; trạng thái chính thức nằm ở official_status/official_vote_pass. Threshold_Rounding_Observed ghi riêng kết quả quy tắc nguồn làm tròn, tránh gọi hai cơ chế là đồng nhất ở mọi biên.

weights/wallet_ids/choices trong data/proposal_cards.json.gz là VP, ví và phiếu quan sát, choices 1=Yes, 0=No, 2=Abstain. VP đã gồm các thành phần ủy quyền, không cộng strategy lần nữa. Dữ liệu chủ sở hữu thật không có. withdrawal là counterfactual rút ví lớn nhất nếu share≥10%; switch chỉ là chỉ tiêu bổ trợ riêng. MH6 loại tổng VP=0 ở cả dữ liệu thật và mô phỏng; các chỉ tiêu vận hành vẫn giữ ca không có VP.

data/past_only_features.npz chứa mảng numeric, VP/age float64, count int32 và offset; feature_metadata.json là metadata/pools; wallet_index.json giải mã id số của ví. Không có phiếu/VP hiện tại của target trong feature. Model_Runs là một dòng cho seed×fold×model×config; predictions_config_*.csv.gz là từng proposal dự báo. Một seed là một chuỗi, không phải một proposal hay một người độc lập.

Temporal_Validation có mean/CI95/limit/n/passed cho từng MH. CI là bất định mô phỏng trên seed, không toàn bộ bất định dữ liệu thật. Model_Seed_Summary có trung vị/SD; Model_Precision báo target và độ chính xác đạt được. Missing/NaN không bằng 0. MH7 thiếu type đủ n được giữ thiếu, không tự pass. Model_Comparison.mean_error chỉ trung bình các fold có đại lượng xác định; defined_folds cho biết số fold đó.

Critical_Alpha lưu nghiệm hữu tỷ dưới dạng chuỗi; critical=null khi M0 không thể pass. Fine_Tradeoff giữ riêng retention trên toàn proposal và trên các proposal từng thông qua, không gọi mẫu sau là normal. Sybil_Bounds là tính toán giả định, H3_v2_retains_80pct thiếu khi one_wallet_defense=0. Chi phí là tỷ số ngân sách/chi phí giả định, không USD. Source metadata lưu HTTP status và checksum; lỗi truy vấn không là quan sát DAO.
