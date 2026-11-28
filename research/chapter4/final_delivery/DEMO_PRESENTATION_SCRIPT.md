# Kịch bản trình diễn khoa học ngắn

Thời lượng gợi ý8–10 phút. Chuẩn bị app từ ZIP đã giải nén, kiểm cổng đúng và giữ sẵn các JSON trong chapter4/dao_risk_simulator/demos/. Không chạy batch lớn khi trình bày. Có thể dùng ảnh thật đã lưu nếu điều kiện trình chiếu không thuận lợi, nhưng phải nói rõ đó là ảnh kết quả đã chạy.

## 1. Mở đầu và ranh giới, khoảng1 phút

Mở Tổng quan và nói: “Đây là công cụ nghiên cứu chạy mô hình Python. Dữ liệu lịch sử được tách khỏi thế giới tổng hợp; các tỷ lệ mô phỏng không phải xác suất thao túng thực tế.” Chỉ nhanh trạng thái kiểm505 bài, rồi chuyển sang Dữ liệu DAO. Nêu1.023 đề xuất, 63.662 phiếu, 6.004 ví và 943đủ điều kiện đối chứng. Nhấn mạnh ví không đồng nghĩa người đã xác minh.

## 2. TW, khoảng1 phút

Nhập demos/demo1_tw/scenario.json ở Tái lập & xuất và bấm thực thi. Chỉ nguồn VP không đồng đều, hai nhánh outcome, điểm theo lựa chọn và tiền theo TEST_COIN. Giải thích tally là phép tính theo quyền khai báo, còn trạng thái quản trị thực tế là một lớp khác. Đây là SWITCH/world 95 được chọn minh họa, không mẫu ước lượng rủi ro.

## 3. QV và SPLIT, khoảng2 phút

Nhập demo2_qv_split/scenario.json hoặc chọn SPLIT, seed 4302027, world 9 và cấp grant ngoại sinh. Chạy đối chứng TW/QV/Capping. Sang Type B, chọn số ví1 và 4. Quan sát TW giữ điểm nguồn còn QV tăng tổng căn và đổi policy success trong trường hợp này. Nói rõ grant là tiền đề tổng hợp có kiểm thời gian, không bằng chứng proposer thật đã biết trước.

## 4. Capping, khoảng1 phút

Trên cùng cấu hình, chạy các cap25.000/100.000/200.000. Quan sát điểm hiệu lực thay đổi nhưng source VP không tăng. Nêu trần theo ví khác theo chủ thể và cap cũng ảnh hưởng phía đối kháng. Không kết luận cap thấp luôn kém an toàn.

## 5. VE, khoảng1–2 phút

Nhập demo4_ve/scenario.json, chạy VE riêng. Mở chi tiết MANA/khóa tại snapshot. Thay amount0,5→1 hoặc remaining0,25→1 bằng lưới đã chốt. Quan sát điểm biến đổi và nhắc rằng sự kiện khóa tương lai không được dùng cho snapshot cũ. Không so trực tiếp tỷ lệ VE với MAIN có nguồn khác.

## 6. Thông tin và tái lập, khoảng1–2 phút

Dùng demo5_uninformed hoặc bỏ grant để đối chiếu INFEASIBLE và NOT_READY. Chỉ ra không hành động không là tấn công đã thử và thất bại. Nếu mở Type A, nói rõ đây chỉ là tái trọng số, điểm2,9056%có bất định và chỉ75,65%bootstrap có nghiệm trong miền.

Tải scenario.json, nhập lại và bấm thực thi. Đối chiếu hash đầu vào và kết quả; timing phần mềm có thể khác. Kết thúc bằng các giới hạn về giả định, quyền và dữ liệu khóa, không trình bày risk score hoặc khuyến cáo tuyệt đối cho DAO.

## Câu trả lời khi được hỏi

- “Có phát hiện tấn công thật không?” — Không. Vai trò tấn công chỉ được gán trong thế giới tổng hợp.
- “Cơ chế nào tốt nhất?” — Không có xếp hạng chung ngoài quần thể và điều kiện đối chứng đã nêu.
- “505 bài chứng minh gì?” — Chứng minh các kiểm phần mềm trong phạm vi đã chạy; không xác nhận tham số giả định bằng thực tế.
- “Gói ZIP có toàn bộ dữ liệu nghiên cứu không?” — Không. Nó là bộ chạy tối thiểu; chứng cứ nghiên cứu đầy đủ vẫn ở repository và hồ sơ final_delivery.
