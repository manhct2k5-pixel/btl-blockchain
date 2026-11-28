# Dữ liệu khóa và giả định

## Kiểm nguồn đã cung cấp

Đã kiểm danh mục, schema CSV và metadata strategy trong data_enrichment, Baseline/abm_inputs và các chương trước. INPUT_AUDIT.json ghi checksum và kích thước toàn đầu vào được đọc; READING_INDEX.json ghi 61 tài liệu Markdown; LOCK_DATA_AUDIT.json giữ các cột dữ liệu và tên strategy.

Các tên strategy gặp trong metadata gồm erc20-balance-of, erc721-with-multiplier, decentraland-estate-size, multichain, delegation, decentraland-wearable-rarity và decentraland-rental-lessors. Không có hợp đồng khóa, chuỗi sự kiện lượng khóa/gia hạn/rút và ánh xạ quyền VE phù hợp để tái dựng từ hồ sơ này. Kết luận có phạm vi **workspace đã cung cấp**, không chứng minh mọi lịch sử on-chain đều không có khóa.

Một strategy số dư WMANA hoặc dữ liệu rental không tự chứng minh quyền có dạng lượng nhân thời gian khóa còn lại. Thời gian bỏ phiếu, tuổi ví, sự tham gia lặp lại và VP quan sát không được dùng làm thời hạn khóa. Các delegation hiện tại không được đưa ngược vào snapshot cũ.

Do đó không đánh giá VE lịch sử cho cả 1.023 đề xuất. CAPPING_RESULTS.csv ghi ve_outcome=UNASSESSED_MISSING_LOCK_DATA. Trong tập chung 943 đề xuất, số trường hợp VE lịch sử đủ dữ liệu vẫn bằng 0; không điền quyền thiếu thành 0 rồi so outcome.

## Mười hai fixture tổng hợp

| Kịch bản | Ý nghĩa kiểm |
| --- | --- |
| NO_LOCKS | Biết rõ không khóa khác với không có dữ liệu |
| LINEAR_INITIAL | 100 MANA khóa nửa năm đối đầu 80 MANA khóa một năm |
| LINEAR_QUARTER | Mốc sau một phần tư năm |
| LINEAR_HALF | Khóa ngắn vừa hết hạn |
| ALL_EXPIRED | Cả hai hết hạn |
| EXTEND_BEFORE_SNAPSHOT | Gia hạn được biết trước mốc quyền |
| EXTEND_AFTER_SNAPSHOT | Sự kiện tương lai bị loại khỏi quyền quá khứ |
| INCREASE_BEFORE_SNAPSHOT | Tăng lượng có nguồn liquid trước mốc |
| INCREASE_AFTER_SNAPSHOT | Không tăng quyền ngược thời gian |
| CREATE_AFTER_SNAPSHOT | Tạo khóa sau mốc không sinh quyền cho proposal đó |
| WITHDRAW_EXPIRED | Hoàn principal, không tăng quyền đã hết hạn |
| MAX_LOCK | Kiểm mức còn lại tối đa cho bên Yes |

Các fixture cùng hai ví tổng hợp: Alice giữ 100 MANA và chọn Yes, Bob giữ 80 MANA và chọn No. Tên chỉ biểu diễn controllers được khai báo; không gán người thật cho địa chỉ lịch sử. Mọi lần chạy độc lập khởi tạo lại tài sản, không cộng tài sản của 12 kịch bản thành một quần thể.

VE_SCENARIO_CONFIG.json ghi balances, controllers, lựa chọn và sự kiện khóa tường minh. VE_LOCK_AUDIT.json lưu log, trạng thái tại snapshot và mốc biết thông tin. Các sự kiện sau snapshot tồn tại để kiểm bộ lọc thời gian, không là đầu vào quyết định tại mốc trước. Không đưa ledger toàn kịch bản vào agent_view.

Phí giao dịch và lợi tức không được mô hình hóa; không gọi chi phí bằng 0 là quan sát kinh tế. Hệ số chi phí cơ hội chưa hiệu chỉnh. Hành động khóa do kịch bản chỉ định sau kiểm khả thi, chưa là phản ứng tối ưu theo utility.
