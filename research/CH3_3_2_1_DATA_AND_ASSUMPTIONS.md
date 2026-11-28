# 3.2.1. Dữ liệu, giả định và giới hạn nhận diện

Ngày: 18/11/2026. Mô hình dùng dữ liệu để xác định quyền và bối cảnh, không suy hối lộ từ phiếu. Không có nhãn ví nhận hối lộ, payoff hoặc xác suất chấp nhận được tạo trong nhiệm vụ này.

## 1. Hồ sơ kế thừa

Đã đọc các tài liệu được yêu cầu: AGENT_MODEL, UTILITY_MODEL, VARIABLES và REVIEW của 3.1.1; BUDGET_MODEL, COST_MODEL, DATA_ASSESSMENT và REVIEW của 3.1.2; BASELINE_DESIGN, BASELINE_RESULTS và ABM_INPUT_SPEC trong baseline/. Đọc logic engine.govern, kiểm khóa/phiếu và các cờ pipeline cần thiết cho ánh xạ outcome.

Kiểm đọc lại toàn bộ BASELINE_VALIDATION.csv, proposals.csv, agents.csv, empirical_parameters.csv, financial_records.csv và grant_request_economics.csv để đối chiếu schema, số dòng và ý nghĩa trường. Không chạy lại script thu thập, chuẩn hóa, mô phỏng hoặc solver trò chơi trên dữ liệu lịch sử.

Baseline có 2.852 đề xuất/177.729 phiếu; 1.667 đề xuất B được chọn trước đối chiếu outcome, 1.276 khớp. C có 1.006 đề xuất/60.804 phiếu/5.921 ví, được chọn có điều kiện theo outcome. Đây là các phạm vi dữ liệu khác nhau, không phải tỷ lệ phát hiện hoặc chấp nhận hối lộ.

## 2. Bảng biến và nguồn

| Biến/thành phần | Miền, đơn vị | Nguồn có thể sử dụng | Trạng thái trong 3.2.1 | Giới hạn |
|---|---|---|---|---|
| j, K_j, k* | Snapshot ID; choice index | proposal_metadata; proposals.choices_json | Quan sát cấu hình; target là giả định | Không dùng 1=Yes toàn cục; target không nhất thiết có lợi ích thực thi |
| w_ij | VP≥0 theo proposal | votes_recovered.vp, components | Quan sát phiếu retained | Chưa là quyền của mọi nonvoter, chưa tái thực thi scoring |
| k_i^0 và lịch sử vote | Choice hoặc ⊥, thời gian UTC | Phiếu retained và metadata | Quan sát hậu nghiệm; cơ sở a0 của trò chơi cần giả định riêng | Phiếu thực không tự là phản ứng tối ưu; thiếu phiên bản đã thay |
| rule, threshold | Commit/family; VP≥0 nếu có | validation, RULE_CATALOG, archive | Quy tắc ứng viên có cờ | Chưa chứng minh production; giữ DEFAULT và ngân sách chưa xác minh |
| S_env, ρ | Vector VP, quy tắc phản ứng | Có thể lấy replay trong phạm vi mô tả; chưa có mô hình phản ứng thực | Giả định trong trò chơi | Không dùng tổng cuối làm tín hiệu tại đầu; không coi người ngoài cố định là toàn DAO hữu trí |
| A, N, vai trò | Tập người chơi | Không có nhãn động cơ trong nguồn | Giả định kịch bản | Không suy từ VP lớn, choice giống nhau hoặc mismatch |
| h, η_i | Hợp đồng; tiền≥0 | Chưa có bộ đề nghị hối lộ gắn sự kiện | Giả định, chưa định giá | Không dùng financial_records hoặc grant size thay tiền hối lộ |
| H_F, độ chia menu | Tập hữu hạn | Thiết kế phạm vi cân nhắc | Giả định lý thuyết | Chưa chọn bước tiền, không giả một mức nhỏ vô cùng thực thi được |
| b_A(t), lịch K_A | Tiền≥0 theo đồng | Chưa có ngân sách tác tử thật | Chưa quan sát, để biến | Treasury hoặc grant request không phải b_A |
| λ_k | χ_k/tiền, dương | Quy ước utility hoặc khảo sát/định giá riêng | Giả định, chưa định giá | Không đồng nhất utility giữa người chơi |
| V_A, V_i, B_A | χ của từng người; V có thể âm | Chưa có nguồn cardinal utility | Giả định lý thuyết | VP, grant hoặc kết quả vote không nhận diện payoff |
| d_i | χ_i, số thực | Hiệu V_i(0)−V_i(1) tại cùng h và x_-i | Đại lượng suy từ mô hình chưa định giá | Không phải một chi phí cố định luôn quan sát được; phụ thuộc phản ứng |
| f, C, D | χ_k; C,D≥0 | Nhóm chi phí theo 3.1.2; chưa có mức theo hợp đồng | Giả định hoặc dữ liệu cần bổ sung | Không tính η lần hai trong C; D cần sự kiện độc lập có căn cứ |
| Bộ kiểm chứng phiếu, bảo chứng | Quy tắc, deadline và quyền | Hub/raw cung cấp bằng chứng phiếu, không có bằng chứng hợp đồng E của mô hình | Giả định cơ chế E | Truy vấn API không tự thành kiểm chứng đáng tin cho một hợp đồng thanh toán |
| π_i | [0,1], có điều kiện nhận tiền khi làm đúng | Chưa có dữ liệu cam kết gắn sự kiện | Suy từ lượt chiến lược hoặc giả định có công bố | E lý tưởng đặt bằng 1 theo định nghĩa; P không được tự coi bằng 1 |
| μ_k, xác suất thực thi | Phân phối, [0,1] | Receipt hạn chế chưa đủ phân phối thực thi | Chưa nhận diện | Không dùng 76,54% làm xác suất; enacted không đủ xác nhận lợi ích |
| σ, α_i | Phân phối chiến lược | Nghiệm trò chơi có payoff giả định | Kết quả lý thuyết | Không phải xác suất hành vi được ước lượng từ dữ liệu |
| ε_i | χ_i≥0 | 3.1.1 giữ chưa định giá | Giả định hành vi, tách khỏi mốc Nash chính xác | Không âm thầm đặt bằng 0 như tham số ước lượng |

## 3. Các giả định đủ cho kết quả lý thuyết

G0. Số người chơi và menu hữu hạn; payoff hữu hạn. Các lựa chọn hợp lệ trong từng trò chơi con không rỗng. Đây là phạm vi phân tích, không khẳng định toàn cộng đồng hữu hạn theo đúng menu này.

G1. Quyền, choice và rule được cung cấp hợp lệ theo một proposal hoặc một ví dụ lý thuyết công bố. Không có tăng VP sau snapshot chỉ do trả tiền.

G2. Cấu trúc và payoff là thông tin chung trong mốc phân tích đầy đủ. Công khai đề nghị không tự làm G2 đúng ngoài thực tế.

G3. Trong E, bộ kiểm chứng và tài trợ đủ, cơ chế thực thi không cho A hủy đơn phương; chuyển giao phụ thuộc hành động cuối có hiệu lực, không phụ thuộc outcome chung. Không khẳng định G3 có sẵn tại Decentraland.

G4. Sau đề nghị, các người nhận hành động đồng thời. ρ mô tả người ngoài trước khi giải; kết quả là của trò chơi rút gọn. Trong định lý song phương, người ngoài giữ cố định.

G5. Nash chính xác là chuẩn so sánh với ε=0 trong tập chiến lược. Quy tắc giữ cơ sở tại hòa là một lựa chọn phản ứng; ε>0 cần nhãn xấp xỉ riêng.

G6. Trong định lý song phương tường minh, d>0 cố định theo η, lợi ích tác động g không đổi theo η và phí f≥0. Các điều kiện này không được áp tự động cho mọi mạng tác tử.

G7. Trong phân tích lời hứa không ràng buộc, không có tổn thất bội ước, lợi ích giữ lời hoặc ảnh hưởng tương lai ở lượt trả tiền. Nếu không giữ G7 thì phải giải lại hành vi trả tiền, không dùng kết luận π=0.

G8. Trong trường hợp trả trước, người nhận giữ tiền dù vote thế nào và không có nghĩa vụ mới ngoài các payoff đã định nghĩa. Quan hệ có đi có lại chưa được tự thêm vào utility.

G9. Trước khi so SPNE, nhánh không đề nghị cũng có tiếp diễn Nash σ0 để xác định a0. Không lấy một profile phiếu thực bất kỳ rồi gọi nó là một cân bằng.

Không có giả định nào ở đây được gắn nhãn tham số đã ước lượng. Minh họa hai người ở EQUILIBRIUM là cấu trúc ký hiệu giả định, không thêm ví hoặc phiếu vào dữ liệu.

## 4. Tính khả thi và kiểm chứng hành động

Tập hành động binary là một mô hình tối thiểu trong phạm vi cân nhắc, không phải tất cả hành động mà một ví có thể thực hiện. Khi có các choice, abstain, rút/thay phiếu hoặc quyền khác ngoài tập này, muốn kết luận Nash trên tập rộng phải thêm và kiểm mọi lệch tương ứng.

Quyền thay phiếu cần xác minh theo thời kỳ. Baseline hiện đọc một phiếu retained duy nhất cho mỗi ví–proposal và từ chối trùng khóa; không tự thực hiện giao thức thay phiếu. Mô-đun tương lai phải bỏ đóng góp cũ trước khi cộng phiếu mới hợp lệ, không gửi hai phiên bản vào tally rồi gọi là hai người.

Phiếu cuối có thể quan sát trong nguồn không chứng minh một hợp đồng có thể tự xác minh đúng phiếu, danh tính, deadline hoặc mọi phiên bản. Cần xác định thông điệp/chữ ký, thời gian hiệu lực và chốt bằng chứng, quyền kiểm chứng và xử lý tranh chấp. Chưa thiết kế hay triển khai hợp đồng hối lộ.

Với người trước đó không vote, mô hình lý thuyết có thể giả định một người có quyền đã xác minh. Dữ liệu hiện chưa có eligible universe; không suy người đó từ agents C hoặc members hiện tại. Nếu chưa có quyền, hành động thêm vote phải giữ cờ chưa xác minh.

## 5. Phân biệt quan sát và phản thực tế

Phiếu thực dùng để replay tally và bối cảnh, không xác nhận động cơ. Khi thay choice, việc tham gia hoặc phản ứng môi trường, đó là trạng thái phản thực tế có giả định.

S_jk cuối kỳ, Gini, top-k, danh sách người sẽ vote, status và thông tin thực thi tương lai không nằm trong I(t). Một ví dụ đầy đủ thông tin lý thuyết được phép cho người chơi biết các tham số của ví dụ; không dùng điều đó để tuyên bố người chơi lịch sử biết trước kết quả tương lai.

Giữ các split development trước năm 2022, validation năm 2022 và final lịch sử từ 2023. Những split hiện kiểm Baseline và một số lượng mô tả, chưa kiểm utility hay hành vi hối lộ. Nếu ước lượng sau, không dùng C chọn theo outcome hoặc holdout làm tập hiệu chỉnh rồi báo kiểm định độc lập.

## 6. Dữ liệu kinh tế không lấp được khoảng trống payoff

694 financial_records là công bố tài chính chưa được xác thực toàn bộ thanh toán; 1.118 grant_request có các phiên bản nguồn khác nhau. Không có trường nào được xác nhận là η, ngân sách của bên A hay lợi ích riêng B_A.

Các giới hạn ở DATA_ASSESSMENT 3.1.2 giữ nguyên: sổ lệnh chỉ là ảnh 17/11/2026; NFT/rental chưa đủ xác minh đồng/đơn vị; phí receipt không mặc định thuộc bên tấn công; không quy đổi toàn VP thành tiền MANA. Vì vậy chưa thể định giá một thỏa thuận lịch sử.

## 7. Điều kiện bổ sung trước khi lập trình hành vi

Cần chốt người chơi/quyền và tập lệch, menu và đơn vị tiền, lịch tài trợ và thanh toán, payoff từng bên, d_i theo trạng thái, ρ, thông tin, cách lựa chọn tiếp diễn khi nhiều NE và đối chứng σ0. Cần chốt có dùng Nash chính xác, ε-phản ứng hay một quy tắc học khác; không tráo giữa các khái niệm.

Đủ để lập hợp đồng logic cho chương trình sau. Chưa đủ tham số để chạy ABM thực nghiệm, chưa có xác suất chấp nhận hoặc lợi ích riêng được nhận diện.
