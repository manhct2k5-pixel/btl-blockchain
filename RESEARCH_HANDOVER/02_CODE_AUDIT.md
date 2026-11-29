# Kiểm toán mã và nghiên cứu trước

Phạm vi kiểm tra trực tiếp: baseline/engine.py và catalog, hồ sơ BASELINE_SUMMARY; CappingWeightPolicy và các giao diện TW/QV; bộ sinh MAIN, chỉ tiêu attack/MAIN, thông tin sensitivity audit v2; utility/budget Chương 3; service/UI và công cụ vận hành; mạng và sổ VP QC2. `tables/Repository_Inventory.csv` kiểm kê checksum toàn cây nghiên cứu và AST mã Python; kiểm kê không đồng nghĩa đọc thủ công từng dòng của mọi ZIP.

Kế thừa: công thức utility kỳ vọng và so sánh hành động khả thi; phân biệt chủ nguồn/ví; kiểm VP bằng cộng tổng phiếu cuối rồi đối chiếu điểm; khóa thời điểm snapshot; tách thông tin bộ đánh giá; bộ kiểm thử độc lập; số hữu tỷ; seed stream và cluster pairing. Mô hình QC1 mới là mô hình rút gọn tách biệt, không tuyên bố là chạy lại nguyên trạng MAIN cũ.

Phát hiện: (1) CAP cũ cắt trọng số toàn bộ phiếu, không thực thi QC1; bổ sung hàm thuần riêng. (2) So sánh TW/QV/CAP cũ không có ngưỡng không đáp ứng bài toán QC1; giữ nguyên và ghi khác estimand. (3) 1.006 mẫu khớp trong level C không được dùng thay tập trước-kết-quả để chứng minh accuracy; nghiên cứu mới không lọc theo kết quả khớp. (4) Catalog cũ dừng 04/2023; bổ sung lịch sử mã mới nhưng không coi ngày commit là ngày triển khai. (5) Lịch sử ngân sách grant, manual override, helper/default choices và triển khai thiếu nên formal E1 bằng 0. (6) Dữ liệu retained không phục hồi tất cả lần thay phiếu; không cộng chồng bộ cũ/mới.

Lỗi phát triển mới đã tìm và sửa trước MAIN: ngân sách nguyên gây lỗi numpy khi trừ phí thập phân; nay ép float và kiểm thử ngân sách 0. Bổ sung null cho p-value khi baseline dominance bằng 0, checkpoint gắn hash core, và kiểm tra phiên bản cấu hình. Lần kiểm thử phát triển đầu có 1 lỗi/20; đây không phải lượt mô phỏng MAIN thất bại. Log kiểm thử cuối trong tests/.

Không thấy BTL Blockchain(1).docx. Bản đã đọc là artifacts/submission/Bao_cao_BTL_Decentraland_DAO.docx, bản rút gọn về TW/QV/CAP, không có chương QC1 đầy đủ để xác nhận câu chữ cũ. Bản trích text được lưu. Không sửa báo cáo cũ.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
