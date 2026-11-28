# Kiểm thử và tái lập

Đã chạy **287 bài**, không lỗi hoặc thất bại trong lượt kiểm hoàn chỉnh. VERIFICATION.json và tám tệp *_TEST_LOG.txt là bằng chứng chi tiết.

| Bộ kiểm | Số bài |
| --- | ---: |
| VE/Capping mới | 52 |
| Khởi tạo 4.1.1 | 33 |
| Hành vi 4.1.2 | 49 |
| Token-Weighted 4.2.1 | 31 |
| QV 4.2.2 | 32 |
| Baseline chuẩn bị dữ liệu | 45 |
| Biên VP 3.3.1 | 27 |
| Điểm tới hạn 3.3.2 | 18 |

Đây là toàn bộ các tệp test_*.py cũ được tìm thấy trong workspace, cộng bộ mới. Các bộ chạy trong tiến trình Python độc lập. Không sửa bài hoặc module cũ.

## Bao phủ cơ chế mới

Vote-Escrow được kiểm: không khóa, duration 0 bị từ chối, max/min, quá giới hạn, hết hạn chính xác, suy giảm tuyến tính, tạo khóa sau snapshot, gia hạn và tăng lượng trước/sau snapshot, giữ quyền trong cùng proposal, rút sớm bị chặn, rút đúng hạn bảo toàn principal, controller sai, thiếu nguồn, khóa trùng, ID/sự kiện trùng, thời gian lùi, tài sản không được hỗ trợ và snapshot bất biến. Có kiểm chia vị thế cùng thời hạn, duplicate position_id, từ chối delegation/transfer, ánh xạ token/VP và hệ số chi phí cơ hội thiếu.

Capping được kiểm: dưới/bằng/vượt trần, C=0, cap âm/NaN/Infinity hoặc sai đơn vị, tổng nguồn nhiều strategy không cộng lại, gom nguồn ủy quyền trước cap, nguồn không được sao chép, chia ví cùng tổng VP, duplicate batch nguyên tử, replacement bảo toàn count/VP, số thập phân sát biên, phần dư không chuyển cho bên khác.

Tích hợp được kiểm: Yes/No chung chính sách cho Token-Weighted/QV/Capping; lựa chọn thứ ba chưa đánh giá; không phiếu/hòa/zero; sai policy/unit hoặc threshold lịch sử bị từ chối; không ballot tương lai; thứ tự nguồn đảo cho cùng kết quả; log/view/tài khoản fixture cũ giữ nguyên; cả 12 kịch bản bảo toàn 180 MANA.

## Vấn đề phát hiện khi chạy chung

Lượt đầu chạy nhiều bộ trong cùng interpreter làm một bài QV cũ thất bại sau khi cache căn đã nhận Decimal(1) từ fixture khác. Cache helper root_display cũ không phân biệt hoàn toàn khóa số tương đương khác kiểu, nên gọi trực tiếp helper với float(1) sau khi làm nóng có thể không đi qua kiểm kiểu. Đây là giới hạn helper cũ được ghi nhận, không thay tệp QV đã chốt.

Verifier chạy từng bộ trong tiến trình riêng, giữ cùng ranh giới cache/import như khi chạy standalone; cả tám bộ đều đạt. Test mới public_ballot_validation_even_with_warm_qv_cache xác nhận đầu vào float vẫn bị từ chối ở cửa commit công khai, kể cả cache đã được làm nóng. Mọi phiếu của đối chứng thực tế đi qua cửa kiểm này. Không gọi việc các bộ đạt riêng là đã sửa helper cũ.

## Dữ liệu quan sát và kịch bản

Hai lần tính đầy đủ được thực hiện khi socket mạng bị chặn. Mười tệp kết quả trong RESULT_MANIFEST.json giống byte với replay/. Cả 1.023 raw tally khớp Token-Weighted và 1.023 outcome QV khớp bản cũ; 943 dòng được đánh giá và 80 giữ chưa đánh giá.

VE chỉ có 12 kịch bản tổng hợp; trường hợp LINEAR_QUARTER cho [25,60], EXTEND_BEFORE_SNAPSHOT cho [75,60], EXTEND_AFTER_SNAPSHOT vẫn [25,60]. Các đáp số tay xác nhận bộ lọc thời gian. Không có VE lịch sử được dựng giả.

Chín quyết định hành vi cùng một replacement khớp trace đóng băng 4.1.2. SHA256 của 1.491 tệp cũ giữ nguyên. Các kết quả xác nhận cơ chế và dữ liệu trong phạm vi đã nêu, không kiểm định hành vi thực hoặc hiệu quả ngăn tấn công.
