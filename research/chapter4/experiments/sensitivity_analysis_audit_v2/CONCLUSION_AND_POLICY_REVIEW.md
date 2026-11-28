# Rà soát kết luận và hàm ý thiết kế

| Nhận định cần sửa | Cách diễn đạt có bằng chứng |
|---|---|
| TW miễn nhiễm hoàn toàn mọi Sybil | Tổng trọng số TW bất biến khi chia một nguồn VP cố định thành các ví cùng lựa chọn. Điều này không loại trừ hối lộ, mua quyền biểu quyết hay thay đổi nguồn lực. |
| QV hoàn toàn bất lực nếu không định danh | Quy tắc căn bậc hai theo ví có thể làm tổng điểm tăng khi chia VP: chia đều k ví làm điểm tăng theo √k. Hiệu quả thực nghiệm còn phụ thuộc khả thi, ngân sách, phân bố và hành vi. |
| Trần thấp chắc chắn làm DAO kém an toàn | Trong quần thể và lưới này, trần thấp có nhiều ca policy success hơn. Capping cũng giảm trọng số ví lớn ở phía đối kháng và có thể đổi baseline; chưa chứng minh quan hệ phổ quát hay nhận dạng ví trung thực. |
| Không SPLIT thì QV/CAP an toàn tương đương TW | Số ca 16/17/17 trên 452 cơ hội OTHER không đủ chứng minh tương đương. Khoảng chênh lệch ghép cặp bao gồm cả hai dấu. |
| VE có ưu thế tuyệt đối | Kết quả phụ thuộc trạng thái khóa tại snapshot; loại một kế hoạch khỏi tập khả thi không phải tấn công đã thử và thất bại. |
| Đảo chiều chắc chắn ở 2,91%, CI hẹp | Chỉ là nghiệm điểm của đường hỗn hợp; 24,35% bootstrap có nghiệm ngoài miền. |
| PoH/SBT là điều kiện bắt buộc duy nhất | Gộp danh tính, chống chia nguồn, hạn chế quyền/chi phí và luật thời gian là các hướng thiết kế cần kiểm chứng; thí nghiệm chưa so sánh triển khai PoH/SBT. |
| Snapshot delay hoặc che phiếu chắc chắn vô hiệu hóa người biết kế hoạch | Không suy ra được: người nắm kế hoạch ngoại sinh có thể biết trước công bố; cần mô hình riêng về quyền thông tin, thời gian và thực thi. |

Đối với capping theo ví, tổng trần khả dụng có thể tăng từ min(W,C) lên min(W,kC) khi chia k ví. Đây là cơ chế giải thích khả năng suy yếu, không bảo đảm tấn công thành công. Các hàm ý chỉ là giả thuyết thiết kế cần đánh giá thêm về tính khả thi, chi phí tham gia và quy trình thực tế. Không đưa khuyến cáo tuyệt đối cho Decentraland từ mô phỏng Cấp A. Không triển khai mục 4.5 trong đợt này.
