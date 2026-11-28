# Mức sẵn sàng sau pilot

## Cấp A đã kiểm chứng

Bản sửa success/null và thời gian đã qua test riêng cùng hồi quy. Generator, stream seed, registry quyền, ngân sách principal, đối chứng, escrow, thống kê mẫu số và replay vận hành đúng trong phạm vi pilot. Có 120 world duy nhất, 320 dòng cơ chế và 367 bài kiểm đạt; các tệp cũ giữ nguyên.

Có thể dùng mô-đun để thiết kế một đợt Cấp A tiếp theo sau khi chốt mục tiêu và hợp đồng mới. Runner hiện cố ý giới hạn 100+20 world và không bật quy mô lớn. Kết quả pilot không đủ để tự mở rộng lên 4.612 world, tuyên bố đạt sai số 2% hoặc lựa chọn cấu hình phòng thủ.

## Cấp B vẫn chưa sẵn sàng

| Thành phần thiếu | Tác động |
| --- | --- |
| Ngân sách attacker và khả năng huy động | Không có phân phối tài trợ được hiệu chỉnh |
| Utility và lợi ích riêng | Không suy được từ VP hoặc grant |
| Beliefs/cập nhật theo cơ chế | Phản ứng hiện tại chưa thích nghi đầy đủ |
| Principal thật và quan hệ kiểm soát ví | Không biến địa chỉ thành người độc lập |
| Eligible nonvoters | Registry tổng hợp chưa đại diện toàn bộ quyền thực |
| Giá/chi phí huy động VP | TEST_COIN và proxy utility chưa được định giá |
| Quyết định lock/chi phí cơ hội | Lịch khóa hiện được rút theo giả định, không do hành vi tối ưu |
| Verifier/bảo chứng production | Vẫn giả định hoàn hảo trong mô hình E |
| HELD_LOAN | Chưa có tài trợ và lịch trả hợp lệ |
| Phản ứng của người ngoài | rho cố định, chưa là toàn trò chơi DAO |

Không có dữ liệu mới nào trong pilot giải quyết những thiếu hụt này. NOT_READY=0 trong tập kết quả chỉ nói mọi input cho menu được bật đã được khai báo.

## Phạm vi thống kê

367 test xác nhận phần mềm, không là 367 quan sát hành vi. Các khoảng Wilson mô tả sai số lấy mẫu dưới phân phối giả định, không bao phủ bất định mô hình. Các cặp cơ chế phụ thuộc do cùng world; không suy từ các tỷ phần điểm rằng một cơ chế hiệu quả hơn.

Số thành công thấp, family BRIBE/SPLIT có ít common attempts, và chỉ vài world bất đồng giữa cơ chế. Không đủ căn cứ kết luận khác biệt thống kê hoặc thực tiễn. Thay phân phối có thể đổi kết quả; nhiệm vụ này chưa chạy độ nhạy để đo mức đổi.

## Điều kiện đưa vào báo cáo chính thức

Có thể trình bày ngay dưới nhãn “pilot Monte Carlo Cấp A kiểm quy trình”, kèm contract, seed, hash, số đếm/mẫu số, giới hạn hành vi và nhóm VE riêng. Không trình bày thành hiệu quả phòng thủ Decentraland.

Nếu muốn báo kết luận thực nghiệm, cần dữ liệu hoặc phương pháp ước lượng cho các tham số trọng yếu, quy tắc beliefs phụ thuộc cơ chế, thử nghiệm ghép cặp có estimand và cỡ mẫu chốt trước, xử lý cluster và outcome không rõ, kiểm khả thi quyền production, cùng định nghĩa thành công gắn với mục tiêu nghiên cứu. Phân tích độ nhạy đầy đủ và quy mô lớn thuộc nhiệm vụ sau.
