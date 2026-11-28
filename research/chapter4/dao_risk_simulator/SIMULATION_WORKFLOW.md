# Quy trình sử dụng và thực thi

1. Khám phá dữ liệu tại Dữ liệu DAO nếu cần đối chiếu. Các bảng này chỉ đọc; ghi rõ lớp quan sát/tính lại/phản thực tế.
2. Chọn mẫu tổng hợp, seed và replicate. MAIN dùng VP, VE dùng MANA/lịch sử khóa riêng. Xem nguồn và mặc định giả định trước khi sửa.
3. Điều chỉnh tham số có đơn vị/miền. Với SPLIT, quyết định có cấp grant hay khai báo block rule; nhãn condition đơn độc không đủ. Nếu muốn phân bổ tổng quát, chọn đúng nhánh chưa triển khai để nhận NOT_READY.
4. Kiểm tra request JSON/lịch sự kiện. Snapshot dịch lịch tương đối theo mặc định; chọn lịch tuyệt đối thì tự khai báo nhất quán. Input sai không tạo kết quả dự phòng.
5. Bấm Thực thi kịch bản. Service kiểm schema/quyền/nguồn và gọi model; không chạy khi chỉ kéo thanh điều chỉnh. Xem eligible, attempted, state/reason và hai outcomes, không gọi không hành động là thất bại.
6. Sang So sánh cơ chế để giữ một world cho TW/QV/CAP hoặc nhóm VE riêng. Batch phải bấm chạy riêng, giới hạn30world, hiển thị tiến trình thật. World ghép cặp mới là đơn vị so sánh, không phải từng hàng cơ chế độc lập.
7. Độ nhạy Type A tái trọng số4.4; Type B chạy lại2–8 giá trị rõ ràng. Không gộp ô tham số hoặc nội suy điểm chưa chạy. Xem bất định2,9056% như hồ sơ4.4 V2.
8. Xuất scenario.json, world_results.csv, summary.csv, manifest.json, report.md và chart.svg. Nhập lại scenario JSON, bấm thực thi; so đầu ra khoa học/hash với lần trước, không đòi timing giống byte.

Đổi request hoặc phiên bản mã làm kết quả phiên cũ không còn phù hợp. Không có cache mô phỏng, xử lý nền hoặc tự động chạy1.000world. Nếu module không có nguồn quyền/tài sản hoặc hợp đồng cần thiết, hiển thị nguyên nhân và trạng thái chưa sẵn sàng.
