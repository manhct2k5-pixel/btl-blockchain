# Miền α và tối ưu hóa có ràng buộc

Quy tắc đã cố định: chỉ xét ứng viên đáp ứng benefit≥20%, normal pass loss≤.05, defense retention≥.8 và tăng đình trệ normal≤.05 bằng so sánh ghép cặp/CI phù hợp; nếu nhiều ứng viên chọn α lớn nhất, rồi ưu tiên normal pass và worst-case manipulation. Không chọn mô hình theo miền α đẹp.

Chưa có mô hình hành vi vượt toàn gate, nên Robust_Optimal_Alpha ghi best_alpha_real_DAO=null và insufficient_evidence cho từng type. Các điểm Historical_Proxy_Regions chỉ là giao của giảm wallet withdrawal và giữ ≥95% kết quả từng thông qua; không được dùng thay các ràng buộc trên proposal bình thường hoặc thao túng.

Pareto hiển thị trade-off lịch sử; nó không nhận diện phúc lợi hoặc chủ sở hữu. Robust_Conditions chỉ ra hiệu quả phòng vệ phụ thuộc khóa quyền, số ví và tỷ số ngân sách/chi phí; khi mở uncertainty set đến chia ví không giới hạn, các kịch bản có thể làm phòng vệ mất hết. Thu hẹp uncertainty set bằng nhận diện chủ/quyền không chuyển được có thể tạo điều kiện khả thi, nhưng chưa có dữ liệu để chọn assumption như thực tế.

Phân biệt “không đáp ứng” trong kịch bản xác định với “chưa đủ bằng chứng” cho DAO thật. Không công bố α chung, α tối ưu toàn cục hoặc khoảng liên tục đã được xác nhận từ lưới hữu hạn. Nghiệm critical chính xác là tính chất counterfactual từng proposal, không là nghiệm tối ưu chính sách.

