# Giao diện chuyển tiếp Chương 3 sang Chương 4

Chưa lập trình hoặc chạy ABM, Monte Carlo hay cơ chế phòng thủ. Tài liệu này là hợp đồng dữ liệu và điều kiện kiểm chứng cho bước sau, không là thiết kế thí nghiệm đã thực hiện.

## 1. Câu hỏi nghiên cứu được giữ nguyên

RQ2: Động lực kinh tế vi mô nào chi phối quyết định thao túng biểu quyết của các tác tử hữu trí?

RQ3: Hệ quả động lực học (dynamics) của các cuộc tấn công thao túng khi mô phỏng trên quy mô lớn là gì?

RQ4: Hiệu năng của các cơ chế phòng thủ trong việc giảm thiểu rủi ro thao túng trên không gian ABM ra sao?

Chương 3 cung cấp cấu trúc động cơ và ràng buộc phục vụ RQ2 cùng mốc kiểm tĩnh. Nó chưa trả lời RQ3/RQ4 bằng kết quả mô phỏng.

## 2. Dùng được ngay, với phạm vi kèm theo

| Thành phần | Nguồn | Đơn vị/khóa | Cách dùng và điều kiện |
| --- | --- | --- | --- |
| Phiếu và metadata | votes_recovered hai cohort, proposal_metadata | vote_id, Snapshot ID; VP, UTC, choice index | Chọn đúng cohort có rule; không nối chồng dữ liệu cũ/mới để cộng phiếu |
| Lõi tally/Governance | baseline/engine.py, catalog, RULE_CATALOG | Tổng theo choice; candidate commit, threshold | Kiểm phiên bản ứng viên, DEFAULT, deployment; không nhận nhãn chính thức làm đầu vào outcome |
| Phạm vi chính B binding | primary_binding_B trong 3.3.1 | 1.023 proposal, 63.662 phiếu, 6.004 ví | Quần thể tham gia quan sát có điều kiện, không toàn eligible |
| Bản replay C đã có | baseline/abm_inputs | 1.006 proposal, 5.921 ví | Chỉ dùng replay có điều kiện; chưa là bộ đầu vào đầy đủ cho B binding |
| Biên S1/S2 | RESULTS và DIRECTION_INTERVALS 3.3.1 | VP, endpoint inclusion, source/destination | Mốc kiểm thuật toán; không gán free VP hoặc quyền điều khiển ví |
| Tập ví S3 | RESULTS và WALLET_DIRECTION_CERTIFICATES | Tối ưu/cận trên, trọng số và số ví chứng nhân | Chỉ 335 tối ưu; 273 cận trên; không tối ưu số ví |
| Điều kiện tới hạn và tập trung | RESULTS, GROUP_METRICS, CAPACITY_CURVES 3.3.2 | Sau đóng; tỷ số không đơn vị | Mục tiêu đối chiếu kết quả, không thông tin trước quyết định |
| Đối chứng snapshot | Mệnh đề 3.9, FEASIBILITY 3.2.2 | Delta VP=0 theo điều kiện | Chỉ thay số dư tạm mà state chốt không đổi không được cộng VP |

Không suy rằng abm_inputs hiện có cho C tự bao phủ 17 proposal B binding ngoài C. Nếu xây bộ đầu vào B, phải liên kết lại từ nguồn và công bố đủ 1.023 thay vì lặng lẽ dùng agent list C.

## 3. Có thể ước lượng từ dữ liệu nhưng chưa là tham số hành vi đã fit

Phân bố VP, số phiếu quan sát, thời gian xuất hiện và mức tập trung có thể mô tả theo nhóm. Chỉ phát triển quy tắc hiệu chỉnh trên development đóng trước 01/01/2022 UTC theo phạm vi đã chốt; validation năm 2022 và final_historical từ năm 2023 dùng đối chiếu. Các phân vị toàn mẫu trong Chương 3 không được đưa ngược vào fit rồi gọi kiểm định ngoài mẫu.

Sáu phân vị trong baseline/abm_inputs/empirical_parameters.csv được xây từ toàn B-development gồm 487 đề xuất và 15.216 phiếu. Phần B binding-development của phân tích 3.3 chỉ có 257 đề xuất. Không gọi các phân vị cũ là phân phối riêng B binding hoặc tái sử dụng chúng như tham số đã hiệu chỉnh đúng cohort mà không kiểm phạm vi. Đây là khác biệt mẫu, không phải thay số liệu.

Quan sát lặp cùng ví qua đề xuất cần được bảo toàn hoặc nêu rõ khi tạo đối chứng phá phụ thuộc. Không lấy độc lập từng phiếu như độc lập tài sản/con người. Chưa có eligible turnout để hiệu chỉnh đầy đủ quyết định tham gia.

## 4. Phải bổ sung hoặc công bố là giả định

- Sở thích, lợi ích riêng, giá trị ngăn chặn, độ ngại rủi ro và ngưỡng cảm nhận epsilon.
- Ngân sách theo đồng, nghĩa vụ chung nhiều ví/đề xuất, tín dụng và hạn mức tiếp cận.
- Hàm huy động quyền hợp lệ, eligible nonvoters, cùng chủ giữa ví, quyền thay phiếu và phối hợp.
- Menu tiền, điều kiện cam kết, xác minh hành động, thực trả, chế tài hoặc uy tín nếu dùng trong mô hình hối lộ.
- Giá, độ sâu lịch sử, phí, chi phí cơ hội, thời hạn và thu hồi cho một kênh cụ thể.
- Niềm tin về người khác, thông tin nhận được, độ trễ và quy tắc cập nhật; không đặt xác suất tùy ý như thể quan sát.
- Quan hệ outcome với quyết định hành chính, ngân sách và thực thi.

## 5. Yêu cầu kiểm trước mọi kết quả Chương 4

1. Chọn rõ replay hay hành vi giả định; không gọi phát lại là dự báo.
2. Chốt quần thể, mục tiêu, rule, kỳ dữ liệu và miền hành động; giữ các cờ thiếu chứng cứ.
3. Thông tin tác tử tại t không chứa tương lai; xử lý cùng giây theo lô khi thiếu thứ tự.
4. Ngân sách dùng chung đúng tác tử, không tự sinh nguồn lực theo ví hoặc vòng.
5. Chuyển giao chỉ ghi một lần, tài sản/nợ cuối chân trời được xử lý, VP không tự đổi thành tiền.
6. Kiểm tại và hai phía biên mở/đóng; giữ nguyên labels và tránh cộng delegation.
7. So phòng thủ trên cùng nguồn lực, sở thích, cohort và định nghĩa thành công; cho hành vi phản ứng theo cùng quy tắc thay vì dùng đáp án cuối làm thông tin trước.
8. Tách bất định chứng cứ, giả định hành vi và giới hạn thuật toán. Không gộp cận trên S3 vào tối ưu hoặc gọi ratio là xác suất.

Chương 4 có thể bắt đầu đặc tả các thí nghiệm có điều kiện bằng những đầu vào này. Chưa đủ để gọi một mô hình đã hiệu chỉnh toàn bộ Decentraland năm 2026 hoặc báo chi phí tấn công USD.
