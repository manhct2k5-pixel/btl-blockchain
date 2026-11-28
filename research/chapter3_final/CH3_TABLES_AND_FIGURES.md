# Bảng và hình của Chương 3

Giữ sáu bảng trong bản chính. Số lượng này theo nhu cầu lập luận, không theo giới hạn độ dài. Không chèn hàng nghìn dòng CSV. Tất cả tỷ lệ đều có mẫu số, đơn vị và trạng thái nghiệm.

## Bảng 3.1. Phạm vi kết luận về vay chớp nhoáng

Đặt tại 3.2.2. Bốn hàng: số dư tạm ERC20/ERC721 đã khôi phục; quyền/entity còn lại; multichain; vay giữ qua snapshot. Bảng định tính, không có đơn vị tiền hoặc số vụ. Nguồn: FEASIBILITY 3.2.2, SOURCE_MANIFEST và mã scoring/SDK đã lưu. Hàng đầu chỉ kết luận Delta VP=0 khi đọc đúng trạng thái chốt; ba hàng còn lại giữ khoảng trống chứng cứ.

## Bảng 3.2. Phạm vi dữ liệu

| Mẫu | Đề xuất | Phiếu | Phạm vi đối chiếu |
| --- | ---: | ---: | --- |
| Toàn bộ | 2.852 | 177.729 | Khớp tổng Snapshot trong dung sai |
| A final | 2.850 | Không dùng tổng phiếu toàn bộ như số phiếu final | Hai đề xuất còn 18 phiếu pending |
| B | 1.667 | 101.268 | 1.276 khớp; 391 không khớp |
| B binding | 1.023 | 63.662 | 1.016 khớp; bảy không khớp |
| C | 1.006 | 60.804 | 5.921 ví; chọn có điều kiện |

Nguồn: BASELINE_VALIDATION và các file votes_recovered; 3.3.1 RESULTS, 3.3.2 RESULTS. Đặt tại đầu 3.3.1 để người đọc hiểu mẫu trước khi đọc tỷ lệ. 6.004 ví thuộc B binding, khác 5.921 của C. Không cộng các tập.

## Bảng 3.3. Trạng thái nghiệm

| Kịch bản | Tối thiểu | Infimum không đạt | Cận trên | Không khả thi |
| --- | ---: | ---: | ---: | ---: |
| S1 | 307 | 301 | 0 | 415 |
| S2 | 850 | 167 | 0 | 6 |
| S3 | 335 | 0 | 273 | 415 |

Đơn vị: đề xuất, mỗi hàng n=1.023. Nguồn: CH3_3_3_1_VP_MARGIN_RESULTS.csv, group theo scenario và status khi primary_binding_B=True. Các số 0 trong bảng là đếm không có trường hợp, không phải ngưỡng VP bằng 0.

## Bảng 3.4. Phân vị VP

| Nhóm | n | Q25 | Trung vị | Q75 |
| --- | ---: | ---: | ---: | ---: |
| S1 tối thiểu | 307 | 499.271,72 | 850.012,00 | 1.837.905,67 |
| S1 infimum | 301 | 178.043,29 | 620.911,98 | 1.486.942,20 |
| S2 tối thiểu | 850 | 500.000,00 | 1.211.308,38 | 3.796.507,42 |
| S2 infimum | 167 | 769.794,04 | 1.704.317,75 | 3.142.881,92 |
| S3 tối thiểu | 335 | 336.304,82 | 860.731,80 | 2.026.000,00 |
| S3 cận trên | 273 | 451.949,19 | 993.168,09 | 1.895.615,95 |

Đơn vị: VP; nguồn SUMMARY.json của 3.3.1. Nội suy tuyến tính tại (n−1)p. Số hiển thị hai chữ số thập phân; không dùng làm điểm biên. Không nối sáu nhóm thành một phân bố nghiệm tối ưu.

## Bảng 3.5. Điều kiện tới hạn

| Điều kiện | Số đề xuất |
| --- | ---: |
| S1 hữu hạn | 608 |
| S1 vướng V<Theta | 410 |
| S1 vướng khác, đều DEFAULT | 5 |
| S2 hữu hạn, nguồn cung chưa xác minh | 1.017 |
| Có một phiếu nguyên vẹn đủ đổi outcome | 377 |

Đặt ở 3.3.2. Nguồn: các cột s1_total_floor_obstruction, s1_other_obstruction, s2_finite_supply_unknown và single_wallet_switch_exists của RESULTS 3.3.2. Nhóm có giao nhau. Nên giải thích thêm cả 410 vướng tổng đều có S2 hữu hạn, không coi đó là bằng chứng nguồn cung có thật.

## Bảng 3.6. Loại và thời kỳ

| Nhóm | Mẫu số | S1 hữu hạn | Tỷ phần |
| --- | ---: | ---: | ---: |
| ban_name | 62 | 38 | 61,29% |
| catalyst | 2 | 1 | 50,00% |
| governance | 44 | 35 | 79,55% |
| grant | 451 | 246 | 54,55% |
| linked_wearables | 73 | 24 | 32,88% |
| poi | 391 | 264 | 67,52% |
| development | 257 | 129 | 50,19% |
| validation | 652 | 386 | 59,20% |
| final_historical | 114 | 93 | 81,58% |

Nguồn: RESULTS 3.3.2 và GROUP_METRICS. Hai cách chia mẫu riêng, mỗi cách có tổng 1.023. Thời kỳ theo thời điểm đóng đã chốt trong Baseline; không gán quan hệ nhân quả từ thay đổi tỷ phần.

## Hình tùy chọn và dữ liệu để dựng

Không tạo hình mới trong đợt biên tập này. Bảng và văn xuôi đã chứa kết quả chính. Nếu quy định của nhóm cần hình, có thể dùng:

| Đề xuất hình | Dữ liệu và trục | Quy tắc trình bày |
| --- | --- | --- |
| Đường bao năng lực S1/S2 | CAPACITY_CURVES.csv 3.3.2; trục x capacity_share_exact, y số reachable chia denominator_normalizable | Tách tại/ngay trên điểm biên, công bố số V=0, ghi S2 là nguồn cung nới lỏng; không gọi trục y là xác suất |
| Phân tán HHI và M/V | RESULTS 3.3.2; chỉ ANALYZED và mẫu số dương | Màu theo trạng thái nghiệm, tách S3 cận trên; không thêm đường nhân quả hoặc p-value |
| Phân bố khoảng cách ngưỡng | THRESHOLD_PROXIMITY và signed_gap_over_threshold | Giữ dấu; không biến tám hạng gần nhất thành nhãn rủi ro cao |

Hình chỉ đưa vào bản chính nếu bổ sung thông tin rõ hơn bảng. Nếu dựng, phải lưu dữ liệu nguồn đúng phiên bản và ghi số mẫu hợp lệ, các trường hợp loại do thiếu mẫu số, trạng thái cận và đơn vị. Các bảng toàn nhóm, toàn rule và chứng nhận theo hướng để phụ lục hoặc kho kết quả.
