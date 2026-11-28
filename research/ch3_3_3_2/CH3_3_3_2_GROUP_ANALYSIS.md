# Phân tích điều kiện tới hạn theo loại và thời kỳ

Tập chính gồm 1,023 đề xuất B binding lịch sử, với 63,662 phiếu và 6,004 ví phân biệt xuất hiện trong mẫu. Mỗi chỉ tiêu tập trung được tính lại theo từng đề xuất từ đúng phiếu của B; không lấy đặc trưng mẫu C. Có một đề xuất tổng VP bằng 0 nên Gini, HHI, tỷ trọng và m/V không xác định. Bảy sai khác với trạng thái chính thức và 49 trường hợp thiếu chứng cứ DEFAULT được giữ nguyên.

## Các điều kiện quan sát được

| Điều kiện | Định nghĩa định lượng | Số đề xuất | Giới hạn |
| --- | --- | --- | --- |
| Ngưỡng phân bổ hữu hạn | S1 có tối thiểu hoặc infimum hữu hạn | 608 | Một nguồn và một đích, VP chia được |
| Thiếu tổng VP đạt ngưỡng | S1 không khả thi và V<T trong quy tắc áp ngưỡng | 410 | Không loại S2 hoặc mọi chiến lược khác |
| Vướng cấu trúc lựa chọn ứng viên | S1 không khả thi và không thuộc V<T | 5 | Cả năm có khoảng trống DEFAULT |
| Nhu cầu bổ sung hữu hạn | S2 có tối thiểu hoặc infimum hữu hạn | 1017 | Chưa biết nguồn cung VP hợp lệ chưa dùng |
| Một phiếu đủ sức chuyển outcome | Tồn tại ví và đích khác có G(S−w e_s+w e_d)=y* | 377 | Không chứng minh động cơ hoặc quyền kiểm soát |
| Biên nghiêm ngặt S1 | m là infimum không thuộc miền đích | 301 | Phải có x>m, không cộng epsilon tùy ý |
| Biên nghiêm ngặt S2 | m là infimum không thuộc miền đích | 167 | Nguồn cung và điểm biên là hai điều kiện khác nhau |

| Kịch bản | Tối thiểu đạt được | Infimum không đạt | Cận trên khả thi | Không khả thi trong miền |
| --- | --- | --- | --- | --- |
| Chuyển VP liên tục | 307 | 301 | 0 | 415 |
| Thêm VP đủ điều kiện | 850 | 167 | 0 | 6 |
| Chuyển ví nguyên vẹn | 335 | 0 | 273 | 415 |

Các nhóm điều kiện có thể giao nhau. Không cộng số nhóm thành số đề xuất độc lập. Bất khả thi chỉ có hiệu lực trong miền đã định nghĩa; không phải bất khả xâm phạm trước mọi chiến lược. Nhu cầu S2 hữu hạn không xác nhận nguồn cung.

## Ngưỡng tương đối

| Kịch bản | Trạng thái | n chuẩn hóa được | Q25 m/V | Trung vị m/V | Q75 m/V |
| --- | --- | --- | --- | --- | --- |
| Chuyển VP liên tục | EXACT_MINIMUM | 307 | 0.3533 | 0.4999 | 0.5000 |
| Chuyển VP liên tục | INFIMUM_ONLY | 301 | 0.1524 | 0.3028 | 0.4235 |
| Thêm VP đủ điều kiện | EXACT_MINIMUM | 849 | 0.9445 | 1.0000 | 2.7597 |
| Thêm VP đủ điều kiện | INFIMUM_ONLY | 167 | 0.7104 | 0.9369 | 0.9996 |
| Chuyển ví nguyên vẹn | EXACT_MINIMUM | 335 | 0.2916 | 0.5626 | 0.7602 |
| Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 273 | 0.2070 | 0.3774 | 0.4989 |

Tỷ số m/V bằng 0,5 nghĩa lượng thay đổi bằng một nửa tổng VP quan sát, không phải xác suất 50%. Giá trị S2 vượt 1 là có thể về toán học vì bổ sung không giữ tổng; điều đó không chứng minh lượng VP tương ứng tồn tại. Một trường hợp tổng bằng 0 làm S2 có 849/850 tối thiểu chuẩn hóa được.

Trên 335 nghiệm S3 đã chứng minh, trung vị chênh lệch giữa tối thiểu ví và ngưỡng S1 là 122740.178621 VP. Khi S1 chỉ có infimum, chênh lệch vẫn đo so với infimum, không giả định một nghiệm liên tục đạt được. Với 273 cận trên S3, chênh lệch chỉ là cận trên của khoảng cách tối ưu.

## Loại đề xuất và thời kỳ

| Nhóm | Giá trị | n | S1 hữu hạn | Tỷ phần S1 hữu hạn | Trung vị m/V tối thiểu | Trung vị m/V infimum | Có phiếu đơn đảo được |
| --- | --- | --- | --- | --- | --- | --- | --- |
| proposal_type | ban_name | 62 | 38 | 61.29% | 0.6094 | 0.4999 | 26 |
| proposal_type | catalyst | 2 | 1 | 50.00% | 0.5000 | không xác định | 1 |
| proposal_type | governance | 44 | 35 | 79.55% | 0.4993 | 0.2750 | 22 |
| proposal_type | grant | 451 | 246 | 54.55% | 0.4816 | 0.2968 | 147 |
| proposal_type | linked_wearables | 73 | 24 | 32.88% | 0.3605 | 0.1809 | 20 |
| proposal_type | poi | 391 | 264 | 67.52% | 0.5000 | 0.3229 | 161 |
| phase | development | 257 | 129 | 50.19% | 0.5000 | 0.3166 | 96 |
| phase | final_historical | 114 | 93 | 81.58% | 0.4955 | 0.3134 | 50 |
| phase | validation | 652 | 386 | 59.20% | 0.5000 | 0.2955 | 231 |

development là đóng trước 01/01/2022 UTC; validation là năm 2022; final_historical là phần lịch sử từ 01/01/2023 theo phân chia Baseline. Đây là nhãn giai đoạn đã có, không được chọn lại theo độ nhạy. Catalyst chỉ có hai quan sát; không suy kết luận quần thể từ mẫu rất nhỏ.

Tỷ phần S1 hữu hạn khác nhau giữa nhóm nhưng không là tỷ lệ bị tấn công. Mẫu cuối lịch sử có thành phần quy tắc và loại đề xuất khác. Các trung vị exact và infimum tách riêng nên không được đọc như cùng một phép xếp hạng an toàn.

## Tổng VP và ngưỡng thông qua

410/415 trường hợp S1 không khả thi có V<T. Đối với các quy tắc áp ngưỡng tương ứng, mọi lựa chọn có VP không vượt V, nên giữ tổng không thể tạo một lựa chọn đạt T. Cả 410 trường hợp này đều có ngưỡng S2 hữu hạn, cho thấy thay đổi miền hành động có thể tháo gỡ ràng buộc toán học của việc giữ tổng. Điều đó vẫn chưa xác minh nguồn cung VP chưa dùng. Năm trường hợp còn lại như sau:

| Snapshot ID | Outcome gốc | Tổng VP / T | Cờ DEFAULT |
| --- | --- | --- | --- |
| 0x0a581f2f7ea548cc89c88b4fee8c592ef1612532085d898eb8f1a82d20e02c46 | FINISHED | 5.6509 | True |
| 0x27e63750163862670336fd6d39478c16a9cb93f4c5d5d56f140dbbb5cca7522d | FINISHED | 2.9761 | True |
| 0x84e766eda6d1848e29ac6fda1929b7275446143b63c04684e307eeb6a84dd132 | FINISHED | 3.2668 | True |
| 0xb91ffde348d5fda167e611afe5e42447023a39f3a5257707326b86d995f2d38e | REJECTED | 1.0415 | True |
| 0xc6247d22f266f76ea7842117fb2fe6b5c027a1582bc211710908141a5ffc51b5 | FINISHED | 3.6659 | True |

Cả năm đều dùng họ abstain_default ứng viên và lựa chọn gốc yes/no. Bốn grant có outcome FINISHED, mục tiêu REJECTED và V≥2T: dù phân bổ lại giữa hai lựa chọn, winner luôn có ít nhất V/2≥T. Trong nhánh ứng viên chưa nhận diện cặp hai lựa chọn này, outcome tiếp tục FINISHED. Một linked_wearables đang REJECTED có mục tiêu ACCEPTED; cặp yes/no không được nhánh ứng viên nhận diện nên không đạt ACCEPTED. Không coi đây là sự thật production, vì cả năm phụ thuộc khoảng trống DEFAULT.

| Thiếu chứng cứ DEFAULT | n | S1 thiếu tổng | S1 vướng khác | Phiếu đơn đảo được |
| --- | --- | --- | --- | --- |
| False | 974 | 403 | 0 | 366 |
| True | 49 | 7 | 5 | 11 |

## Khoảng cách tới ngưỡng

| Hạng theo |g| | Snapshot ID | Loại | Outcome | g=(T−W)/T |
| --- | --- | --- | --- | --- |
| 1 | QmeaYbHi18r5WzY515oQ4UQzv5dwETS8oNYHjyks7vnrxf | poi | REJECTED | 0.00069388 |
| 2 | 0x86687461c985cb876c5e3ea129b8e19e4059eac02918583d03588ea9e1580d4d | linked_wearables | ACCEPTED | -0.00086367 |
| 3 | 0x768ee01f696cbdb8f94c2e62ae2f42e034adbd3c2afb263c3b9e93cd30703ea4 | linked_wearables | ACCEPTED | -0.00092659 |
| 4 | QmWZ51mYHJz8LoBADSfDmfauQrKZMGzAaxWgd3P6ERTWqT | governance | ACCEPTED | -0.00256605 |
| 5 | 0xcdb4c67d13bf44d8c424cae6c224c0b0974ac5643881d653a637c75ef3fdd19b | grant | ACCEPTED | -0.00574859 |
| 6 | QmcMwmsWLzRdNYeZXPzzhFtaYDH7JHqm7KeptsuGnKvm33 | poi | REJECTED | 0.00676560 |
| 7 | QmeJCjr2fSHgcTC5D3hv9chH2rZeNGfeKWYo1nZUrQ5LNw | poi | REJECTED | -0.00765943 |
| 8 | QmdScNxwFfFFaru3GBhFzZAVfTHdusKt3dpqoDaj5qv1vL | poi | ACCEPTED | -0.00881390 |

Đây là tám hạng đầu theo khoảng cách tuyệt đối chuẩn hóa, không phải tám trường hợp có rủi ro cao nhất. Toàn bộ thứ hạng có trong THRESHOLD_PROXIMITY.csv. Không có winner gốc bằng đúng ngưỡng trong mẫu chính; dấu bằng và hòa đã được kiểm tra bằng fixture ở 3.3.1. Khoảng cách gần không đủ nếu nhãn không được nhận diện hoặc điều kiện hòa chưa đổi.

## Tập trung và quan hệ mô tả

| Chỉ tiêu sau đóng | n xác định | Q25 | Trung vị | Q75 |
| --- | --- | --- | --- | --- |
| participating_wallets | 1023 | 17.0000 | 38.0000 | 77.0000 |
| participating_vp | 1023 | 480654.3050 | 1306807.3542 | 3056425.0300 |
| gini | 1022 | 0.8416 | 0.8946 | 0.9319 |
| hhi | 1022 | 0.1827 | 0.3035 | 0.4950 |
| top1_share | 1022 | 0.3283 | 0.4693 | 0.6668 |
| top5_share | 1022 | 0.7758 | 0.9148 | 0.9862 |
| top10_share | 1022 | 0.9560 | 0.9915 | 0.9997 |

| Kịch bản | Trạng thái | Chỉ tiêu tập trung | n | Spearman mô tả |
| --- | --- | --- | --- | --- |
| Chuyển VP liên tục | EXACT_MINIMUM | hhi | 307 | 0.2539 |
| Chuyển VP liên tục | EXACT_MINIMUM | gini | 307 | 0.0492 |
| Chuyển VP liên tục | EXACT_MINIMUM | top1_share | 307 | 0.2534 |
| Chuyển VP liên tục | INFIMUM_ONLY | hhi | 301 | 0.1185 |
| Chuyển VP liên tục | INFIMUM_ONLY | gini | 301 | -0.0049 |
| Chuyển VP liên tục | INFIMUM_ONLY | top1_share | 301 | 0.1008 |
| Thêm VP đủ điều kiện | EXACT_MINIMUM | hhi | 849 | 0.3254 |
| Thêm VP đủ điều kiện | EXACT_MINIMUM | gini | 849 | -0.2385 |
| Thêm VP đủ điều kiện | EXACT_MINIMUM | top1_share | 849 | 0.2930 |
| Thêm VP đủ điều kiện | INFIMUM_ONLY | hhi | 167 | 0.3413 |
| Thêm VP đủ điều kiện | INFIMUM_ONLY | gini | 167 | -0.2005 |
| Thêm VP đủ điều kiện | INFIMUM_ONLY | top1_share | 167 | 0.3457 |
| Chuyển ví nguyên vẹn | EXACT_MINIMUM | hhi | 335 | 0.7406 |
| Chuyển ví nguyên vẹn | EXACT_MINIMUM | gini | 335 | 0.2245 |
| Chuyển ví nguyên vẹn | EXACT_MINIMUM | top1_share | 335 | 0.7468 |
| Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | hhi | 273 | -0.0394 |
| Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | gini | 273 | -0.0393 |
| Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | top1_share | 273 | -0.0768 |

Trong S1, tương quan HHI với m/V của nghiệm tối thiểu là khoảng 0,254 và của nhóm infimum khoảng 0,118. Trong 335 nghiệm S3 đã chứng minh, tương quan khoảng 0,741. Các dấu dương không chứng minh tập trung làm hệ thống an toàn hơn: trọng số lớn vừa tăng ảnh hưởng của một phiếu, vừa có thể khiến mức VP phải chuyển nguyên vẹn lớn hơn. Nhóm S3 chỉ có cận trên có quan hệ khác và còn chịu giới hạn tìm kiếm. Không gộp thành hệ số tối ưu chung.

CONCENTRATION_ASSOCIATIONS.csv giữ thêm phân tách theo từng loại và thời kỳ. Không có kiểm định độc lập quan sát hoặc suy luận nhân quả. Quan hệ có thể chịu tác động của loại, quy tắc, outcome gốc, việc quan sát lặp ví và lựa chọn nhóm chứng minh được.

## Phụ lục phân vị theo trạng thái

| Nhóm | Giá trị | Kịch bản | Trạng thái | n | Q25 VP | Trung vị VP | Q75 VP | Trung vị m/V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| proposal_type | ban_name | Chuyển VP liên tục | EXACT_MINIMUM | 15 | 483544.52 | 499978.26 | 500000.00 | 0.6094 |
| proposal_type | ban_name | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 24 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | ban_name | Chuyển VP liên tục | INFIMUM_ONLY | 23 | 415873.89 | 869610.82 | 969351.58 | 0.4999 |
| proposal_type | ban_name | Thêm VP đủ điều kiện | EXACT_MINIMUM | 34 | 472676.38 | 499848.28 | 624627.89 | 1.0806 |
| proposal_type | ban_name | Thêm VP đủ điều kiện | INFIMUM_ONLY | 28 | 729392.20 | 1579547.47 | 1923407.56 | 0.9999 |
| proposal_type | ban_name | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 31 | 514826.98 | 790100.00 | 1377707.79 | 0.7247 |
| proposal_type | ban_name | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 7 | 332132.23 | 489244.28 | 989639.38 | 0.3743 |
| proposal_type | ban_name | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 24 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | catalyst | Chuyển VP liên tục | EXACT_MINIMUM | 1 | 1025888.53 | 1025888.53 | 1025888.53 | 0.5000 |
| proposal_type | catalyst | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 1 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | catalyst | Thêm VP đủ điều kiện | EXACT_MINIMUM | 2 | 850157.96 | 1250697.66 | 1651237.36 | 1.4082 |
| proposal_type | catalyst | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 1 | 2026000.00 | 2026000.00 | 2026000.00 | 0.9874 |
| proposal_type | catalyst | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 1 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | governance | Chuyển VP liên tục | EXACT_MINIMUM | 5 | 3422176.43 | 3969936.14 | 6339810.40 | 0.4993 |
| proposal_type | governance | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 9 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | governance | Chuyển VP liên tục | INFIMUM_ONLY | 30 | 1478290.71 | 3450296.14 | 4628885.86 | 0.2750 |
| proposal_type | governance | Thêm VP đủ điều kiện | EXACT_MINIMUM | 39 | 4268753.86 | 6844352.87 | 9762267.39 | 0.9986 |
| proposal_type | governance | Thêm VP đủ điều kiện | INFIMUM_ONLY | 5 | 9050582.70 | 9443678.07 | 9781974.80 | 0.6189 |
| proposal_type | governance | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 13 | 2000000.00 | 4174279.04 | 4945360.65 | 0.2827 |
| proposal_type | governance | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 22 | 1523410.90 | 2723294.97 | 4599548.81 | 0.3096 |
| proposal_type | governance | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 9 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | grant | Chuyển VP liên tục | EXACT_MINIMUM | 119 | 924482.64 | 1789175.24 | 2509110.01 | 0.4816 |
| proposal_type | grant | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 205 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | grant | Chuyển VP liên tục | INFIMUM_ONLY | 127 | 359035.50 | 993168.08 | 2705434.04 | 0.2968 |
| proposal_type | grant | Thêm VP đủ điều kiện | EXACT_MINIMUM | 372 | 999687.14 | 1966590.58 | 5131700.11 | 1.0000 |
| proposal_type | grant | Thêm VP đủ điều kiện | INFEASIBLE_IN_DEFINED_RELAXATION | 4 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | grant | Thêm VP đủ điều kiện | INFIMUM_ONLY | 75 | 1850792.99 | 3021063.13 | 6120643.26 | 0.9060 |
| proposal_type | grant | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 109 | 912848.26 | 1999530.48 | 4002000.00 | 0.5620 |
| proposal_type | grant | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 137 | 605607.27 | 1209305.84 | 2395296.90 | 0.3424 |
| proposal_type | grant | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 205 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | linked_wearables | Chuyển VP liên tục | EXACT_MINIMUM | 3 | 3051528.36 | 3230397.62 | 4382274.12 | 0.3605 |
| proposal_type | linked_wearables | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 49 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | linked_wearables | Chuyển VP liên tục | INFIMUM_ONLY | 21 | 238127.29 | 1147461.84 | 1545610.52 | 0.1809 |
| proposal_type | linked_wearables | Thêm VP đủ điều kiện | EXACT_MINIMUM | 70 | 3578588.19 | 3993737.52 | 3999961.55 | 2.1130 |
| proposal_type | linked_wearables | Thêm VP đủ điều kiện | INFEASIBLE_IN_DEFINED_RELAXATION | 2 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | linked_wearables | Thêm VP đủ điều kiện | INFIMUM_ONLY | 1 | 476254.58 | 476254.58 | 476254.58 | 0.0491 |
| proposal_type | linked_wearables | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 12 | 3290119.88 | 4002000.00 | 4101245.08 | 0.6301 |
| proposal_type | linked_wearables | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 12 | 660334.76 | 1491543.02 | 2527111.54 | 0.2627 |
| proposal_type | linked_wearables | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 49 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | poi | Chuyển VP liên tục | EXACT_MINIMUM | 164 | 338896.87 | 613483.16 | 1025834.94 | 0.5000 |
| proposal_type | poi | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 127 | không xác định | không xác định | không xác định | không xác định |
| proposal_type | poi | Chuyển VP liên tục | INFIMUM_ONLY | 100 | 75503.71 | 190863.81 | 372745.76 | 0.3229 |
| proposal_type | poi | Thêm VP đủ điều kiện | EXACT_MINIMUM | 333 | 453881.97 | 500000.00 | 1208901.12 | 1.0000 |
| proposal_type | poi | Thêm VP đủ điều kiện | INFIMUM_ONLY | 58 | 226591.89 | 719848.17 | 1081141.74 | 0.8972 |
| proposal_type | poi | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 169 | 143843.97 | 499499.74 | 982600.00 | 0.5077 |
| proposal_type | poi | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 95 | 306095.18 | 621265.21 | 1033452.63 | 0.4962 |
| proposal_type | poi | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 127 | không xác định | không xác định | không xác định | không xác định |
| phase | development | Chuyển VP liên tục | EXACT_MINIMUM | 72 | 354603.36 | 737179.71 | 1291473.22 | 0.5000 |
| phase | development | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 128 | không xác định | không xác định | không xác định | không xác định |
| phase | development | Chuyển VP liên tục | INFIMUM_ONLY | 57 | 64934.13 | 142217.59 | 320081.21 | 0.3166 |
| phase | development | Thêm VP đủ điều kiện | EXACT_MINIMUM | 232 | 487673.72 | 869376.71 | 1016121.82 | 1.0000 |
| phase | development | Thêm VP đủ điều kiện | INFIMUM_ONLY | 25 | 97556.23 | 218577.71 | 437798.06 | 0.8016 |
| phase | development | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 95 | 145134.95 | 477844.75 | 1812053.00 | 0.5925 |
| phase | development | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 34 | 98649.46 | 309578.32 | 887889.64 | 0.3236 |
| phase | development | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 128 | không xác định | không xác định | không xác định | không xác định |
| phase | final_historical | Chuyển VP liên tục | EXACT_MINIMUM | 35 | 1272492.34 | 2173434.23 | 3448625.79 | 0.4955 |
| phase | final_historical | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 21 | không xác định | không xác định | không xác định | không xác định |
| phase | final_historical | Chuyển VP liên tục | INFIMUM_ONLY | 58 | 1067471.00 | 2249657.12 | 3342260.28 | 0.3134 |
| phase | final_historical | Thêm VP đủ điều kiện | EXACT_MINIMUM | 68 | 2516853.64 | 4089278.66 | 7510642.87 | 0.9891 |
| phase | final_historical | Thêm VP đủ điều kiện | INFEASIBLE_IN_DEFINED_RELAXATION | 6 | không xác định | không xác định | không xác định | không xác định |
| phase | final_historical | Thêm VP đủ điều kiện | INFIMUM_ONLY | 40 | 3147178.43 | 5818406.97 | 6717491.52 | 0.7946 |
| phase | final_historical | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 43 | 2972194.07 | 4002000.00 | 4002000.00 | 0.5573 |
| phase | final_historical | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 50 | 1110518.54 | 2144067.07 | 3206427.69 | 0.4011 |
| phase | final_historical | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 21 | không xác định | không xác định | không xác định | không xác định |
| phase | validation | Chuyển VP liên tục | EXACT_MINIMUM | 200 | 499913.61 | 753313.62 | 1407526.05 | 0.5000 |
| phase | validation | Chuyển VP liên tục | INFEASIBLE_IN_DEFINED_RELAXATION | 266 | không xác định | không xác định | không xác định | không xác định |
| phase | validation | Chuyển VP liên tục | INFIMUM_ONLY | 186 | 217288.52 | 646908.86 | 1162637.45 | 0.2955 |
| phase | validation | Thêm VP đủ điều kiện | EXACT_MINIMUM | 550 | 554132.13 | 1604491.97 | 3994500.16 | 1.0000 |
| phase | validation | Thêm VP đủ điều kiện | INFIMUM_ONLY | 102 | 920039.60 | 1577073.60 | 2138465.68 | 0.9945 |
| phase | validation | Chuyển ví nguyên vẹn | EXACT_MINIMUM | 197 | 349763.28 | 809948.47 | 1377707.79 | 0.5234 |
| phase | validation | Chuyển ví nguyên vẹn | FEASIBLE_UPPER_BOUND | 189 | 503778.68 | 905246.90 | 1652326.07 | 0.3814 |
| phase | validation | Chuyển ví nguyên vẹn | INFEASIBLE_IN_DEFINED_WALLET_MODEL | 266 | không xác định | không xác định | không xác định | không xác định |

Các giá trị VP trong phụ lục làm tròn hai chữ số để đọc; tệp GROUP_METRICS.csv lưu độ chính xác cao hơn cùng cỡ mẫu và mẫu số. Nghiệm cận trên luôn được ghi FEASIBLE_UPPER_BOUND. Không xác định không được thay bằng 0.
