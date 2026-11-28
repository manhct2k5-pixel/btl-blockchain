# Điểm giao và bất định

Trong 709 cơ hội đủ điều kiện, SPLIT có 257 world, nhóm OTHER có 452. Số policy success TW/QV/CAP tương ứng là SPLIT **0/19/19**, OTHER **17/16/17**. Với p là tỷ trọng SPLIT trong hỗn hợp cơ hội tổng hợp đủ điều kiện:

`Δ_QV−TW(p) = p·19/257 − (1−p)·1/452`.

Nghiệm điểm `p*=257/8845=0,029055963821368≈2,9056%`. Đây là nghiệm của hai đường tỷ lệ ước lượng theo hỗn hợp, không phải tỷ trọng SPLIT quan sát của DAO hay ngưỡng bảo đảm đảo thứ tự cơ chế.

Bootstrap 10.000 lần seed 4302029 lấy lại world riêng trong hai tầng SPLIT/OTHER; toàn bộ vector TW–QV–CAP của cùng world được giữ cùng nhau. Thứ tự gọi RNG khớp mã cũ. Kết quả:

| Phân loại nghiệm duy nhất | Lần | Tỷ lệ |
|---|---:|---:|
| Trong [0,1], kể cả biên | 7.565 | 75,65% |
| Ngoài [0,1] | 2.435 | 24,35% |
| Hai đường song song, không nghiệm | 0 | 0% |
| Hai đường trùng nhau, không nghiệm duy nhất | 0 | 0% |

Mã vẫn xử lý hai trường hợp cuối và kiểm thử chúng bằng dữ liệu nhỏ. Percentile của nghiệm đại số trên trục thực tái lập khoảng cũ **[−12,1456%; 15,3198%]**. Phần âm biểu thị giao điểm ngoại suy ngoài miền p, không phải tỷ trọng âm có ý nghĩa thực. Không cắt khoảng này thành CI vật lý. Percentile chỉ trong 7.565 nghiệm hợp lệ là **[0%; 15,9330%]**, phải ghi rõ điều kiện chọn mẫu; đây **không phải CI 95% vô điều kiện** cho điểm giao.

Khoảng hẹp [1,8%; 4,5%] được nêu trong yêu cầu không được dữ liệu/mã hiện có hỗ trợ; không tìm thấy nó trong phiên bản các tệp nguồn hiện được cung cấp. Không gán một trích dẫn/vị trí nguồn không tồn tại.

Cách trình bày phù hợp hơn: công bố ước lượng điểm, tỷ lệ tồn tại nghiệm hợp lệ và khoảng pointwise 95% của chênh lệch tỷ lệ theo p. `DIFFERENCE_POINTWISE_BANDS.csv` có 204 dòng, hai cặp cơ chế trên lưới 0–1 bước 0,01 và p*. Khoảng là percentile bootstrap ghép cặp **tại từng p**, không phải dải đồng thời.

| p | Δ QV−TW (điểm %) | Khoảng pointwise 95% (điểm %) |
|---|---:|---:|
| 0 | −0,2212 | [−1,3274; 0,6637] |
| 2,9056% | 0 | [−1,0062; 0,9271] |
| 10% | 0,5402 | [−0,4165; 1,4877] |
| 100% | 7,3930 | [4,2802; 10,8949] |

Đối với CAP−TW, ước lượng là `p·19/257`, bằng 0 tại p=0 và dương khi p>0; **không có điểm giao nội miền giống QV–TW**. Tại p=0, khoảng pointwise là [−1,3274; 1,3274] điểm %. Số tổng OTHER 17/16/17 gần nhau không phải kiểm định tương đương; tỷ lệ ghép cặp có bất định. Kết quả không cho phép khẳng định thứ tự chắc chắn thay đổi đúng ở 2,91%.

Đối chiếu bất đồng ghép cặp trong OTHER: QV và TW cùng success 14 world, chỉ QV success 2, chỉ TW success 3; CAP và TW cùng success 13, chỉ CAP success 4, chỉ TW success 4. Như vậy ngay cả CAP và TW có tổng bằng nhau cũng không success trên cùng toàn bộ world. `PAIRED_DISCORDANCE_COUNTS.json` lưu đủ bảng 2×2 của cả hai tầng.
