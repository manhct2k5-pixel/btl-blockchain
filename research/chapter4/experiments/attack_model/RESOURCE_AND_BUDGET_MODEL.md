# Nguồn lực, ngân sách và chi phí

## Các sổ khác nhau

VP là quyền snapshot được khai báo, MANA là tài sản của kịch bản VE, TEST_COIN là đồng tiền tổng hợp và utility là chi_i riêng từng principal. Không đổi VP/MANA thành tiền hoặc USD. Không dùng grant làm lợi ích attacker.

ResourceLedger giữ initial, liquid, escrow, paid, received, external_fees, refund, total_funded và peak_escrow cho từng principal. Mọi ví của cùng principal cùng dùng các biến đó, không được cấp lại ngân sách.

$$
liquid_p+escrow_p
=initial_p-fees_p-paid_p+received_p.
$$

Tổng liquid+escrow+external fees toàn hệ thống bằng tổng initial khi không có nguồn tiền ngoài được khai báo. Một khoản chuyển giao là paid của bên gửi và received của bên nhận đúng một lần. Thanh toán escrow chuyển vốn đã khóa, không trừ liquid lần thứ hai.

## Vốn đỉnh và chi phí

Trước đề nghị cần liquid_A≥Σeta_i+setup_fee. Không thay nghĩa vụ này bằng expected_paid. Kỳ vọng tiền chi chỉ thuộc đánh giá ex ante của attacker. Người nhận phải đủ phí trước settlement, không vay ngầm từ khoản thưởng tương lai.

Chi tiền ròng của attacker trong phiên bản này là paid+external_fees. Số tiền khóa hoặc được refund không bị cộng như mất ròng. Chi phí cơ hội và chi phí vốn giữ riêng ở utility; không tự chuyển thành tiền hoặc gộp vào TEST_COIN. Hai khoản này cần định nghĩa kinh tế không chồng nhau, chẳng hạn mất thanh khoản riêng và lãi tài trợ riêng; không nhập cùng một khoản vào cả hai.

realized_attacker_utility là giá trị trạng thái outcome tính toán trừ tiền thực chi đã quy đổi và các chi phí utility cố định được khai báo. Nó là hạch toán có điều kiện theo kịch bản, chưa là lợi nhuận thực hiện ngoài đời hoặc chi phí đã định giá thị trường. D là tổn thất/disutility cố định trong phiên bản này, không là mẫu rủi ro đã ước lượng.

## Huy động và chia nguồn

MOBILIZE chỉ lấy từ registry có quyền dương, GRANTED, được chốt không sau snapshot và chưa có ballot. Thiếu eligible nonvoters lịch sử không được điền thành nguồn VP chưa dùng.

SPLIT chỉ di chuyển nguồn của attacker vào các alias cùng principal, vốn nguồn bảo toàn, trước snapshot. Cùng tiền ban đầu vẫn dùng chung. Trong fixture, tổng 100 VP của một principal đối đầu 144 VP; chia 4×25 giữ toàn nguồn 244, khác điểm dưới QV/Capping. Đây là bố trí tổng hợp trước quyền, không giao dịch thực.

## Flash loan và khoản vay kéo dài

FLASH với snapshot_state_unchanged=True được đánh dấu không khả thi để tạo VP mới theo đường trực tiếp đã trả nợ; không cộng tài sản vay vào scoring. Nếu dữ liệu scoring còn thay đổi hoặc đường kỹ thuật chưa được xác minh, trả NOT_READY thay vì xác suất thành công.

HELD_LOAN chưa chạy. Muốn triển khai cần lender/source hữu hạn, asset/unit, principal vay, thời điểm nhận trước snapshot, collateral, lãi/phí, kỳ trả, quyền thu hồi, dòng tiền và nghĩa vụ cuối chân trời. Phải kiểm scoring hợp lệ và khả năng trả từng thời điểm. Nó không là flash loan cùng giao dịch.
