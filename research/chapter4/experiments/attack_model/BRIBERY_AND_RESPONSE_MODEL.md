# Hối lộ công khai có bảo chứng và phản ứng

## Kế thừa mô hình E của Chương 3

Attacker khóa toàn bộ Σ_i eta_i cùng phí thiết lập từ số dư có thật trong kịch bản trước phản ứng. Verifier được giả định hoàn hảo và không thể hủy thanh toán đơn phương. Đây là cơ chế bảo chứng tổng hợp, không phải hợp đồng đã xác minh trên Decentraland.

Chương 3 trả theo hành động cuối hợp lệ, không trả theo kết quả proposal. Phiên bản ABM thêm bước opt-in tường minh để người nhận có quyền từ chối: chỉ những người chọn thực hiện hành động được mời hoặc đăng ký giữ choice mục tiêu mới được xét thanh toán. Đây là phần mở rộng giao thức, không được viện dẫn định lý SPNE của trò chơi rút gọn như thể đã giải lại.

## Phản ứng hữu tỷ

Với cùng đề nghị h và thông tin trước batch:

$$
\Delta U_i=\bar V_i(\mathrm{ACT})-\bar V_i(a_0)
+\lambda_i\eta_i-\lambda_i f_i.
$$

V đã chứa giá trị theo profile, chi phí nguồn lực và tổn thất khai báo. Không cộng lại phí hoặc cùng tổn thất lần thứ hai. ACT được chọn khi ΔU_i>epsilon_i và qua kiểm quyền/vốn. Không có tham số xác suất chấp nhận cố định.

Tất cả người nhận cùng lượt chưa biết hành động của nhau. Nếu các context cùng principal đề nghị chi tổng phí vượt số dư trước settlement, mọi spender đó bị hủy. Không dùng tiền hối lộ chưa nhận để tài trợ phí hiện tại. Chính sách này là quy tắc phân xử ABM được khai báo, không giải cân bằng tài trợ.

## Điều kiện chi và hoàn

Tại end+1, verifier kiểm opt-in đã được thực hiện trước end và choice cuối đúng target. Trả eta đúng một lần từ escrow sang principal nhận. Không hỏi proposal có đạt target_outcome không. Tiền chưa đủ điều kiện được trả lại attacker; refund là vốn chưa tiêu được mở khóa, không là thu nhập mới.

Người nhận vốn đã có choice target vẫn có thể đăng ký giữ choice và được trả, nhưng không được ghi thành thay đổi lựa chọn hay ảnh hưởng biên. Fixture riêng kiểm trường hợp trả tiền mà không đổi outcome.

Các phép kiểm bao gồm người nhận từ chối, đồng ý nhưng outcome thất bại, hoàn toàn bộ, hoàn một phần và phí thiết lập vẫn mất sau lượt thất bại. Ví dụ: bảo chứng 3 TEST_COIN, người nhận đánh đổi 2 utility với λ=1 thì ΔU=1 và chọn ACT nếu epsilon=0. Đổi quyền 6 VP từ No sang Yes làm [3,10] thành [9,4]; nếu phía No có thêm 20 VP thì vẫn trả 3 dù outcome không đạt.

## Chưa triển khai

Không có lời hứa không ràng buộc P, trả trước U, thanh toán chỉ khi proposal thắng, verifier thất bại ngẫu nhiên, tái mặc cả hoặc nhiều vòng thay phiếu. Thiếu căn cứ về độ tin cậy cam kết không được tự gán một xác suất thành công.
