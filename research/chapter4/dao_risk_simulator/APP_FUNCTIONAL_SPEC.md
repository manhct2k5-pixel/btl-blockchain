# Đặc tả chức năng đã triển khai

| Khu vực | Chức năng | Nguồn/thực thi |
|---|---|---|
| Tổng quan | Mục đích, cơ chế, hành vi, giới hạn và trạng thái kiểm thử theo fingerprint | Metadata và hồ sơ xác minh |
| Dữ liệu DAO | Lọc theo văn bản/đủ điều kiện đối chứng, chọn proposal, xem phiếu, VP theo lựa chọn, outcome tính lại, trạng thái quan sát, cờ thiếu và chỉ số tập trung | Chỉ đọc lịch sử/kết quả đã chốt |
| Cấu hình & thực thi | Chọn family/seed/world, tham số VP/tiền/utility/thời gian, grant/block, VE; chạy một cơ chế; xem trạng thái/phản ứng/chi phí | Gọi model thật khi bấm nút |
| So sánh cơ chế | Một world hoặc batch1–30; bảng outcome và policy success, mẫu số, Gini/HHI, chi phí, vector ghép cặp | TW/QV/CAP cùng world; VE riêng |
| Độ nhạy | Type A theo p; Type B theo alias/cap/budget/thông tin hoặc khóa VE,2–8 giá trị | Type A tái trọng số; Type B chạy model thật từng ô |
| Tái lập & xuất | Nhập tệp/dán JSON, kiểm tra, thực thi; tải cấu hình/kết quả/manifest/report/chart | Request đầy đủ, giữ null |

Không có nút giả hoặc kết quả thay thế nếu module lỗi. Lỗi cấu trúc được hiển thị kèm nguyên nhân; trạng thái thiếu đặc tả là NOT_READY. HELD_LOAN được đưa vào như một tình huống minh họa thiếu hợp đồng nợ, không tạo mô phỏng khoản vay giả.

## Tham số

MAIN dùng tổng VP dương hữu hạn và phân bố preserve/equal/concentrated; tập trung có tỷ trọng7:1:… trong nguồn tổng hợp. SPLIT chọn k1/2/4/8, các alias cùng principal, VP nguồn không đổi. Ngân sách là TEST_COIN không âm; cap VP/ví lớn hơn0. Chi phí nguồn lực/rủi ro/cơ hội/vốn là utility không âm. Seed và chỉ số world là số nguyên. Snapshot có thể dịch toàn lịch tương đối; tùy chọn lịch tuyệt đối yêu cầu người dùng khai báo các mốc nhất quán.

VE chọn hệ số MANA nguồn, tỷ lệ amount và phần thời gian còn lại khả thi tại snapshot. UI hiển thị amount/end/remaining thực. Khi dùng hai tỷ lệ, chúng thay cấu hình khóa đồng nhất; không phải suy ra tài sản từ VP lịch sử. JSON cho phép chỉnh chi tiết đúng schema, bao gồm beliefs hợp lệ và sự kiện khóa. Không tự bổ sung tài sản thiếu.

Các mặc định là giả định từ bộ sinh4.3. World9 là trường hợp minh họa chọn trước; batch dùng replicate0..n−1 theo family, không lấy lặp những world thuận lợi. Tham số ngoài hợp đồng bị từ chối, không bị bỏ qua im lặng.

| Tham số | Mặc định và đơn vị | Miền phiên bản hiện tại |
|---|---|---|
| Master seed / world |4302027 /9, giả định minh họa | UI seed0..2147483647,world0..999; service cho seed đến2^63−1,replicate≤1.000.000 |
| Tổng VP | Trống giữ nguồn world; phân bố preserve | Dương,hữu hạn,≤10^15VP; equal hoặc concentrated là biến đổi giả định |
| Ngân sách | Theo world đang chọn,TEST_COIN | Hữu hạn,0..10^15 |
| Cap |100.000VP/ví từ hợp đồng | Hữu hạn,0<cap≤10^15; chỉ dùng cơ chếCAP |
| Số ví |4ví,giả định SPLIT |1/2/4/8; không thay principal budget |
| Quyền thông tin |INFORMED_PROPOSER nhưng grant tắt | Ba condition; grant/block phải khai báo riêng |
| Snapshot/lịch | Theo world; snapshot mặc định1700000000 | Snapshot≥86401; các mốc nguyên không âm,chuỗi thời gian phải hợp lệ |
| Utility chi phí | Theo world,đơn vị lợi ích cá nhân | Hữu hạn,không âm,≤10^15; không đồng nhất TEST_COIN |
| MANA scale |1,co giãn nguồn tổng hợp |0<scale≤10^6,không cấp tiền mới |
| Khóa amount/remaining |0,5/0,5 trên UI VE | UI0,01..1; service0<f≤1 và ledger phải chấp nhận min/max khóa |
| Batch/lưới |5world hoặc lưới khai báo theo tham số |1..30world;2..8giá trị khác nhau |

Các giá trị theo world được hiển thị bằng trường nhập và JSON nguồn, không là số đã ước lượng từ hành vi lịch sử. MANA scale không thay quyền khóa hay ngân sách; remaining đo trên phần tối đa còn lại khả thi tại snapshot. Với timestamp hay lịch khóa không thể thực thi, service từ chối hoặc trả trạng thái mô hình có nguyên nhân, không tự sửa để tạo kết quả thuận lợi.

## Trạng thái và giới hạn thực thi

Phân biệt ELIGIBLE của bước khả thi với trạng thái cuối DECLINED/ATTEMPTED_SUCCESS/ATTEMPTED_FAILURE; INFEASIBLE/NOT_READY/OUTCOME_UNKNOWN giữ riêng. Không thực hiện thì success=null. Policy success trên tập eligible vẫn có thể False khi từ chối. Cấu hình sai bị từ chối trước chạy; chưa biết quyền/khóa có thể trả NOT_READY với outcome chưa biết.

Không cho VE vào cùng đối chứng VP. Không xếp hạng an toàn chung, tạo risk score0–100, gọi ví quan sát là attacker, gửi giao dịch hay giám sát thời gian thực. Những mục chưa triển khai được nêu rõ trong APP_LIMITATIONS.
