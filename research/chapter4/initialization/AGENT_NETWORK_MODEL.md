# Mô hình tác tử và mạng quan hệ

## 1. Đơn vị và quần thể

Agent dùng địa chỉ ví chữ thường, không phải danh tính cá nhân. Cùng ví chỉ có một thực thể toàn cục; VP/choice phụ thuộc Snapshot ID. B binding xác minh lại có 6.004 ví, 1.023 đề xuất, 63.662 phiếu, gồm 17 đề xuất ngoài C. C có 5.921 ví, 1.006 đề xuất, 60.804 phiếu; không đại diện toàn B.

A lưu registry đầy đủ sau khi đọc dữ liệu để tái dựng hồi cứu. Agent không nhận danh sách này như thông tin trước quyết định. B dùng tập địa chỉ như quần thể kịch bản cố định mang nhãn ASSUMED_FIXED_ARCHIVE_WALLET_POOL. Không kết luận mọi ví đủ điều kiện cho mọi đề xuất; không nhập lịch ví sẽ tham gia đề xuất nào.

Không tạo tác tử tổng hợp mới trong bàn giao mặc định. Bổ sung chúng cần hợp đồng mở rộng và nhãn giả định, chưa được hiệu chỉnh từ eligible nonvoters.

## 2. Ba lớp quan hệ

| Lớp | Cấu trúc | Chứng cứ và cách dùng |
| --- | --- | --- |
| Ví–đề xuất | 63.662 cạnh quan sát hồi cứu, mỗi cặp duy nhất | Có vote_id, timestamp, source_raw_file; evaluation_archive không phải eligible graph |
| Delegation | Không nhập cạnh lịch sử | Bỏ 1.451 quan sát hiện tại khỏi mạng 2021–2023; chưa có cạnh đủ thời gian hiệu lực |
| Ảnh hưởng/phối hợp | Không dựng cạnh | Chưa có mạng xã hội đáng tin; cùng choice không suy liên minh |

Không nhập cạnh đủ chuẩn không chứng minh thực tế không có quan hệ. Component delegation vẫn giữ trong điểm phiếu; không biến thành cạnh giữa ví khi thiếu nguồn.

Ban đầu chưa có cạnh tham gia hoạt động. Sau replay A, mỗi trạng thái cặp có phiếu là một cạnh đã kích hoạt. B không nạp cạnh tương lai; mọi agent có thể được truy vấn trong proposal nhưng quyền/VP chưa biết nếu chưa có khai báo.

## 3. Mạng tối thiểu

Không dùng mạng xã hội tường minh. Các tác tử tác động cùng môi trường tổng hợp phiếu. Đây là quyết định thiết kế tối thiểu, không phải khẳng định ngoài thực tế không có mạng xã hội.

~~~mermaid
flowchart LR
  A[Ví trong registry] --> V[Giao diện thông tin riêng]
  V --> E[Môi trường biểu quyết]
  R[Tài khoản theo principal] --> A
  H[Phiếu hồi cứu] -. chỉ bộ kiểm .-> E
  E --> T[Tally và outcome ứng viên]
~~~

Sơ đồ phần mềm không phải mạng xã hội thực nghiệm. Không gán khoảng cách, xác suất liên kết, centrality hay tham số mạng tổng hợp.

## 4. Nguồn lực chung

Mặc định mỗi ví trỏ tới tài khoản chưa biết số dư. Đây là tổ chức lưu trữ, không khẳng định độc lập người chủ. Nếu owner_map khai báo nhiều ví cùng principal, các Agent dùng cùng đối tượng ResourceAccount. Chỉ khai báo ngân sách một lần theo principal và đồng tiền.

owner_map là giả định, không suy cùng chủ từ biểu quyết. Không cấp lại tiền theo proposal/lượt. Số dư thiếu là null; 0 chỉ khi khai báo rõ.

## 5. Thông tin mạng

agent_view không chứa future participants, cạnh hồi cứu, phiếu khác, tổng cuối, Gini/HHI, nhãn chính thức hoặc commit chọn theo ngày đóng. Archive chỉ cho bộ kiểm. Đây là hợp đồng phần mềm; Python không phải cơ chế bảo mật ngăn tác giả luật truy cập thuộc tính nội bộ. Luật sau này phải chỉ dùng giao diện cho phép.

Nếu thử mạng tổng hợp sau này, cần công bố loại mạng, tham số, seed, thời gian nhận tín hiệu và cách hiệu chỉnh; không chọn mạng dựa outcome thuận lợi.
