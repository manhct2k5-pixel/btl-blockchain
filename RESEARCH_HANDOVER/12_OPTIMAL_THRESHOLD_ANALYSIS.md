# Phân tích ngưỡng phù hợp trong lưới hữu hạn

Trong 90 ô α × tập trung × số ví, **12 ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **0 cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.

| hypothesis   |   fails |   inconclusive |   meets |
|:-------------|--------:|---------------:|--------:|
| H1           |      59 |              9 |      22 |
| H2           |      10 |              0 |      80 |
| H3           |       0 |              3 |      87 |

Mỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`.

Miền khả thi được định nghĩa bằng giao trạng thái meets của H1,H2,H3 trong từng concentration/k, không dùng p-value nhỏ nhất hoặc weighted score để lựa chọn. Nếu một ô fails thì không đáp ứng bằng chứng trong mô hình; nếu inconclusive thì chưa xác định. Không có hàm phúc lợi nhận diện duy nhất “tối ưu”.

Pareto_Frontier đánh dấu α không bị α khác vượt trội ở cả dominance thấp hơn, normal pass cao hơn, manipulation thấp hơn trong cùng tầng. Pareto không tương đương đáp ứng practical margins và không phải chống Sybil. Hình 13 và 14 hỗ trợ đọc trade-off; phải đọc đủ 15 tầng trong bảng. Chưa chạy lưới dày/xác nhận độc lập quanh vùng hẹp nên không công bố khoảng α liên tục hoặc ngưỡng tối ưu toàn cục.

Do M0 chưa xác thực và quy tắc lịch sử chưa đủ, kết luận cho Decentraland thực tế thuộc **trường hợp 6: chưa đủ bằng chứng**. Kết luận riêng trong mô hình giả định đọc từ bảng theo từng tầng; không thay câu kết luận thực chứng bằng số ô synthetic meets.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
