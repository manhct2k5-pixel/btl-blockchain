# Hiệu chỉnh và kiểm định M0

Tách theo thời điểm tạo 2024-01-01 UTC: train 1428 proposal, holdout 354 proposal thuộc tập nhị phân khám phá; chưa phải mẫu quy tắc production đã xác minh. Không điều chỉnh tham số sau khi thấy holdout. Fit số chủ = median số ví train/.7 với .7 là giả định turnout; fit ngưỡng = .7×median(T/VP tham gia), clip [.02,.8]. Nhận diện tổng chủ không thể suy duy nhất từ ví tham gia.

MH1/MH2/MH4 yêu cầu KS≤.2; MH3/MH5/MH6 sai khác tỷ lệ≤.05; MH7 cần đủ nhóm loại/giai đoạn và quy tắc xác minh. Chạy 50 seed kiểm định riêng (800000–800049) ×24 kỳ, không tính vào MAIN. MH1 dùng tổng VP chuẩn hóa bởi median train vì mô hình dùng tổng nguồn=1; không giả vờ dự báo giá trị tuyệt đối VP chain. MH6 dùng pivotal owner so proxy wallet lịch sử và ghi khác đơn vị.

| pattern   |   statistic | criterion                                               | passed   | note                                                                                 |   observed |   simulated |
|:----------|------------:|:--------------------------------------------------------|:---------|:-------------------------------------------------------------------------------------|-----------:|------------:|
| MH1       |   0.622952  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH2       |   0.314167  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH4       |   0.562302  | 0.2                                                     | False    | KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value | nan        |  nan        |
| MH3       |   0.0592514 | 0.05                                                    | False    | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.194915 |    0.254167 |
| MH5       |   0.0269633 | 0.05                                                    | True     | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.59887  |    0.625833 |
| MH6       |   0.516553  | 0.05                                                    | False    | proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed                   |   0.167614 |    0.684167 |
| MH7       | nan         | type and governance period support >=30, verified rules | False    | No type-specific behavioral fit; historical deployment unverified                    | nan        |  nan        |
| Overall   | nan         | nan                                                     | False    | M0 not empirically validated; all ABM inference conditional on assumptions           | nan        |  nan        |

M0 không đạt kiểm định ngoài mẫu; kết luận mô phỏng chỉ có điều kiện trong mô hình giả định. MH7 chưa triển khai hiệu chỉnh hành vi riêng từng loại/giai đoạn; formal rule evidence chưa đủ. Pass-rate đơn lẻ gần dữ liệu không cứu mô hình khi các mẫu hình khác thất bại. Hình 05 minh họa chẩn đoán, không gộp các thước đo khác đơn vị thành điểm tổng.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
