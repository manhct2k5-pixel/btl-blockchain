# CHATGPT HANDOVER V2

Mục tiêu giai đoạn 2: tăng chất lượng xác minh quy tắc và kiểm định M0, không tạo ra ngưỡng α thuận lợi bằng cách nới tiêu chí. **V1 không bị ghi đè.**

Ba kết quả chính: (1) A=0, B=133 đề xuất; (2) đã chạy đủ V1/M0-A/M0-B/M0-C trên bốn fold thời gian, bảng so sánh cùng đơn vị và MH6 sửa; (3) 0 cấu hình hành vi đủ gate xác nhận, nên chưa kết luận ngưỡng tối ưu thực tế. Có lưới historical 5% và 1%, nghiệm α chính xác và bounds chia ví, không gọi chúng là xác nhận ABM.

Lượt chạy cuối: 1,480 selection + 160 pilot precision + 13,133 validation sequence = 14,773 lượt hoàn tất; lỗi kernel cuối 0. Một lần khởi chạy sớm lỗi EOF và một đợt dừng để sửa biên MH6 được ghi riêng trong logs/DEVELOPMENT_FAILURES.json; các kết quả thử không nhập số lượt cuối. Mỗi lượt dự báo số proposal khác nhau theo fold, không so trực tiếp với 42.300 lượt V1.

Kết quả thời gian là tái phân tích dữ liệu đã được xem ở V1, không phải holdout xác nhận hoàn toàn mới. Không nâng mức bằng chứng chỉ vì thay tên tập dữ liệu.

## Bảng trước và sau

| indicator                                           |        V1 |          V2 |   improvement | basis                                                                             | remaining                                                    |
|:----------------------------------------------------|----------:|------------:|--------------:|:----------------------------------------------------------------------------------|:-------------------------------------------------------------|
| Strict A proposals                                  | 0         |   0         |     0         | Evidence decision registry, not match rate                                        | Historical executed configuration not bound                  |
| Time-bounded B supplementary proposals              | 0         | 133         |   133         | Implementation statements + source + proposal threshold, classified before replay | B is not A                                                   |
| Historical proposals with exact alpha breakpoints   | 0         | 133         |   133         | Exact rational piecewise-linear solution                                          | Outcome retention is not social welfare                      |
| Candidate baseline families compared                | 1         |   4         |     3         | V1, M0-A, M0-B, M0-C                                                              | No model promoted because QC1 looks favorable                |
| Eligible behavioral configurations for confirmation | 0         |   0         |     0         | Selection/test MH1–MH7 plus verified temporal support                             | No fresh untouched holdout                                   |
| 2020 application addresses from dated source        | 0         |  10         |    10         | Official 2020 Git commit                                                          | Archive RPC/data access blocked; voter records not recovered |
| Aligned M0-A MH1                                    | 0.657331  |   0.288449  |     0.368881  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH2                                    | 0.356681  |   0.255201  |     0.10148   | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH3                                    | 0.0944601 |   0.131138  |    -0.036678  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH4                                    | 0.841184  |   0.341032  |     0.500152  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH5                                    | 0.153438  |   0.111157  |     0.0422801 | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH6                                    | 0.311867  |   0.0681738 |     0.243693  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-A MH7                                    | 8.34386   |   5.54892   |     2.79494   | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH1                                    | 0.657331  |   0.215031  |     0.4423    | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH2                                    | 0.356681  |   0.221807  |     0.134874  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH3                                    | 0.0944601 |   0.153213  |    -0.0587533 | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH4                                    | 0.841184  |   0.473094  |     0.36809   | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH5                                    | 0.153438  |   0.0762423 |     0.0771953 | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH6                                    | 0.311867  |   0.0535356 |     0.258332  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-B MH7                                    | 8.34386   |   5.42948   |     2.91438   | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH1                                    | 0.657331  |   0.200321  |     0.45701   | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH2                                    | 0.356681  |   0.207069  |     0.149612  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH3                                    | 0.0944601 |   0.140329  |    -0.0458685 | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH4                                    | 0.841184  |   0.434765  |     0.406419  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH5                                    | 0.153438  |   0.0944314 |     0.0590062 | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH6                                    | 0.311867  |   0.0583539 |     0.253513  | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |
| Aligned M0-C MH7                                    | 8.34386   |   5.08396   |     3.2599    | Same folds, units and metric definition; mean over folds                          | Different from V1 original .623/.314/... benchmark           |

## Bản đồ bằng chứng

GOVERNANCE_RULE_REGISTRY.csv/VERIFIED_PROPOSALS.csv và bảng Git_Source_Artifacts là nguồn của phân loại quy tắc; Critical_Alpha và Historical_Tradeoff là nguồn kết quả replay. Calibration_Parameters, Model_Run_Results, Temporal_Validation và Verified_Scope_Gate là nguồn đánh giá mô hình. Sybil_Bounds_V2 và Owner_Wallet_Concentration là kết quả toán học giả định. research_results_v2.xlsx chứa bảng chỉ mục từ cùng CSV. Không lấy số từ một biểu đồ mờ khi đã có CSV.

## Các kết luận được phép

Được nêu sự tăng phạm vi B, root cause, sai lệch từng mô hình/fold, các ca chưa xác minh, nghiệm breakpoint và các định lý dưới điều kiện. Không được nói B=A, holdout cũ trở thành độc lập, proposal approved là normal, actor ví là chủ thật, chi phí giả định là USD thực tế, hoặc đã có ngưỡng hiệu quả sau triển khai.

## Nội dung viết lại báo cáo

Chương dữ liệu bổ sung registry theo thời gian, Aragon 2020 còn thiếu và phễu A/B/C. Chương mô hình sửa MH6/đơn vị, phân biệt resampler và ABM, nêu observed-wallet population. Chương thực nghiệm thay lời chứng nhận M0 bằng bảng temporal validation thực tế, công bố lỗi phát triển và các gate. Chương đề xuất QC1 trình bày historical trade-off, exact roots, Sybil bounds và trạng thái insufficient evidence; không chuyển proxy thành khuyến nghị chắc chắn.



# Nguyên nhân M0 V1 thất bại

V2 sửa cấu trúc phép so sánh trước khi tìm thêm tham số. Giá trị V1 .623/.314/.059/.562/.027/.517 không được dùng để tuyên bố tỷ lệ cải thiện trực tiếp khi V2 đổi tập thời gian hoặc sửa đơn vị. Bảng Aligned_Improvement mới là so sánh cùng fold/đơn vị/định nghĩa.

| metric   | root_cause                                                                                                                                                                                                                  |
|:---------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MH1      | Fixed normalized resource population cannot reproduce absolute snapshot VP variation, delegation or turnover; V1 compared normalized shapes. V2 scores absolute VP in all models.                                           |
| MH2      | Nakamoto is driven by a fixed owner share/Dirichlet population in V1; observed wallet concentration and delegation vary jointly. Resampling preserves joint dependence; last-VP forecasting can drift.                      |
| MH3      | V1 owner-majority indicator is not generally the observed largest-wallet indicator. V2 uses largest participating wallet in every model; real multiwallet ownership remains unidentified.                                   |
| MH4      | Fixed 86 owners and roughly .7 turnout create a narrow count distribution; observed counts vary by type/year, with entrants outside any past-observed risk set.                                                             |
| MH5      | A close pooled pass rate can hide wrong regimes/types and imposed alternating normal/harmful labels. V2 never labels historical proposals harmful; measures pure M0 outcome separately from official administrative status. |
| MH6      | V1 compared owner withdrawal-OR-switch to wallet withdrawal on a nonmissing whale subset. V2 fixes wallet, withdrawal-only and all-eligible-proposal denominator before revalidation.                                       |
| MH7      | V1 had no calibrated type/regime forecasts. V2 reports temporal folds and supported types; n<30 remains unvalidated, not a pass.                                                                                            |

MH6 được đăng ký lại trước đánh giá: ví lớn nhất đang tham gia, share≥10%; giữ nguyên ngưỡng và phiếu còn lại; chỉ rút ví, không cộng phép đổi phiếu; mẫu số là các đề xuất nhị phân có tổng VP dương, không chỉ các ca có whale. Trong kiểm tra biên phát hiện mã ban đầu còn tính ca tổng VP=0; đã lưu bản thử riêng, sửa bộ chấm cho cả hai bên và chạy lại hiệu chỉnh, không nới biên .05.

Risk_Set_Annual định lượng người mới nằm ngoài tập ví quan sát 365 ngày; Risk_Set_and_VP_Drift định lượng lỗi khi dùng VP quan sát gần nhất. VP nguồn ủy quyền có thể chuyển giữa ví theo thời gian, nên việc ghép VP gần nhất từ các snapshot khác nhau không phải phục hồi sổ tài sản on-chain. Đây là hạn chế cấu trúc của M0-B/C, không được che bằng tăng số seed.


# Bằng chứng quy tắc quản trị

Tiêu chí A/B/C/D được lưu trong protocol trước replay. A cần bằng chứng thực thi production và cấu hình tại thời điểm tương ứng hoặc tham số hợp đồng tại block; commit, CI build và việc kết quả khớp không đủ. B cần mốc xác nhận triển khai chính thức, mã tương thích và threshold theo từng đề xuất; bản mirror API không được tính như nguồn độc lập thứ hai. C chỉ đủ một phần, D thiếu/mâu thuẫn.

Registry có **0 đề xuất A và 133 đề xuất B đủ QC1**. B được báo riêng, không thay thế A. Committee report #16 là bằng chứng rollout đã hoàn tất trước ngày báo cáo; ngày thông qua 20/12/2021 không được dùng như ngày áp dụng. Chủ đề POI 24018 phân biệt thông qua tháng 3/2025 và xác nhận triển khai tháng 4/2025. Phạm vi sử dụng mốc bảo thủ nằm trong GOVERNANCE_RULE_REGISTRY.csv; không lùi mốc để tăng mẫu.

|   year | type       |   proposals |
|-------:|:-----------|------------:|
|   2022 | draft      |          27 |
|   2022 | governance |          28 |
|   2023 | draft      |          10 |
|   2023 | governance |           4 |
|   2025 | poi        |          55 |
|   2026 | poi        |           9 |

Poll bị tách riêng: điều kiện thăng cấp có thể khác kết quả thắng phiếu, nên không áp máy móc M0 Yes>No cho mọi poll. B chỉ gồm choices nhị phân được hỗ trợ và threshold khớp registry, không lọc theo trạng thái khớp. Pure_Vote_Status_Separation tách manual, trạng thái hành chính, budget và thực thi; receipt thực thi chưa xác minh.

Git --all có commit ngày 25/11/2025 về Yes/No/Invalid, nhưng commit nằm trên nhánh chưa nhập master. Không được gọi đây là quy tắc production đã đổi hoặc khẳng định V1 bỏ sót lịch sử master. Branch_Provenance_Audit ghi ancestry và so sánh với bộ commit V1; ghi chú ban đầu được sửa minh bạch, không thay phân loại B. Các trạng thái deployment bị GitHub giới hạn tốc độ 403/429; quá trình truy vấn đã dừng, không suy cấu hình production từ release hoặc SHA. Log lỗi vẫn giữ.

Aragon 2020: đã thu 10 địa chỉ ứng dụng từ commit 5931210 ngày 27/11/2020; không dùng các địa chỉ như bằng chứng có đủ phiếu. PublicNode trả pruned-history/archive-token requirement, RPC khác chưa truy xuất được; legacy subgraph không phục hồi danh sách phiếu. Không gọi thiếu 2020 là không có hoạt động DAO.


## Khác biệt làm tròn ngưỡng trong mã nguồn

Helper production hiện dùng Math.round(VP thắng) trước so ngưỡng; QC1 đề bài dùng tổng hữu tỷ không làm tròn. Registry đã bổ sung mô tả chính xác, giữ nguyên phân loại và mốc thời gian; bản registry/lock ban đầu được lưu riêng. Bản sửa ngữ nghĩa không dựa vào khớp nhãn. Kiểm tra trực tiếp: 0 khác biệt outcome trên 133 đề xuất B và 0 khác biệt trên 246,762 dự báo POI đã kiểm tra. Counterfactual rút ví và các biên tiềm năng được ghi trong ROUNDING_AUDIT.json. Nghiệm critical/QC1 vẫn là cơ chế exact theo đề bài, không được gọi là breakpoint của mã production đã làm tròn trong mọi trường hợp.


# So sánh V1 và ba mô hình ứng viên

M0-A lấy mẫu nguyên proposal quá khứ, giữ quan hệ giữa VP, lựa chọn, số ví, type và threshold; điều kiện theo metadata type/threshold và cửa sổ quá khứ. Đây là đối chứng thống kê, không phải ABM hành vi. M0-B dùng nhóm VP/tần suất, xác suất beta-binomial có điều kiện, lựa chọn Yes/No/Abstain và VP quan sát gần nhất. M0-C thêm recency, khác biệt lựa chọn cá nhân và phản hồi tham gia mô phỏng chỉ sau khi kỳ trước đóng. Không áp nhãn harmful/normal lên lịch sử.

Tập rủi ro B/C chỉ gồm ví từng xuất hiện trong 365 ngày trước, không phải toàn bộ ví đủ quyền. Không sử dụng ví mới tương lai để tăng độ khớp. Threshold là metadata lưu trong bộ V1; ngoài registry B không được coi là đã chứng nhận thời điểm áp dụng. Tất cả mô hình dùng cùng cohort đích và cùng đơn vị VP tuyệt đối.

| model   | metric   |   mean_error |   worst_error |   folds_passed |   folds |   defined_folds |
|:--------|:---------|-------------:|--------------:|---------------:|--------:|----------------:|
| M0-A    | MH1      |    0.288449  |      0.388377 |              1 |       4 |               4 |
| M0-A    | MH2      |    0.255201  |      0.366429 |              1 |       4 |               4 |
| M0-A    | MH3      |    0.131138  |      0.178615 |              0 |       4 |               4 |
| M0-A    | MH4      |    0.341032  |      0.410675 |              0 |       4 |               4 |
| M0-A    | MH5      |    0.111157  |      0.248174 |              0 |       4 |               4 |
| M0-A    | MH6      |    0.0681738 |      0.168599 |              2 |       4 |               4 |
| M0-A    | MH7      |    5.54892   |      8.56013  |              0 |       4 |               3 |
| M0-B    | MH1      |    0.215031  |      0.354561 |              2 |       4 |               4 |
| M0-B    | MH2      |    0.221807  |      0.320628 |              1 |       4 |               4 |
| M0-B    | MH3      |    0.153213  |      0.320628 |              1 |       4 |               4 |
| M0-B    | MH4      |    0.473094  |      0.724765 |              0 |       4 |               4 |
| M0-B    | MH5      |    0.0762423 |      0.126845 |              2 |       4 |               4 |
| M0-B    | MH6      |    0.0535356 |      0.138785 |              3 |       4 |               4 |
| M0-B    | MH7      |    5.42948   |      7.69103  |              0 |       4 |               3 |
| M0-C    | MH1      |    0.200321  |      0.364903 |              2 |       4 |               4 |
| M0-C    | MH2      |    0.207069  |      0.290145 |              1 |       4 |               4 |
| M0-C    | MH3      |    0.140329  |      0.289888 |              1 |       4 |               4 |
| M0-C    | MH4      |    0.434765  |      0.770739 |              1 |       4 |               4 |
| M0-C    | MH5      |    0.0944314 |      0.157541 |              1 |       4 |               4 |
| M0-C    | MH6      |    0.0583539 |      0.142514 |              3 |       4 |               4 |
| M0-C    | MH7      |    5.08396   |      6.48315  |              0 |       4 |               3 |
| V1      | MH1      |    0.657331  |      0.997722 |              0 |       4 |               4 |
| V1      | MH2      |    0.356681  |      0.519121 |              0 |       4 |               4 |
| V1      | MH3      |    0.0944601 |      0.161754 |              1 |       4 |               4 |
| V1      | MH4      |    0.841184  |      0.993201 |              0 |       4 |               4 |
| V1      | MH5      |    0.153438  |      0.220967 |              0 |       4 |               4 |
| V1      | MH6      |    0.311867  |      0.468206 |              0 |       4 |               4 |
| V1      | MH7      |    8.34386   |     10.6258   |              0 |       4 |               3 |

| fold   |   M0-A |   M0-B |   M0-C |   V1 |
|:-------|-------:|-------:|-------:|-----:|
| F1     |      0 |      0 |      0 |    0 |
| F2     |      0 |      0 |      0 |    0 |
| F3     |      0 |      0 |      0 |    0 |
| F4     |      0 |      0 |      0 |    0 |

True trong bảng fold đòi toàn bộ bảy mẫu hình ở ứng viên được chọn theo development; không đồng nghĩa có scope quy tắc đã xác minh hoặc holdout mới. Gate cuối còn kiểm Verified_Scope_Gate. Không chọn mô hình vì QC1 cho kết quả thuận lợi; M0-C không được ưu tiên chỉ vì phức tạp hơn.


# Hiệu chỉnh đa mẫu hình

Thiết kế: Pattern-Oriented Modeling và Simulated Method of Moments trên lưới hữu hạn được khóa trước chạy (`configs/PREREGISTRATION_V2.json`, `PRECISION_AMENDMENT.json`, `CANDIDATE_GRIDS.json` và `MODEL_SOURCE_LOCK.json`). Mất mát là trung bình bình phương sai lệch MH1–MH6 chuẩn hóa bởi giới hạn cũ .2/.05, cộng chẩn đoán theo type đủ n cho MH7. Không chỉ fit tỷ lệ thông qua.

Grid M0-A gồm ba cửa sổ; B gồm 2 prior ×5 hệ số odds; C gồm 2 prior ×3 odds ×2 recency ×2 adaptation. Chạy 10 seed lựa chọn mỗi cấu hình. Các hệ số odds nhân lên log-odds của xác suất khác nhau theo ví/nhóm, không thay bằng một xác suất chung. Private payoff, danh tính chủ và chi phí tiền chưa được ước lượng.

Tất cả cấu hình đạt mọi giới hạn selection được giữ để test. Nếu không có, ứng viên mất mát thấp nhất chỉ được test để đánh giá thất bại; grid và các cấu hình phát triển vẫn được giữ, không gắn nhãn “ensemble khả thi”. Calibration_Parameters và data/model_runs/*/*/RESULT.json chứa toàn bộ tham số và score, không chỉ cấu hình thắng.

Đã chạy 1,480 lượt selection, 160 lượt pilot độ chính xác và 13,133 lượt đánh giá cuối; đây là lượt dự báo cả chuỗi proposal của một fold, không tương đương 24 kỳ/lượt của V1. Pilot 10 seed khác final; n_final=max(50,ceil(10×(halfwidth_normalized/.1)²)). Target tương ứng .02 KS và .005 sai lệch tỷ lệ; hướng hiệu ứng không dùng để chọn n. Biên chấp nhận mô hình không đổi.

Nếu nhiều mẫu hình xung đột, không gộp mức mất mát tốt thành pass: mọi MH riêng và type đủ dữ liệu phải đạt. Tham số không nhận diện được bằng dữ liệu biểu quyết được tách sang bounds/sensitivity thay vì gán giá trị thực chứng giả.


# Kiểm định thời gian lồng nhau

F1 train trước 2022, selection 2022, test 2023; F2 trước 2023/2023/2024; F3 trước 2024/2024/2025; F4 trước 2025/2025/2026 đến cutoff V1. Train chỉ có proposal đã đóng. Feature tại mỗi start chỉ có dữ liệu end<start, kể cả các proposal khác mở chồng nhau. Hyperparameter khóa trước test; trạng thái quan sát quá khứ có thể cập nhật khi thực sự đã đóng, nên đây là dự báo one-step prequential, không phải phát triển tự do không quan sát suốt năm.

Kết quả thời gian là tái phân tích dữ liệu đã được xem ở V1, không phải holdout xác nhận hoàn toàn mới. Không nâng mức bằng chứng chỉ vì thay tên tập dữ liệu.

MH1/MH2/MH4 dùng KS trên VP tuyệt đối/Nakamoto/số ví; MH3/MH5/MH6 dùng sai lệch tỷ lệ. MH7 là kiểm tra lại sáu giới hạn trong các type có ≥30 quan sát ở development và đích; thiếu hỗ trợ ghi không xác định/không đạt. CI t 95% trên sai lệch từng seed đo bất định mô phỏng, chưa bao gồm toàn bộ bất định mẫu thực tế. Không coi 50/1000 lần tái sinh cùng proposal là thêm dữ liệu DAO độc lập.

| fold   |   M0-A |   M0-B |   M0-C |   V1 |
|:-------|-------:|-------:|-------:|-----:|
| F1     |      0 |      0 |      0 |    0 |
| F2     |      0 |      0 |      0 |    0 |
| F3     |      0 |      0 |      0 |    0 |
| F4     |      0 |      0 |      0 |    0 |

Để chạy QC1 xác nhận còn cần mô hình hành vi, selection và test cùng đạt, cộng đủ dữ liệu verified theo thời gian/type. Verified_Scope_Gate hiện cho 0 cấu hình đủ điều kiện. Những fold 2026 có ít proposal không thể được cứu bằng tăng số seed; số quan sát lịch sử vẫn cố định. Không được gọi test đã xem ở V1 là hoàn toàn độc lập.


# Đối chứng QC1 trên lịch sử V2

Mẫu A chính=0; B bổ sung=133. Không đưa C vào kết luận mức 2. Replay gốc có 2,793 dòng, gồm 6 α cũ hợp với lưới 5%–100% bước 5%; tổng 21 α phân biệt vì thêm 1/3 chính xác.

Critical_Alpha giải nghiệm Σmin(VP_i/T,α)=1 theo từng đoạn tuyến tính với Fraction, thay vì tìm gần đúng bằng số thực. Đề xuất thất bại do đa số/ngưỡng có critical=null; T=0 là no-op ngưỡng, không mặc định pass khi hòa. Critical_Alpha_Removal còn giải nghiệm khi rút ví lớn nhất. Fine_Historical_1pct hiển thị 1% từ nghiệm chính xác; đây là phân tích khám phá tất định, không tạo quan sát hay seed xác nhận mới.

Historical_Tradeoff/Fine_Tradeoff báo cả giữ nguyên kết quả trên toàn proposal và tỷ lệ giữ các kết quả đã thông qua; mẫu số của hai chỉ tiêu khác nhau. Đề xuất đã thông qua không được gọi là bình thường hoặc có lợi ích xã hội đã xác minh. Phụ thuộc ví lớn, withdrawal và threshold_dependency là khả năng quyết định cơ học, không chứng minh ý đồ thao túng.

Pure_Vote_Status_Separation giữ cả mismatch, không loại để tăng accuracy. Thông qua phiếu, manual override, budget, trạng thái hành chính và enacted không là một sự kiện duy nhất. Receipt on-chain chưa xác minh. B không được gọi là Formal A Replay hoàn tất.


## Khác biệt làm tròn ngưỡng trong mã nguồn

Helper production hiện dùng Math.round(VP thắng) trước so ngưỡng; QC1 đề bài dùng tổng hữu tỷ không làm tròn. Registry đã bổ sung mô tả chính xác, giữ nguyên phân loại và mốc thời gian; bản registry/lock ban đầu được lưu riêng. Bản sửa ngữ nghĩa không dựa vào khớp nhãn. Kiểm tra trực tiếp: 0 khác biệt outcome trên 133 đề xuất B và 0 khác biệt trên 246,762 dự báo POI đã kiểm tra. Counterfactual rút ví và các biên tiềm năng được ghi trong ROUNDING_AUDIT.json. Nghiệm critical/QC1 vẫn là cơ chế exact theo đề bài, không được gọi là breakpoint của mã production đã làm tròn trong mọi trường hợp.


# Giới hạn QC1 trước chia ví

M0: Y>N và Y≥T. QC1: Y>N và ΣYes min(VP_i,αT)≥T. Với quyền W có thể chia hoàn toàn, k ví đóng góp min(W,kαT); k≥ceil(W/(αT)) phục hồi toàn bộ đóng góp của chủ. Quyền đa số vẫn W. HHI ví giảm không chứng minh HHI chủ giảm.

Nếu tỷ lệ f của W không thể chuyển khỏi ví gốc, phần còn lại chia đều k ví cho đóng góp min(fW+(1−f)W/k,αT)+(k−1)min((1−f)W/k,αT). Khi k→∞ và T>0, giới hạn là min(fW,αT)+(1−f)W. f=1 giữ nguyên trần theo ví; f=0 cho phép khôi phục toàn W. Đây là giả định về quyền có thể chuyển trước snapshot, không phải ước lượng mạng ủy quyền lịch sử.

Chi phí c/ví mới, ngân sách B cùng chủ cho k≤1+floor(B/c); dữ liệu chưa nhận diện c/B bằng USD. Các tỷ số B/c=0,1,3,15,∞ là kịch bản. Không tạo VP/ngân sách mới do aliases; vô hạn là giới hạn lý thuyết, không giao dịch thật.

H3 V1 được giữ nguyên và báo song song. Với cùng cơ hội thêm Yes và baseline không attacker thất bại, QC1 pass là tập con của M0 nên “không tăng quá 5 điểm phần trăm” có thể đúng cơ học. Tiêu chí V2 mới đã đăng ký: giữ ≥80% phòng vệ một ví trong các mức k cho phép, chỉ khi phòng vệ một ví dương; mẫu số 0 ghi undefined. Sybil_Bounds_V2 báo 1.890 tổ hợp tham số, mỗi tổ hợp 15 tình huống phiếu tất định; đây không phải xác suất thao túng thực tế.

Trong kịch bản W≥T đủ đa số, không khóa quyền, không giới hạn ví/chi phí, chủ có thể tự đạt ngưỡng sau chia ví. Khi honest Yes không bị cắt, phần phòng vệ do cắt chủ đó có thể mất toàn bộ. Không khái quát rằng mọi outcome luôn trở về M0 nếu honest wallets vẫn bị cắt; giới hạn này phụ thuộc cấu hình. Không thể khẳng định một trần theo ví chống Sybil dưới mọi giả định không nhận diện.


# Trạng thái kiểm định H1 H2 H3 V2

Giữ H1 giảm ≥20%, H2 mất không quá 5 điểm phần trăm, H3 cũ tăng thành công không quá 5 điểm phần trăm. Bảng Original_H3_V1 giữ kết quả cũ, không đổi thành xác nhận V2. Tiêu chí defense retention ≥80% là thiết kế bổ sung, không sửa H3 sau kết quả.

Gate mô hình cho 0 cấu hình hành vi đủ cả mẫu hình và scope verified. Vì vậy số lượt ABM QC1 xác nhận mới = **0**; trạng thái `not_run_gate_failed`. Không chạy thêm 4.500 lượt trên mô hình chưa vượt gate rồi gọi là nâng cấp bằng chứng.

Replay B chỉ cung cấp outcome retention và wallet counterfactual; không có nhãn lợi ích xã hội/động cơ để kiểm H2 và manipulation thực chứng. Historical_Proxy_Regions ghi rõ không nhận diện H1–H3 đầy đủ. Bounds Sybil kiểm logic và giả định, không có p-value thực chứng hoặc tần suất tấn công quan sát.

Kết luận giả thuyết đối với Decentraland thực tế vẫn **chưa đủ bằng chứng**. Điều này không đồng nghĩa mọi α chắc chắn không hiệu quả. Kịch bản Sybil không giới hạn cho bằng chứng phủ định có điều kiện đối với tuyên bố chống Sybil phổ quát; không biến nó thành ước lượng chính sách ngoài giả định.


# Miền α và tối ưu hóa có ràng buộc

Quy tắc đã cố định: chỉ xét ứng viên đáp ứng benefit≥20%, normal pass loss≤.05, defense retention≥.8 và tăng đình trệ normal≤.05 bằng so sánh ghép cặp/CI phù hợp; nếu nhiều ứng viên chọn α lớn nhất, rồi ưu tiên normal pass và worst-case manipulation. Không chọn mô hình theo miền α đẹp.

Chưa có mô hình hành vi vượt toàn gate, nên Robust_Optimal_Alpha ghi best_alpha_real_DAO=null và insufficient_evidence cho từng type. Các điểm Historical_Proxy_Regions chỉ là giao của giảm wallet withdrawal và giữ ≥95% kết quả từng thông qua; không được dùng thay các ràng buộc trên proposal bình thường hoặc thao túng.

Pareto hiển thị trade-off lịch sử; nó không nhận diện phúc lợi hoặc chủ sở hữu. Robust_Conditions chỉ ra hiệu quả phòng vệ phụ thuộc khóa quyền, số ví và tỷ số ngân sách/chi phí; khi mở uncertainty set đến chia ví không giới hạn, các kịch bản có thể làm phòng vệ mất hết. Thu hẹp uncertainty set bằng nhận diện chủ/quyền không chuyển được có thể tạo điều kiện khả thi, nhưng chưa có dữ liệu để chọn assumption như thực tế.

Phân biệt “không đáp ứng” trong kịch bản xác định với “chưa đủ bằng chứng” cho DAO thật. Không công bố α chung, α tối ưu toàn cục hoặc khoảng liên tục đã được xác nhận từ lưới hữu hạn. Nghiệm critical chính xác là tính chất counterfactual từng proposal, không là nghiệm tối ưu chính sách.


# Đánh giá mức bằng chứng

| Cấp | Trạng thái V2 | Căn cứ và giới hạn |
|---|---|---|
| 1 Toán học và kiểm thử | Đạt trong phạm vi đặc tả | QC1 exact, critical roots, owner budget/locked rights; 37 kiểm thử liên quan đạt |
| 2 Lịch sử quy tắc được đối chứng | Đạt bổ sung mức B trên 133 đề xuất; A chưa đạt | Registry phân loại trước replay; không đồng nhất B với direct production A |
| 3 ABM hiệu chỉnh và ngoài mẫu | Chưa đủ | So sánh ba mô hình và V1 bằng nested temporal; gate hành vi/scope chưa đạt; dữ liệu đã được xem trước |
| 4 Bền trên mô hình đã kiểm định và xác nhận | Chưa đạt | Không có cấu hình đủ điều kiện xác nhận; bounds toán học không thay thế ensemble ABM validated |

Ngay cả nếu sau này đạt cấp 4, đó vẫn là khuyến nghị dựa trên mô hình, không phải bằng chứng hiệu quả sau triển khai QC1 thật. Không thay trạng thái incomplete/failed bằng complete để thuận tiện bàn giao.
