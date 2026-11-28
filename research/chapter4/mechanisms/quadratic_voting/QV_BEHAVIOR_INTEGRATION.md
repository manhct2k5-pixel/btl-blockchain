# Kết nối hành vi ở mức đối chứng cơ học

QVMechanicalBehaviorSession kế thừa bộ kết nối Token-Weighted đã có. Hành vi, VP nguồn, quyền giả định, sở thích, epsilon, nguồn lực, tín hiệu, thời gian và seed đều giữ nguyên bundle của 4.1.2. Bộ tính QV phụ chỉ đọc phiếu đã được chấp nhận sau mỗi batch. Nó không ghi điểm QV vào môi trường raw VP và không cấp outcome hay tally mới cho tác tử.

Fixture có bốn tác tử tổng hợp, hai đề xuất, năm context, chín quyết định và một lần thay phiếu. Phiếu cuối đề xuất nhị phân gồm Yes 10 VP và No 3 VP; điểm tương ứng sqrt(10) và sqrt(3), nên ACCEPTED theo chính sách thử nghiệm. Đề xuất nhiều lựa chọn vẫn tính được điểm nhưng UNASSESSED_SEMANTICS. Không ép lựa chọn invalid vào Yes/No.

Mã kiểm kết quả hành vi gốc, toàn log, decision views và bản đóng băng 4.1.2 phải khớp. Tài khoản không đổi ngoài quy tắc dòng tiền cũ. Kiểm bảo toàn tổng nguồn VP chạy ở từng batch; thay phiếu di chuyển điểm thay vì tăng số phiếu hoặc tạo VP mới.

Đây là fixture hành vi giả định với **cùng niềm tin cố định**, đồng thời là kiểm kết nối cơ học sau hành động. Nó không tái hiện phản ứng chiến lược với QV. Trong mô hình hiện tại, preferences không tự trở thành niềm tin phụ thuộc cơ chế. strategic_response_modelled=False ở mọi dấu vết liên quan.

Biến thể một choice không cần hành động phân bổ mới trong đối chứng này. QV cổ điển hay Snapshot QV có phân bổ sẽ cần action vector, credit budget và quy tắc phần dư; không triển khai chúng ở đây. Không sửa lợi ích hoặc xác suất để tạo kết quả thuận lợi cho QV.

Đối với RQ2, phần này xác định giao diện trọng số cho mô hình động cơ, chưa kiểm động cơ hối lộ. Với RQ3, nó cung cấp mô-đun và invariant cho mô phỏng về sau, chưa có động lực tấn công quy mô lớn. Với RQ4, nó cho phép một đối chứng cơ học có giới hạn, chưa đo hiệu năng phòng thủ hay xác suất giảm thao túng.
