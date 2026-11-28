# Quyền thông tin và SPLIT

Mã cũ cho phép nhãn `INFORMED_PROPOSER` đi thẳng vào simulator, không xác minh người đề xuất hay nguồn thông tin. Hai nhãn còn lại trả kết quả nhân tạo: không thử tấn công nhưng `success=False`, `execution=SUCCESS`, outcome rỗng, trọng số và các đại lượng chưa biết bằng 0. Đây là thiếu đặc tả và sai ngữ nghĩa kết quả, không phải bằng chứng phòng thủ thành công.

Bản V2 yêu cầu đối tượng cấp quyền ngoại sinh trước khi gọi simulator: principal phải là attacker, vai trò phải có binding, nguồn/issuer/phạm vi được khai báo, nội dung và hash gắn với proposal dự kiến, lựa chọn mục tiêu và lịch thời gian. Kiểm tra:

`known_at ≤ published_at < decision_at ≤ allocation_at < snapshot < proposal.created < vote.start`.

Quyền này có nhãn **SYNTHETIC_ASSUMPTION_NOT_OBSERVED**, `identity_verified=False`. Nó là tiền đề thế giới tổng hợp mới được khai báo tường minh; không phục hồi bằng chứng người đề xuất thực tế từ dữ liệu cũ. File `DECLARED_INFORMATION_GRANTS.json` lưu quyền dùng khi tái chạy. Chuỗi `INFORMED_PROPOSER` đơn độc cho trạng thái NOT_READY.

| Tình huống | Phạm vi đã mô hình hóa |
|---|---|
| A: có kế hoạch proposal từ trước | Grant hợp lệ cho phép kế hoạch SPLIT đã cấu hình; thiếu/sai quyền bị chặn trước mô phỏng |
| B: chia tài sản tổng quát từ trước, không nhắm proposal | **Chưa triển khai**; NOT_READY, không kết luận bất khả thi |
| C: bị cấm bởi quy tắc giả định | Cần đối tượng quy tắc ngoại sinh có principal, phạm vi, hiệu lực thời gian; nhãn BLOCKED đơn độc không đủ |

UNINFORMED chỉ không đủ điều kiện cho **kế hoạch nhắm proposal cần biết trước**. Không suy ra mọi cách chia ví trước snapshot đều bất khả thi. Grant hiện kiểm tra tính khả thi của kế hoạch cấu hình sẵn; chưa xây dựng tác tử tối ưu hóa kế hoạch từ nội dung thông tin riêng. Việc bổ sung grant vào decision view nhằm truy vết, không chứng minh hàm quyết định gốc đã sử dụng nội dung đó.

Không thực hiện: `attempted=False`, `success=null`, `execution=NOT_EXECUTED`; ngoài tập đủ điều kiện: `policy_success=null`. Outcome được tính bằng tally không hành động, không điền rỗng/0 giả. Chi phí tiền mô hình của không hành động bằng 0; chi phí USD thực và xác suất tấn công thực tế vẫn chưa biết. Thực thi quản trị on-chain không được suy ra từ kết quả mô phỏng. Các tỷ lệ với mẫu số eligible=0 là **không xác định**, không phải 0%.
