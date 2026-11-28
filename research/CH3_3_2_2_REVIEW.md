# Rà soát khoa học mục 3.2.2

Ngày: 18/11/2026. Rà soát cơ chế, nguồn code, phân loại bằng chứng và liên kết kinh tế. Không chạy tấn công, contract exploit, ABM hoặc Monte Carlo.

## 1. Kết luận được phép

1. **Không có đường flash-loan governance attack được xác minh khả thi** trong bộ bằng chứng đã nghiên cứu.
2. **Không khả thi đối với đường trực tiếp đã định nghĩa:** chỉ có số dư vay tạm, hoàn trả trong cùng giao dịch, dữ liệu scoring tại block chốt không có phần quyền tăng thêm. Cơ chế đọc trạng thái đã chốt ngăn số dư tạm trở thành VP.
3. **Chưa đủ bằng chứng để loại mọi đường gián tiếp hoặc mọi deployment lịch sử:** còn thiếu version scoring thực dùng, mapping/state subgraph và block mạng phụ.
4. **Vay giữ qua snapshot là loại khác:** có thể tạo quyền nếu tài sản/quyền thật tồn tại ở block, nhưng chưa xác minh kênh vay thực tế; không đổi tên thành flash loan.

Ba mức phân loại phải đi kèm phạm vi điều kiện. Không diễn giải kết luận 1 như bằng chứng “đã chứng minh không bao giờ có vụ tấn công”, cũng không diễn giải kết luận 3 như xác nhận tồn tại một lỗ hổng.

## 2. Đối chiếu các yêu cầu khoa học

| Câu hỏi | Kết quả rà soát | Giới hạn |
|---|---|---|
| Cơ chế vay và trả có nguồn chính thức? | Có | Tài liệu Aave và source V2 tham chiếu, không gán reserve/phí lịch sử |
| Tài sản vay có bị đồng nhất VP? | Không | Scoring đọc đúng trạng thái/quyền, Q là token còn w là VP |
| Thời điểm snapshot đúng? | Đã tách trước/trong/sau block | Metadata block/hash không thay việc kiểm runtime |
| Đọc số dư cuối block hay tạm thời? | Branch numeric blockTag/StateAt root đã đối chiếu | Chưa chứng nhận mọi runtime; không coi trace là lời gọi scoring thường |
| Có phân biệt chain? | Có | Ethereum và Polygon phải có block riêng; mapping còn thiếu |
| Có dùng code hiện tại cho toàn lịch sử? | Không | Có snapshot.js 2021, entrypoint history 2021–2023 và SDK khóa cuối kỳ |
| Có nhầm source commit với deployment? | Không | Giữ cờ chưa xác minh, không suy version từ ngày commit |
| Có giả định sau trả loan mọi state đều về cũ? | Không | Phí, lãi/lỗ, storage hoặc entity có thể còn; mệnh đề cần Π không đổi |
| Có coi thuê LAND là tenant được VP? | Không | Code rental-lessors cộng cho lessor; quyền hợp đồng/mapping vẫn phải kiểm |
| Có tự đặt oracle giá/lỗi delegation? | Không | Không tìm thấy đường giá làm VP trong các entrypoint đã xem; không dựng lỗi mới |
| Có sử dụng thị trường khác thời kỳ? | Không tính số | Giữ sổ lệnh 2026 và NFT/rental chưa rõ đơn vị ngoài định giá lịch sử |
| Có tính trùng tiền vay/chi phí? | Không theo đặc tả | Gốc là dòng vào/hoàn trả; premium/gas riêng; C/T/D có sổ không trùng |
| Có nhất quán 3.1? | Có ở cấp khái niệm | F kỹ thuật trước tính động cơ; đủ tiền không đồng nghĩa tạo VP |
| Có tính VP biên thuộc 3.3? | Không | Chỉ nêu quan hệ đầu vào scoring/outcome, không tính lượng đảo phiếu |
| Có lập trình hoặc chạy mô phỏng? | Không | Script chỉ đọc/đếm/hash dữ liệu và lưu nguồn nghiên cứu |

## 3. Rà soát lập luận bất biến

M1 định nghĩa VP từ tập dữ liệu Π mà strategy đọc ở block từng chuỗi. M2 là hệ quả cùng hàm nhận cùng đầu vào. Đây không phải bằng chứng chung rằng mọi giao dịch flash loan không thể để lại quyền.

Đối với balanceOf chuẩn theo block đã chốt, gốc vay đã trả không xuất hiện như khoản tăng ròng của số dư. Nếu phí dùng tài sản có VP, số dư có thể thấp hơn; không viết cứng mọi Δw luôn bằng 0 khi chưa cố định cả phần phí.

Đối với subgraph, Π phải gồm entity và mapping liên quan. Một entity có thể lưu dữ liệu từ event dù số dư token đã được trả. Bởi vậy không dùng lập luận số dư đơn giản để chứng nhận toàn đường ESTATE/rental/delegation an toàn.

Đối với multichain, block Ethereum không đủ định danh trạng thái Polygon. Đã phát hiện code có nhánh khởi tạo latest cho mạng phụ và cần kết quả mapping để thay. Đây là điều kiện cần kiểm, không có bằng chứng rằng nó đã được khai thác hoặc dẫn tới quan sát số dư trong giao dịch.

## 4. Tính đầy đủ của nghiên cứu nguồn

Đã đọc 19 tài liệu chương/Baseline; toàn metadata hai cohort và historical_rules. Source mới gồm các checkpoint repo cũ, 40 cặp commit–entrypoint trong repo strategies, helpers và một dependency package được kiểm integrity.

Khi repo strategies trả danh sách rỗng trước 08/2021, đã chuyển sang repo snapshot.js cũ. Không lấp tháng 5–7/2021 bằng bản source phát hành sau. Bốn lỗi 404 tìm helper không đúng đường dẫn được giữ trong manifest; helper đúng được truy và lưu riêng sau đó.

Archive SDK 0.4.82 khớp integrity của metadata và yarn.lock; bốn source chọn đọc khớp byte với gitHead. Điều đó không chứng minh build đã được triển khai trên Score API. Không cài npm, không thực thi source tải về.

Mốc source có ý nghĩa đối chiếu lịch sử, không bảo đảm mọi code dependency, provider và contract có cùng phiên bản hoặc hành vi. Tác vụ này là nghiên cứu tĩnh có provenance, chưa phải audit toàn bộ hệ thống hoặc một lần tái lập production.

## 5. Kiểm tra kinh tế

Các công thức F1–F5 chỉ là giao diện cho đường có quyền hợp lệ hoặc kịch bản giả định đã nêu rõ. Không tính một chi phí tấn công tối ưu cho a_FL,VP bị loại trong điều kiện M2.

Những phép phân biệt được giữ:

* Vốn gốc vay không là lợi ích và không trừ hai lần như chi phí.
* Premium của giao dịch vay thành công khác phí gas khi giao dịch revert.
* Thành công giao dịch vay không đồng nghĩa thành công biểu quyết hoặc thực thi DAO.
* Giá trị thu hồi tài sản không được bỏ khi tính chi phí ròng; rủi ro đã trong R/C không lặp trong D.
* Tín dụng trong cùng giao dịch không phải nguồn tài trợ có thể chờ kết quả một proposal trong tương lai.
* Utility có thể có lợi nhuận tài sản không liên quan quản trị; không dùng nó để chứng minh flash loan đã tạo quyền biểu quyết.

Không chọn Q, phí, lãi, liquidity, Δw hoặc xác suất. Chưa có kênh vay MANA/NFT lịch sử được xác minh theo proposal. Không dùng tỷ lệ khớp Baseline làm xác suất thành công.

## 6. Có nên đưa vào ABM?

Hiện nên giữ đường số dư tạm như **đối chứng lý thuyết của ràng buộc snapshot**, hoặc loại nó khỏi tập hành động tăng VP trong điều kiện đã kiểm. Chưa đưa nó thành kịch bản tấn công khả thi đã hiệu chỉnh.

Đối chứng tương lai cần bảo toàn dữ liệu chốt: có thể có trạng thái vay tạm trong mô tả nội bộ, nhưng không cộng nó vào w. Nếu kiểm một cơ chế giả định đọc số dư trong giao dịch, phải ghi đó là cơ chế khác, không phải sự kiện Decentraland.

Đường quyền bền vững/mapping chưa xác minh phải có trạng thái thiếu, không được cho tấn công thành công theo một xác suất tự đặt. Khoản vay kéo dài nếu cần được giữ một nhãn khác với phí, kỳ hạn và nguồn lực riêng.

Chưa lập trình hoặc chạy các đối chứng nói trên, chưa đặt tác tử vay vô hạn.

## 7. Những việc còn thiếu trước tuyên bố mạnh hơn

1. Nối version Hub/Score API/strategy/SDK thật với từng proposal/phiếu và kiểu tham số snapshot.
2. Xác minh dữ liệu chain/block hash và balance/quyền, gồm Polygon và mapping tại thời điểm đó.
3. Khôi phục subgraph deployment/mapping và entity trước/sau giao dịch, kiểm các quyền còn lại khi hoàn trả.
4. Kiểm code/bytecode/proxy và quyền của hợp đồng tại block, không chỉ tên ERC hoặc token symbol.
5. Nếu tìm được một đường tạo quyền dương, bổ sung nguồn vay, phí, thời điểm và liquidity để xét ngân sách/ΔU. Chưa đi tới tối ưu hóa hoặc tính VP biên.

Không có thiếu sót nào trong danh sách tự xác nhận một đường tấn công. Có thể tiến hành kiểm chứng chỉ đọc tiếp theo nếu được yêu cầu, không cần tự triển khai exploit lên mạng thật.

## 8. Ranh giới và câu trả lời cuối

Mục này không chuyển sang 3.3 hoặc xây Chương 4. Không có một PoC khai thác hay kết quả thực nghiệm tấn công.

**Flash loan thuần túy không tạo VP mới chỉ bằng số dư tạm thời đã hoàn trả trong cùng giao dịch khi các nhánh scoring đọc trạng thái chốt đúng như nguồn đã kiểm. Chưa xác minh được một flash-loan governance attack khả thi tại Decentraland trong hồ sơ. Chưa đủ chứng cứ loại mọi đường gián tiếp hoặc chứng nhận mọi deployment lịch sử; cần kiểm version runtime, mapping và quyền tại block trước khi kết luận rộng hơn. Vay giữ qua snapshot là khoản vay khác, không phải cách biến kết luận này thành một kịch bản flash-loan thành công.**
