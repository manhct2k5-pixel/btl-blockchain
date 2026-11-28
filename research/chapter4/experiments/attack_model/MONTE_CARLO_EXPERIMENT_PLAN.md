# Kế hoạch Monte Carlo, chưa thực thi

## Đơn vị và trạng thái sẵn sàng

Đơn vị ngẫu nhiên dự kiến là một world giả định được rút hoàn chỉnh: principal và các ví, tài sản/quyền snapshot, preferences, ngân sách, niềm tin, lịch thông tin cùng proposal. Một world được nhân bản thành các nhánh cơ chế và có/không hành động. Nhiều ví hoặc lượt quyết định trong cùng world không là các quan sát độc lập.

MC_READINESS.json hiện NOT_READY_FOR_CALIBRATED_MONTE_CARLO. Không có distribution đã fit, không bật runner quy mô lớn, không lấy 22 fixture làm pilot hiệu năng phòng thủ. Việc gọi model lặp trong test chỉ kiểm tính quyết định, không phải một thí nghiệm Monte Carlo.

## Quần thể và dữ liệu

Phạm vi tham chiếu lịch sử là B binding 1.023 proposal, 63.662 phiếu, 6.004 ví; phép cơ chế chung hiện chỉ có 943 Yes/No. Không gọi 6.004 ví là người độc lập hoặc toàn eligible. Không dùng C đã chọn theo outcome làm tập đại diện.

Các phân bố VP và mức tham gia có thể dùng làm mục tiêu hiệu chỉnh sau khi chọn development đúng thời gian. Chương 3 đã phân biệt development trước 01/01/2022 và các kỳ giữ lại; không fit trên toàn lịch sử rồi gọi ngoài mẫu. Các phân vị Baseline cũ có cohort khác phần B binding, cần kiểm lại trước khi dùng. Hiện chưa fit gì trong 4.3.

## Tham số cố định và chưa biết

| Nhóm | Cách chốt trước chạy |
| --- | --- |
| Công thức cơ chế, outcome, target | Phiên bản, đơn vị và bộ lọc đã khai báo |
| Các nguồn quan sát | VP/metadata/thời gian có provenance, tách kỳ dữ liệu |
| Principal cùng chủ và eligible nonvoters | Chưa biết; cần dữ liệu hoặc cấu hình giả định |
| Utility, ngân sách, epsilon, C,D | Chưa có phân phối thực nghiệm; không lấy từ VP/grant |
| Beliefs phụ thuộc cơ chế | Chưa có quy tắc cập nhật đủ căn cứ |
| Menu/khả năng hối lộ và verifier | Cần đặc tả giao thức, niềm tin và tính khả thi |
| Lịch khóa, tài trợ, thuê quyền | Chưa có dữ liệu và ràng buộc đầy đủ |

Nếu dùng phân phối giả định, phải chốt family, support, tham số, liên hệ giữa ví/proposal và nhãn ASSUMPTION trước. Không tự mặc định uniform/normal/lognormal khi chưa có căn cứ. Bất định về các giả định không được coi là chỉ nhiễu lấy mẫu; phân tích nhiều giả định thuộc thiết kế riêng ở mục độ nhạy, chưa chạy tại đây.

## Ghép cặp và nguồn ngẫu nhiên

Giữ chung world, principal resources, preferences, target, lịch ngoại sinh và các biến ngẫu nhiên tương ứng giữa cơ chế khi cùng ý nghĩa. Dùng các stream riêng theo loại biến, principal/proposal và replicate ID, với seed được suy bằng SHA256 từ master seed và nhãn ổn định. Không dùng hash() mặc định của Python làm seed. Không ghép một lần rút quyền khóa thiếu dữ liệu với Total VP hỗn hợp.

Dự kiến dùng đối tượng random.Random riêng cho stream và lưu Python version, seed, trạng thái hoặc các draws cùng manifest. [Tài liệu Python](https://docs.python.org/3/library/random.html) mô tả khả năng tạo các đối tượng RNG có trạng thái riêng; cần chốt phiên bản khi thực hiện. Hiện model không gọi RNG.

Phân tích chính nên dùng policy yield trên tập cơ hội cấu trúc chung giữa các cơ chế và giữ cả tự chọn không làm. Tỷ lệ thành công có điều kiện theo attempt vẫn báo nhưng các cơ chế có thể tạo mẫu số attempted khác nhau, nên không thay nó cho so sánh ghép cặp vô điều kiện. Cờ baseline đã là target cũng được báo; không đổi target sau chạy để tạo cơ hội có lợi.

## Số lần lặp và độ chính xác

Đề xuất thiết kế cố định trước chạy cho một tỷ lệ Bernoulli trên các world độc lập trong một stratum: mức tin cậy 95%, sai số tuyệt đối tối đa h=0,02. Dùng chặn Hoeffding:

$$
n\ge\frac{\ln(2/\alpha)}{2h^2}.
$$

Với alpha=0,05, n dự kiến 4.612 world độc lập cho estimand nhị phân đủ điều kiện. Căn cứ chặn xác suất xem [ghi chú học phần Stanford CS229](https://cs229.stanford.edu/summer2022/cs229-notes4.pdf). Đây là tính cỡ mẫu bảo thủ theo giả định độc lập, chưa phải số lượt đã chạy. Số eligible/attempted cuối cùng có thể nhỏ hơn, cần kế hoạch nguồn draw và xử lý thiếu mẫu được chốt trước; không dừng tùy tiện khi tỷ lệ đẹp.

Với chênh lệch ghép cặp D=S_m−S_TW có miền [-1,1], không dùng nguyên chặn miền [0,1]; chặn Hoeffding cho trung bình cần n≥2ln(2/alpha)/h². Nếu nhiều kiểm định hoặc stratification, phải phân bổ alpha/precision trước thay vì tái sử dụng một mức 95% cho mọi kết luận.

## Khoảng tin cậy và kết quả không rõ

Khi điều kiện Bernoulli độc lập phù hợp, dự kiến báo số success/n và khoảng Wilson 95%; tham khảo [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). Dùng khoảng cho chênh lệch ghép cặp trực tiếp hoặc bootstrap trên world/pair, không trừ hai khoảng đơn lẻ. Nếu tái dùng cùng proposal/wallet, cần phân tầng hoặc lấy mẫu theo cluster phù hợp; số dòng mô phỏng không biến thành quan sát lịch sử độc lập.

NOT_READY và INFEASIBLE báo riêng cùng lý do. Outcome không rõ có số đếm, tỷ phần đã biết và cận thành công, không được biến thành thất bại. Khi giả định phân phối chưa được chốt, Wilson cũng không biến tỷ phần kịch bản thành xác suất tấn công thực tại Decentraland.
