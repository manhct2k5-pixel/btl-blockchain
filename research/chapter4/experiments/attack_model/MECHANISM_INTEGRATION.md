# Kết nối cơ chế và bản vá số học

## Kế thừa

Import được kiểm đúng baseline/engine.py, BallotBox/WeightPolicy/OutcomePolicy của 4.2.1 và các mô-đun 4.2.2, 4.2.3. Không sửa AgentProposalState, môi trường tác tử cũ hoặc Governance. expected_utility và quy tắc ΔU>epsilon kế thừa 4.1.2; scheduler mới chỉ bổ sung giai đoạn đề nghị, escrow, phản ứng và settlement.

Mỗi nhánh dựng đúng một ballot cuối cho mỗi ví từ trạng thái cuối, thay choice cũ bằng choice mới trước khi tính tổng. Không cộng thêm vào tally đã chứa người được mời. Quyền/VP snapshot không đổi trong SWITCH/BRIBE/MOBILIZE; MOBILIZE chỉ thay tập phiếu tham gia. Timestamp hành động được giữ. SPLIT là nhánh nguồn trước snapshot tách riêng.

## Chính sách chung và phạm vi hành động

| Cơ chế | SWITCH/BRIBE/MOBILIZE | SPLIT | Nguồn quyền |
| --- | --- | --- | --- |
| Token-Weighted | Có, qua kiểm quyền | Có | VP snapshot tổng hợp |
| QV giới hạn | Có | Có | Cùng VP, căn theo ví |
| Capping | Có | Có | Cùng Total VP, cap sau tổng hợp |
| Vote-Escrow | Có khi đầy đủ sổ khóa | Chưa triển khai | MANA và khóa giả định tại snapshot |

CommonBinaryOutcomePolicy của 4.2.3 dùng Yes>No, hòa/empty/zero từ chối, không quorum tuyệt đối, không ngưỡng lịch sử. Chỉ so hai nhánh cùng cơ chế. Tập lịch sử 943 của 4.2 vẫn là tham chiếu giao diện, không được đem vào gán attacker hoặc chạy các thử nghiệm lần này.

Đơn vị vẫn riêng: VP, SQRT_CREDIT_POINT, VE_MANA_POINT. Số dư MANA cho VE phải được khai báo độc lập, ánh xạ reference VP phải khớp điều kiện synthetic của policy. Không suy MANA từ Total VP lịch sử. Lock event sau snapshot không đổi quyền cũ.

## QV_NUMERIC_TYPED_CACHE_V2

Helper root_display cũ có thể dùng khóa cache Decimal cho float bằng nhau, bỏ qua kiểm kiểu khi cache hit. Bản vá riêng qv_numeric_v2.py kiểm finite/nonnegative Decimal **trước** lookup và dùng cache typed=True. WalletSqrtNumericV2 chỉ dùng cho đường mô phỏng mới; không monkey-patch hoặc ghi đè root_display cũ.

Formula variant vẫn WALLET_SQRT_SINGLE_CHOICE_V1 và đơn vị không đổi. implementation_version là QV_NUMERIC_TYPED_CACHE_V2; thay implementation không được gọi là một biến thể kinh tế mới. Chứng nhận căn và OutcomePolicy vẫn kế thừa, không dùng số làm tròn quyết định hòa.

TECHNICAL_GATE.json phải PASSED và hash bản vá hiện hành trước runner. Có kiểm 50 đáp số số học, warm-cache sai kiểu ở nhiều thứ tự, chạy lặp cơ chế và xen kẽ nhiều kịch bản trong **cùng tiến trình**. PATCH_IMPACT.json ghi phạm vi ảnh hưởng; dữ liệu lịch sử và helper cũ giữ nguyên.

Các bộ hồi quy cũ vẫn chạy độc lập tiến trình để giữ ranh giới cache của chúng; điều đó không thay thế kiểm một tiến trình cho model mới. Không khẳng định giới hạn helper cũ đã được sửa toàn workspace.
