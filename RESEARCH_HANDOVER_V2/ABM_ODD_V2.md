# Mô tả ODD của các ứng viên V2

Overview: mục tiêu dự báo turnout, VP, lựa chọn và tính quyết định của ví theo thời gian; không suy động cơ thao túng. M0-A lấy mẫu proposal như một khối thống kê. B/C có tác tử là ví đã quan sát trong 365 ngày, không coi ví là chủ tài sản đã nhận diện. Mỗi forecast nhận id/type/start/end/threshold và đặc trưng từ proposal đã đóng; không nhận VP/lựa chọn/turnout của proposal đang dự báo.

Design concepts: xác suất tham gia được làm trơn theo nhóm VP và tần suất, có sự khác biệt cá nhân và type; common sentiment lấy từ proposal quá khứ để giữ tương quan lựa chọn. M0-C thêm recency và dấu vết active-minus-expected từ kỳ mô phỏng đã đóng. Trạng thái các kỳ mở chồng nhau nằm trong hàng đợi theo end; chỉ end<start mới được công bố cho kỳ mới. Seed stream phụ thuộc seed/proposal/loại draw, không đọc outcome tương lai.

Details: B/C dùng VP quan sát gần nhất làm dự báo quyền ở snapshot mới. Đây là ước lượng thuộc tính của ví, không phải sổ quyền token hay mạng ủy quyền được khôi phục; số VP giữa các snapshot có thể đổi và ghép VP cũ của nhiều ví có thể không cùng tồn tại trên chuỗi. Dữ liệu không nhận diện chi phí, ngân sách, utility tiền hoặc danh tính chủ, nên không gán tham số tiền giả làm ước lượng thực tế. Chỉ bounds riêng khảo sát tỷ lệ quyền khóa và B/c giả định.

Mô hình có tương tác qua sentiment và phản hồi quá khứ, không có mạng xã hội hay thương lượng đã quan sát. Đánh giá hiện là prequential: lịch sử thực đã đóng cập nhật feature; không được gọi là mô phỏng tự do cả năm không quan sát dữ liệu. Các seed là lặp độc lập của dự báo, không là tương tác động giữa seed. Gate thực chứng chưa đạt nên không dùng các baseline này để xác nhận hiệu quả QC1 thực tế.
