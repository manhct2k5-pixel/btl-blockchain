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

