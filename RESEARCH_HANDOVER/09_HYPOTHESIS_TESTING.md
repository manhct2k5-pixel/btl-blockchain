# Kiểm định giả thuyết

Trong 90 ô α × tập trung × số ví, **12 ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **0 cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.

| hypothesis   |   fails |   inconclusive |   meets |
|:-------------|--------:|---------------:|--------:|
| H1           |      59 |              9 |      22 |
| H2           |      10 |              0 |      80 |
| H3           |       0 |              3 |      87 |

Mỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`.

Bootstrap ghép cặp 20.000 lần trên seed; mỗi lần lấy toàn bộ trung bình lượt, giữ phụ thuộc 24 kỳ và cùng seed giữa cơ chế. H1 dùng 1−mean(rateQC1)/mean(rateM0), không lấy trung bình tỷ số seed; nếu baseline bằng 0 hoặc bootstrap denominator không đủ thì null/inconclusive. H2/H3 dùng mean chênh lệch seed. CI 95% thường để mô tả; kết luận dùng đuôi .05/(2×270) bảo thủ cho 6 α×15 tầng×3 giả thuyết. Percentile bootstrap ở đuôi xa với 50 seed có độ chính xác hữu hạn; p_bootstrap là bổ trợ, không là bằng chứng duy nhất.

Meets nếu toàn CI ở phía đáp ứng biên; fails nếu toàn CI ở phía không đáp ứng; còn lại inconclusive. Chưa đủ bằng chứng không phải bác bỏ cơ chế. Cỡ hiệu ứng dz dùng SD chênh lệch seed; SD=0 ghi null. Không coi mỗi kỳ trong seed là mẫu độc lập. Mỗi kết quả có n, estimate, margins, CI, p điều chỉnh và evidence_scope. Độ nhạy margins và phân nhóm là khám phá, không đổi H1–H3 chính.

H3 có ràng buộc cấu trúc khi giữ nguyên phiếu và cùng baseline counterfactual; mô hình thích nghi có thể phá thứ tự này. Vì vậy cần đọc defense loss, normal_pass, paralysis và owner concentration cùng H3. Không gọi trần theo ví là chống Sybil chỉ vì H3 meets.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
