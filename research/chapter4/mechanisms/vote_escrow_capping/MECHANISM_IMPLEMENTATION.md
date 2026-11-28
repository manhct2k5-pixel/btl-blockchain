# Kiến trúc và giao diện

## Mã kế thừa

Đã xác nhận đúng import engine từ baseline/engine.py, mechanism từ token_weighted/mechanism.py và qv_mechanism từ quadratic_voting/qv_mechanism.py trước triển khai. Không viết lại môi trường tác tử hoặc engine.govern. PROTECTED_INPUTS.json giữ checksum 1.491 tệp cũ; runner và verifier từ chối nếu có thay đổi.

| Lớp/tầng | Chức năng |
| --- | --- |
| EscrowLedger, LockEvent | Kiểm quyền điều khiển tài sản, dòng principal, thời gian, tính khả thi hành động |
| FrozenEscrow | Snapshot bất biến, dữ liệu chỉ đến mốc quyền |
| CappingWeightPolicy | min(Total VP,C), cùng đơn vị VP |
| VoteEscrowWeightPolicy | Lượng MANA đúng snapshot nhân tỷ lệ thời gian, đơn vị VE_MANA_POINT |
| CommonBinaryOutcomePolicy | Ngữ nghĩa quyết định chung, kiểm danh sách policy/unit tương thích |
| CommonBox kế thừa BallotBox | Kiểm phiếu, tổng điểm, chứng nhận kết quả, provenance và dữ liệu kiểm toán |
| CappingMechanicalBehaviorSession | Bộ tính điểm phụ sau commit hành vi cũ |

Các policy trọng số không sửa preferences, money balances, choice hoặc tín hiệu. Vai trò controller trong escrow chỉ kiểm hành động đã được chỉ định, không tự quyết định hành vi.

## Quy tắc quyết định chung

Policy mới HYPOTHETICAL_COMMON_BINARY_STRICT_MAJORITY_NO_QUORUM_V1 nhận Token-Weighted, QV giới hạn, Capping và VE với đơn vị được đăng ký riêng. Chỉ so điểm Yes với No bên trong mỗi cơ chế; không cộng hoặc so trực tiếp tổng điểm khác đơn vị. Threshold của giao diện bắt buộc Decimal(0), nghĩa là biên chênh lệch, không là ngưỡng thắng VP ứng viên lịch sử.

Ngữ nghĩa giữ đúng QV: Yes>No mới chấp nhận; hòa, không phiếu, toàn zero từ chối; các họ threshold/invalid_votes/invalid_scores với đúng hai nhãn Yes,No mới đánh giá. Bộ lọc nhập lại từ QV, không chọn mẫu theo kết quả.

Policy không quyết định bằng tổng làm tròn. Token-Weighted, Capping và VE dùng tổng hữu tỷ và dấu chính xác; QV gọi chứng nhận căn đã có. Các số thập phân hiển thị được gắn đơn vị, không điều khiển kết quả. Trọng số VE chính xác còn được xuất dạng phân số.

HistoricalGovernance vẫn từ chối cơ chế không phải Token-Weighted đúng đơn vị. Mã mới không sửa lớp đó, không ép ngưỡng lịch sử vào outcome chung. QV gốc vẫn giữ policy cũ V1; bộ mới dùng cùng ngữ nghĩa qua chứng nhận và đối soát outcome với toàn 1.023 dòng QV đã chốt.

## Trạng thái và tính tương thích

Ballot schema không đổi. Trạng thái khóa là phần bổ sung schema 4.2.3-v1, độc lập với AgentProposalState và ResourceAccount cũ. Các kiểu LockState/FrozenEscrow là bất biến. Mỗi position_id có thể thuộc đúng một ví; policy từ chối bản snapshot trùng ID. Ủy quyền VE chưa hỗ trợ, không nhận bản sao quyền cho người khác.

Scenario dùng kiểm tổng component hữu tỷ chính xác trước khi tái sử dụng kiểm metadata/quyền của BallotBox; cách mở rộng này không thay nguồn phiếu lưu. Nguồn lịch sử giữ kiểm provenance/component của lớp cha. Thay phiếu cần cho phép tường minh, snapshot VP không đổi và timestamp tăng. Cửa sổ biểu quyết, network/block và không dùng ballot tương lai đều được giữ.

aggregate_delegated_sources chỉ là fixture định tuyến một source ID tới một ví, bảo toàn tổng trước khi cap. Nó không tái dựng production delegation, không xử lý chuỗi hoặc cho một nguồn có nhiều bản sao. Trên dữ liệu lịch sử, chỉ dùng Total VP đã đối soát, không bổ sung dữ liệu delegation hiện tại.

## Hành vi và utility

Bộ phụ Capping chạy lại fixture 4.1.2, giữ nguyên utility, niềm tin, epsilon, nguồn lực, quyền giả định, seed và toàn view. Chín quyết định và một replacement khớp bản đóng băng. Trần lớn hơn VP trong fixture này nên kiểm kết nối và bảo toàn, không chứng minh phản ứng khi trần ràng buộc.

VE có hành động CREATE/INCREASE/EXTEND/WITHDRAW và điều kiện khả thi trong ledger, được gọi tường minh từ kịch bản. Chưa thêm các action này vào bộ tối ưu hành vi cũ. Chưa có niềm tin phụ thuộc cơ chế, mô hình lựa chọn thời hạn, hoặc hệ số chi phí cơ hội hiệu chỉnh. Do đó không gọi kết quả là ABM phản ứng chiến lược đầy đủ.
