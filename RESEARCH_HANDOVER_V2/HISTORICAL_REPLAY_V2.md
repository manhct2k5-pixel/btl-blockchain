# Đối chứng QC1 trên lịch sử V2

Mẫu A chính=0; B bổ sung=133. Không đưa C vào kết luận mức 2. Replay gốc có 2,793 dòng, gồm 6 α cũ hợp với lưới 5%–100% bước 5%; tổng 21 α phân biệt vì thêm 1/3 chính xác.

Critical_Alpha giải nghiệm Σmin(VP_i/T,α)=1 theo từng đoạn tuyến tính với Fraction, thay vì tìm gần đúng bằng số thực. Đề xuất thất bại do đa số/ngưỡng có critical=null; T=0 là no-op ngưỡng, không mặc định pass khi hòa. Critical_Alpha_Removal còn giải nghiệm khi rút ví lớn nhất. Fine_Historical_1pct hiển thị 1% từ nghiệm chính xác; đây là phân tích khám phá tất định, không tạo quan sát hay seed xác nhận mới.

Historical_Tradeoff/Fine_Tradeoff báo cả giữ nguyên kết quả trên toàn proposal và tỷ lệ giữ các kết quả đã thông qua; mẫu số của hai chỉ tiêu khác nhau. Đề xuất đã thông qua không được gọi là bình thường hoặc có lợi ích xã hội đã xác minh. Phụ thuộc ví lớn, withdrawal và threshold_dependency là khả năng quyết định cơ học, không chứng minh ý đồ thao túng.

Pure_Vote_Status_Separation giữ cả mismatch, không loại để tăng accuracy. Thông qua phiếu, manual override, budget, trạng thái hành chính và enacted không là một sự kiện duy nhất. Receipt on-chain chưa xác minh. B không được gọi là Formal A Replay hoàn tất.


## Khác biệt làm tròn ngưỡng trong mã nguồn

Helper production hiện dùng Math.round(VP thắng) trước so ngưỡng; QC1 đề bài dùng tổng hữu tỷ không làm tròn. Registry đã bổ sung mô tả chính xác, giữ nguyên phân loại và mốc thời gian; bản registry/lock ban đầu được lưu riêng. Bản sửa ngữ nghĩa không dựa vào khớp nhãn. Kiểm tra trực tiếp: 0 khác biệt outcome trên 133 đề xuất B và 0 khác biệt trên 246,762 dự báo POI đã kiểm tra. Counterfactual rút ví và các biên tiềm năng được ghi trong ROUNDING_AUDIT.json. Nghiệm critical/QC1 vẫn là cơ chế exact theo đề bài, không được gọi là breakpoint của mã production đã làm tròn trong mọi trường hợp.

