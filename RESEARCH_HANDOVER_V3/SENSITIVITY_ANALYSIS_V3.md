# Độ nhạy và phụ thuộc giả định

CRITERIA_SENSITIVITY dùng mục tiêu giảm10/20/30% và biên pass loss 2.5/5/10 điểm phần trăm đã định trước. WHALE_SENSITIVITY thay cutoff5/10/20%; không đổi ngưỡng sau khi nhìn kết quả. REPLAY_SUBGROUPS phân theo year,type,HHItercile,turnouttercile. DELEGATION_SENSITIVITY phân tỷtrọng ủy quyền thấp/vừa/cao khi ánhxạ được, không cộng ủy quyền hai lần. Không có biến chi phí hoặc danh tính chủ trong thí nghiệm.

Alpha là yếu tố cơ học mạnh: trầnrấtthấp có thể làm pass loss rấtlớn. Ở1/3 xuất hiện phụ thuộc mới, chứng minh hướng hiệu ứng không đơn điệu. Kết quả nhạy theo type: POI có một khoảngproxy riêng trong khi pooled không có. Dữ liệu type/year thưa không đủ cho kiểm định xác nhận; không bỏ ôxấu.

Phản ứng strengths0,.25,.5,1 và hai chiềuđốiứng là giả định minh bạch, không khoảng ước lượng QC1. EXPERIMENT_SUMMARY_V3 giữ mỗi response×cell×alpha và MC halfwidth, standardized paired effect. ROBUST_SCENARIO_REGIONS lấy trường hợp xấu nhất trong tập này, giữ Rundefined nếu không có pivotality cơ sở. Phân tíchseed dùng pilot và seedcuối táchriêng, cap500 không che precisionfailure.

Mối liênhệ HHI-turnout và tỷtrọng ủy quyền được xem là mô tả. Chưa có thiết kế nhân quả để xếp hạng tầmquantrọng của từng tham số thực tế; không gán “tham số ảnhhưởng nhất” bằng một bảng correlation. Mọi kếtluận tối ưu phải ghi rõ phạm vi proxy/scenario/validatedpolicy.
