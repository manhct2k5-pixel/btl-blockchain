# Đối chứng cơ học trên lịch sử

## Phạm vi và phương pháp

Kết quả giả định khi áp cơ chế QV giới hạn lên dữ liệu biểu quyết lịch sử. Không phải quản trị QV đã xảy ra ở Decentraland.

Giữ toàn mẫu B binding gồm 1.023 đề xuất, 63.662 phiếu cuối và 6.004 ví đã tham gia. Không dùng riêng C gồm 1.006 đề xuất vì C đã được chọn theo khả năng khớp outcome. Bộ nạp nguồn cũ kiểm 912 checksum raw và 11 checksum chuẩn hóa, đồng thời kiểm nguồn rộng hơn gồm 2.852 proposal và 177.729 phiếu. Import được xác nhận trỏ đúng baseline/engine.py.

Phiếu, VP, thời gian và lựa chọn giữ nguyên. Dữ liệu được tính ở mốc sau đóng; không gọi retained records là lịch sử đầy đủ các lần đổi phiếu. Mọi 1.023 đề xuất có một dòng QV_RESULTS.csv, kể cả dòng không đánh giá được. Tổng raw VP theo từng lựa chọn và số phiếu khớp 4.2.1 trên toàn bộ mẫu. Các nhãn chính thức không dùng để hiệu chỉnh chính sách thử nghiệm.

## Loại trước khi xem kết quả

| Nhóm không trùng nhau | Số đề xuất | Trạng thái |
| --- | ---: | --- |
| Yes/No nhưng họ quy tắc đặc biệt | 46 | UNASSESSED_SEMANTICS |
| Có Abstain, đồng thời họ quy tắc đặc biệt | 34 | UNASSESSED_SEMANTICS |
| Tổng không đánh giá | 80 | Giữ dòng và lý do |
| Đủ điều kiện | 943 | Có kết quả giả định |

Trong 46 trường hợp đầu có 31 early_three, 9 abstain_legacy và 6 abstain_default. Nhóm 34 có ba lựa chọn thuộc abstain_legacy. Vì lý do có thể chồng nhau, 80 cờ họ đặc biệt và 34 cờ không nhị phân không được cộng thành 114 đề xuất. Không có trường hợp lịch sử nào chưa giải được về mặt số học.

## Kết quả trên 943 đề xuất đủ điều kiện

| Kết quả ứng viên lịch sử | Kết quả thử nghiệm căn VP | Số đề xuất |
| --- | --- | ---: |
| ACCEPTED | ACCEPTED | 372 |
| ACCEPTED | REJECTED | 6 |
| REJECTED | ACCEPTED | 163 |
| REJECTED | REJECTED | 402 |

Đối chứng lịch sử có 378 ACCEPTED và 565 REJECTED trên cùng 943 đề xuất. Chính sách thử nghiệm có 535 ACCEPTED và 408 REJECTED. Có 169/943 đề xuất đổi kết quả, xấp xỉ 17,92%. Mẫu số không bao gồm 80 dòng chưa đánh giá; tỷ lệ không phải xác suất hoặc tỷ lệ ngăn tấn công.

So sánh này thay cả công thức trọng số và điều kiện thông qua. Khi giữ chung chính sách đa số mới, chỉ đổi VP tuyến tính sang căn VP, 37/943 đề xuất đổi kết quả, xấp xỉ 3,92%. Nếu giữ VP tuyến tính nhưng chuyển từ chính sách lịch sử sang chính sách mới, 142/943 đề xuất đổi kết quả. Ba số đếm có giao nhau và không cộng tuyến tính; bảng từng đề xuất giữ cả ba cờ để kiểm tra.

Đây là đối chứng chính sách cố định để phân biệt hai thay đổi, không là chạy nhiều biến thể hoặc tối ưu tham số. Việc bỏ ngưỡng thắng VP tuyệt đối trong quy tắc mới giải thích vì sao không thể quy mọi chênh lệch lịch sử cho căn bậc hai.

## Tập trung và giới hạn

Gini điểm căn VP thấp hơn Gini raw VP ở 941/942 đề xuất có chỉ số xác định trong tập 943 đề xuất được đánh giá; một trường hợp bằng nhau và một trường hợp tổng VP bằng 0 nên chỉ số không xác định. Cả hai phân bố đo trên cùng tập ví có phiếu cuối, kể cả VP 0; không thay mẫu số thành số người. Các phân vị và HHI nằm trong CSV với tiền tố raw_ và qv_. Điểm căn là xấp xỉ 100 chữ số có nghĩa cho mô tả; quyết định kết quả có chứng nhận độc lập.

Tập ví cố định làm phép nén VP có ý nghĩa mô tả nhưng không xác nhận cùng chủ hoặc Sybil resistance. 6.004 địa chỉ không được coi là 6.004 người. Dữ liệu delegation hiện tại không được cộng vào snapshot lịch sử. Các cờ DEFAULT, ngân sách, deployment và đối chiếu Governance vẫn được giữ theo nguồn. Toàn B binding vốn có 49 phụ thuộc DEFAULT, 10 cờ ngân sách và bảy lệch nhãn chính thức; cơ chế mới không sửa các kết quả cũ.

Không suy kết quả thành thực thi ngân sách, mức công bằng, tối ưu xã hội, chi phí USD hoặc hiệu quả phòng thủ. Sở thích, niềm tin, eligible nonvoters và chủ ví chưa được quan sát đầy đủ.
