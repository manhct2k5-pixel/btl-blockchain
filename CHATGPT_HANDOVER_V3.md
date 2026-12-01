# Bàn giao nghiên cứu V3

Đề tài: Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử (ABM).

1. **Cơ sở khoa học.** Tách dữ liệu thực chứng, phản thực tế cơ học, mô hình hành vi và lựa chọn chính sách dưới bất định. SCIENTIFIC_METHOD_JUSTIFICATION.md và LITERATURE_MATRIX.xlsx nêu phần kế thừa cùng giới hạn của từng nghiên cứu. V3 là kiến trúc tổng hợp của dự án.

2. **Phạm vi.** Hai mục tiêu là giảm tính quyết định của ví VP lớn và duy trì vận hành DAO. H3 được đổi trước thực nghiệm thành độ bền của H1/H2. Nhánh chia ví chỉ được lưu ở V1/V2, không tham gia nghiên cứu V3.

3. **Thay đổi mã và phương pháp.** V3 bổ sung phép tính hữu tỷ, nghiệm tới hạn, mô hình ví có điều kiện, kiểm định theo thời gian, đánh giá cải cách POI và bootstrap ghép cặp. V1/V2 không bị ghi đè. Protocol dở dang trước đây đã được lưu riêng trước khi khóa thiết kế mới.

4. **Dữ liệu và quy tắc.** Có 2856 đề xuất thô và 177802 phiếu; 1782 đề xuất nhị phân đủ điều kiện theo V2. Cấp A=0, cấp B=133. Chưa khôi phục phiếu năm 2020. Quy tắc cấp B không được nâng thành A chỉ vì tái dựng khớp kết quả. Toàn bộ 177802 phiếu thô có ánh xạ thành phần VP và đối chiếu tổng khớp trong dung sai; VP ủy quyền không cộng thêm lần nữa.

5. **ABM mới.** Ước lượng tham gia và lựa chọn theo lịch sử đã đóng, loại đề xuất, nhóm VP, tần suất và thời gian hoạt động gần nhất. Phản ứng với QC1 được phân tích như giả định theo hai chiều. CONDITIONAL_ABM_ODD.md mô tả đầy đủ quần thể, trạng thái, lịch cập nhật và thông tin tác tử quan sát.

6. **Kiểm định mô hình.** Đã chạy 80 chuỗi hiệu chỉnh và 200 chuỗi đánh giá. Có 0 cấu hình vượt toàn bộ gate. POI có 42 đề xuất trước và 58 sau cải cách, tương ứng 7 và 8 tháng có quan sát. Chưa đủ điều kiện ITS; kiểm định dự báo và ưu thế so với benchmark chưa đạt. Mô phỏng QC1 tiếp theo được phân loại là giả định.

7. **Toán học.** QC1 giữ đa số theo VP gốc: Yes>No. Điều kiện ngưỡng là sum(min(VP_i,alpha*T)) trên ví Yes >=T. Giảm alpha không thể biến thất bại thành thông qua khi giữ nguyên phiếu. Tuy nhiên pivotality không đơn điệu: có thể xuất hiện phụ thuộc mới, hoặc pivotality giảm chỉ do đề xuất bị chặn. HHI của VP gốc không đổi.

8. **Historical Replay.** Tái lập đúng 25/133 đề xuất có whale mang tính quyết định tại M0; tại alpha=1/3 là 28/133 và có 13 đề xuất từng thông qua bị chặn. Các ID, phiếu và chuyển trạng thái nằm trong HISTORICAL_REPLAY_V3.csv, PIVOTALITY_TRANSITIONS.csv và logs/P2.json.

9. **H1–H3.** H1 đo tính quyết định khi rút phiếu ví, không suy ra ý định thao túng. H2 về đề xuất bình thường chưa nhận diện vì thiếu nhãn đáng tin cậy; H3 chính sách vì thế cũng insufficient_evidence. Các bảng kiểm tra tỷ lệ thông qua toàn mẫu được ghi rõ là chỉ tiêu đại diện. Không có alpha trên lưới sáu giá trị đạt đồng thời hai tiêu chí đại diện trong mọi kịch bản đã định.

10. **Miền alpha.** Phân hoạch nghiệm chính xác cho toàn mẫu 133 đề xuất B không có miền đạt đồng thời R>=20% và mất thông qua toàn mẫu<=5 điểm phần trăm. Riêng 64 đề xuất POI có khoảng cơ học gần [0.50,0.985609), giảm pivotality 25%, mất thông qua 1.5625 điểm phần trăm. POI_PROXY_REGION.csv chứa phân số chính xác. Đây là kết quả khám phá trên chỉ tiêu đại diện.

11. **Bất định và độ bền.** Dùng 5000 bootstrap theo cụm tháng, Bonferroni cho 12 so sánh gộp và phân tích độ nhạy khối ba tháng. Toàn bộ 133 đề xuất nối nhau qua ví lặp lại, nên khoảng tin cậy còn giới hạn. Pilot yêu cầu 514 seed; protocol giới hạn 500. Đã công bố 189000 lượt tổng hợp ô kịch bản, mọi seed và sai số Monte Carlo. Không coi seed là quan sát DAO độc lập.

12. **Đóng góp.** Dự án làm rõ khoảng pivotality và hiện tượng đình trệ, khảo sát toàn miền alpha trên phiếu quan sát, đánh giá mô hình bằng nhiều mẫu hình và tách mức bằng chứng. Không tuyên bố các kết quả toán học là phát hiện mới trên thế giới.

13. **Giá trị ứng dụng.** Chế độ “Kết quả V3” trong app đọc trực tiếp các bảng kết quả, lọc alpha, loại đề xuất và ô kịch bản, hiển thị nguy cơ đình trệ, xuất cấu hình cùng kết quả. Có app_v3.py độc lập. Không giao dịch hoặc bỏ phiếu trên DAO.

14. **Hạn chế.** Thiếu cấp A, dữ liệu phiếu 2020, nhãn đề xuất bình thường, mô hình vượt gate và dữ liệu phản ứng với alpha. Quần thể ví quan sát chưa phải toàn bộ ví đủ quyền. Một số toàn văn chưa truy cập được; các PDF lưu cục bộ đã được phục hồi phần trích xuất. Excel được đối chiếu bảng dữ liệu và xem ảnh kiểm tra; chưa kiểm tra bằng ứng dụng Excel gốc. Xem LIMITATIONS.md.

15. **Kết luận được phép.** Hoàn thành bằng chứng toán học/kiểm thử L1 và phản thực tế bổ sung cấp B ở L2. Chưa đạt L3/L4. Kết luận chính sách vẫn là insufficient_evidence; không đưa ra alpha tối ưu cho DAO. Cải cách T không xác thực trực tiếp tác động của alpha.

16. **Nội dung đề nghị sửa trong Word.** Cập nhật tên đề tài, RQ và H3; loại nhánh ngoài phạm vi khỏi kết quả chính V3; mô tả QC1 đúng; thêm ODD, gate và khoảng tin cậy; thay khẳng định tối ưu bằng miền đại diện cùng giới hạn nhận diện. Giữ lịch sử V1/V2 ở phần lưu trữ. Không viết lại Word trong phiên này.

Gói bàn giao kèm mã, đầu vào, từng lượt mô phỏng, cấu hình, log, kiểm thử, 17 hình PNG 300 DPI/SVG với CSV nguồn, Excel và manifest SHA256. COMPLETION_STATUS_V3.json phân biệt việc chạy xong pipeline với mục tiêu khoa học chưa được chứng minh.
