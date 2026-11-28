# Phản biện khoa học và mức sẵn sàng

## Đã làm

Mô hình có vai trò AttackerAgent tổng hợp; SWITCH, BRIBE_E, MOBILIZE và SPLIT; bộ kiểm quyền/deadline/thay phiếu; utility kế thừa; phản ứng từ chối được; escrow đầy đủ; dòng tiền dùng chung principal; lịch đồng thời; đối chứng không hành động; kiểm thành công và xuất dữ liệu.

FLASH trực tiếp có state snapshot không đổi bị chặn, không tạo VP. Khoản vay giữ qua snapshot chỉ có đặc tả yêu cầu và trạng thái NOT_READY. Không gán vai trò tấn công cho địa chỉ lịch sử, không chạy giao dịch thực.

Đã tạo bản vá QV_NUMERIC_TYPED_CACHE_V2 riêng, giữ công thức, đơn vị và mọi tệp cũ. Numeric entry point mới kiểm kiểu trước cache. Không dùng việc chạy các bộ cũ riêng tiến trình để thay thế kiểm liên tục một tiến trình của model mới.

22 fixture nhỏ có đáp số chủ ý, 337 bài kiểm gồm 50 mới và 287 cũ đều đạt. Tám tệp kết quả giống byte giữa hai lần xuất, các lượt xen kẽ cùng tiến trình khớp và 1.552 tệp cũ giữ nguyên checksum.

## Các giới hạn cần giữ khi sử dụng

| Vấn đề | Kết luận |
| --- | --- |
| Utility và ngân sách lịch sử | Chưa nhận diện; tất cả số trong fixture là giả định |
| Beliefs phụ thuộc cơ chế | Chưa có; không chứng minh phản ứng thích nghi đầy đủ |
| Lựa chọn attacker | Chỉ ATTACK hoặc NO_ATTACK với một kế hoạch cấu hình; không tối ưu menu/giá |
| Nhiều người nhận | Phản ứng một lượt, simultaneous context; không giải Nash/SPNE |
| Nhiều ví cùng principal | Dùng chung tiền, nhưng chưa tối ưu danh mục utility chung |
| Người ngoài | rho giữ hành vi nền tường minh, chưa phản ứng chiến lược bổ sung |
| Cam kết E | Verifier/bảo chứng lý tưởng và opt-in là giả định, không hợp đồng đã triển khai |
| Thay phiếu tiếp | Chưa có vòng sau phản ứng; không áp kết luận cho trò chơi nhiều vòng |
| Eligible nonvoters | Chỉ registry tổng hợp đóng, không suy từ danh sách chưa vote |
| SPLIT trên VE | Chưa có bộ phân bổ lại asset/lock hợp lệ; không ép thành VP hỗn hợp |
| Vay kéo dài | Thiếu mô hình nguồn vay, collateral và nghĩa vụ, chưa chạy |
| Cache helper QV cũ | Vẫn giữ nguyên; chỉ đường mới được vá có phiên bản |
| Tỷ lệ trên fixture | Chỉ kiểm hạch toán mẫu số, không là xác suất thực |
| Governance/thực thi | Outcome mô hình không chứng nhận quyết định chính thức hoặc giải ngân |

## Rà soát đối chứng và mẫu số

Target được chốt trước chạy. No-attack dùng cùng cơ chế, resources và kế hoạch nền; không dùng kết quả tấn công làm mốc. Baseline không được chứng minh là cân bằng. Khi baseline vốn đạt target, điều kiện thành công vẫn yêu cầu đổi outcome nên không tính thành công.

INFEASIBLE và NOT_READY không bị gộp thành thất bại. Tự chọn không làm giữ trong N_eligible nhưng không ở mẫu số attempted. Outcome không rõ phải có số đếm và cận, không tự false. Bộ fixture cố tình có nhiều tình huống biên, không đại diện quần thể nào để so tỷ lệ giữa cơ chế.

Chi phí tiền thực ghi đúng một lần, escrow/refund không là chi phí ròng bổ sung. Các khoản utility không đổi sang USD. Mức phí, chi phí cơ hội, lợi ích trạng thái và thời gian trong fixture không là quan sát thị trường hoặc giao dịch.

## Mức sẵn sàng

Sẵn sàng cho kiểm thử tích hợp nhỏ và mở rộng đặc tả kịch bản tổng hợp trong phạm vi API đã nêu. Chưa sẵn sàng để chạy Monte Carlo đã hiệu chỉnh, phát biểu xác suất thực hoặc xếp hạng phòng thủ. MC_READINESS.json giữ NOT_READY và distributions=null.

Trước bước đó cần chốt estimand, principal/nguồn quyền, eligible universe, menu hành động, payoff và ngân sách, cơ chế nhận thông tin/cập nhật beliefs, chi phí huy động và lock, khả năng bảo chứng, phân phối giả định cùng phụ thuộc giữa ví/proposal, kế hoạch cỡ mẫu và khoảng tin cậy. Phân phối chưa biết phải được ghi là chưa biết, không thay bằng một family tiện tính.

RQ2 được phục vụ bằng cấu trúc động cơ và điều kiện ΔU; chưa có ước lượng động cơ người thật. RQ3 có scheduler và đo lường để phát triển động lực về sau, chưa có kết quả quy mô lớn. RQ4 có giao diện ghép cặp nhưng chưa có bằng chứng cơ chế giảm rủi ro thao túng.
