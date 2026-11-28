# Kết quả pilot Monte Carlo Cấp A

Đây là kết quả có điều kiện theo phân phối SYNTHETIC_ASSUMPTION đã khóa trước chạy, không là hành vi tấn công quan sát tại Decentraland. Master seed 4302026, Python 3.12.10. Không hiệu chỉnh dữ liệu hoặc chọn lại seed, target hay cap theo outcome.

Đã thực thi 120 world duy nhất: 100 MAIN và 20 VE riêng. Có 320 dòng world×mechanism, mỗi dòng lưu cả nhánh không hành động và nhánh chính sách tấn công. Replay cùng world không được cộng thành lượt độc lập mới.

## Mẫu số và số đếm

| Nhóm/cơ chế | World | Khả thi | Không khả thi | Chưa sẵn sàng | Tự từ chối | Thực hiện | Thành công | Thất bại |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MAIN TW | 100 | 68 | 32 | 0 | 31 | 37 | 4 | 33 |
| MAIN QV | 100 | 68 | 32 | 0 | 31 | 37 | 5 | 32 |
| MAIN Capping | 100 | 68 | 32 | 0 | 31 | 37 | 6 | 31 |
| VE riêng | 20 | 14 | 6 | 0 | 5 | 9 | 2 | 7 |

Không có outcome chưa rõ trong các lượt thực hiện của pilot. NOT_READY=0 phản ánh input tổng hợp đầy đủ cho các họ được bật, không có nghĩa đã giải quyết thiếu dữ liệu kinh tế ngoài đời. HELD_LOAN không được bật; FLASH vẫn chỉ là kiểm bất biến trong bộ test.

## Tỷ phần và khoảng Wilson 95%

| Cơ chế | Thành công/thực hiện đã biết | Wilson 95% | Thành công/cơ hội khả thi | Wilson 95% |
| --- | --- | --- | --- | --- |
| TW | 4/37 = 10,81% | 4,29–24,71% | 4/68 = 5,88% | 2,31–14,17% |
| QV | 5/37 = 13,51% | 5,91–27,98% | 5/68 = 7,35% | 3,18–16,09% |
| Capping | 6/37 = 16,22% | 7,65–31,14% | 6/68 = 8,82% | 4,11–17,94% |
| VE riêng | 2/9 = 22,22% | 6,32–54,74% | 2/14 = 14,29% | 4,01–39,94% |

Khoảng dùng đúng mẫu số từng cột, với giả định các world độc lập từ cùng bộ sinh trong mỗi nhóm và các điều kiện lọc đã định trước. Chúng chỉ mô tả sai số lấy mẫu Monte Carlo có điều kiện, không bao phủ sai phân phối giả định, thiếu dữ liệu thực hoặc thiếu phản ứng chiến lược. Công thức Wilson tham khảo [NIST](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). Không so hai cơ chế như các mẫu độc lập chỉ vì mỗi bên có một khoảng.

## Các họ trong nhóm chính

| Họ | World | Khả thi | Thực hiện | TW thành công | QV thành công | Capping thành công |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SWITCH | 32 | 25 | 11 | 2 | 2 | 2 |
| BRIBE_E | 27 | 9 | 6 | 1 | 2 | 2 |
| MOBILIZE | 24 | 19 | 15 | 1 | 0 | 0 |
| SPLIT | 17 | 15 | 5 | 0 | 1 | 2 |

Trong nhóm VE riêng, SWITCH có 5 world/4 khả thi/2 thực hiện/1 thành công; BRIBE_E là 8/5/3/1; MOBILIZE là 7/5/4/0. Không có SPLIT VE được ghi thất bại thay cho tính năng thiếu.

## Chi phí

| Nhóm/cơ chế | Tổng trả | Phí attacker | Peak escrow lớn nhất | Tổng hoàn | Tiền chi ở các lượt thất bại |
| --- | ---: | ---: | ---: | ---: | ---: |
| TW | 18 | 21 | 12 | 22 | 24 |
| QV | 18 | 21 | 12 | 22 | 21 |
| Capping | 18 | 21 | 12 | 22 | 20 |
| VE riêng | 7 | 3 | 6 | 5 | 7 |

Tất cả tiền là TEST_COIN. Phí trong bảng là phí attacker, không cộng chi phí do người nhận tự trả như khoản attacker chi. Sổ từng principal trong MC_RESULT_DETAILS.json giữ cả các phí của người nhận và bảo toàn hệ thống. Ba dòng MAIN được ghép cặp, không cộng chúng thành chi phí của 300 cuộc tấn công độc lập.

Tổng chi phí cơ hội/vốn utility khai báo là 17/21 ở mỗi nhánh MAIN và 2/6 ở VE. Chúng là proxy phẳng theo từng lượt, không là ước lượng lãi hoặc phúc lợi xã hội, không đổi sang TEST_COIN hay USD.

## Thời gian và tập trung

Trên 37 lượt thực hiện của mỗi cơ chế MAIN, thời gian quyết định trung bình 2 giây; hoàn tất 14,65 giây, khoảng 1–79; đánh giá cuối 82,24 giây, khoảng 79–103. Trên chín lượt VE thực hiện, các trung bình tương ứng 1,44; 27,44 và 79 giây. Chênh lệch này do quy trình BRIBE_E phải settlement, SPLIT hoàn tất trước snapshot và phân bố family khác nhau, không phải tốc độ blockchain.

Gini ví hiệu lực trung bình sau chính sách là TW 0,2315, QV 0,1308, Capping 0,1097; HHI tương ứng 0,3658;0,3213;0,3241. Theo principal tổng hợp, Gini là 0,2337;0,1479;0,1264 và HHI 0,3937;0,3519;0,3544. Các chỉ tiêu tính trên cùng loại quần thể ballot cuối trong từng world, không phải eligible universe.

VE riêng có Gini/HHI theo ví trung bình 0,2917/0,4136 và theo principal 0,2773/0,4250. Đây là nhóm nguồn lực khác, không xếp hạng với MAIN. Tổng registry VP và participating VP được giữ riêng trong CSV; giảm Gini không chứng minh giảm rủi ro phối hợp hoặc chia ví.

MC_SUMMARY.json còn giữ n, mean, sd, min, max và thống kê theo từng cơ chế/family. Không có lựa chọn lại phân phối để cải thiện các số này.
