# 4.5. Xây dựng công cụ DAO Risk Simulator

## 4.5.1. Mục tiêu và phạm vi

DAO Risk Simulator được xây dựng nhằm chuyển các mô hình và quy trình kiểm chứng của nghiên cứu thành một công cụ tương tác phục vụ khám phá giả định. Người sử dụng có thể lựa chọn tình huống, thay đổi nguồn lực và điều kiện thông tin, thực thi mô hình tác tử rồi đối chiếu kết quả giữa các cơ chế biểu quyết. Công cụ giúp trình bày mối liên hệ giữa tham số, hành vi và outcome mà không yêu cầu người xem trực tiếp sửa mã nguồn.

Ứng dụng phân biệt bốn lớp bằng chứng. Dữ liệu lịch sử phản ánh metadata và các phiếu được lưu lại. Kết quả tính lại là tally và outcome theo Baseline với những giới hạn về phiên bản quy tắc đã công bố. Kết quả phản thực tế áp dụng quy tắc trọng số giả định lên phiếu quan sát. Kết quả tổng hợp được tạo từ một quần thể và điều kiện hành vi khai báo. Việc đặt các lớp này cạnh nhau nhằm hỗ trợ giải thích, không biến tần suất mô phỏng thành tỷ lệ gian lận lịch sử.

Phạm vi lịch sử gồm 1.023 đề xuất binding, 63.662 phiếu và 6.004 ví từng tham gia. Trong đó 943 đề xuất đủ điều kiện cho đối chứng cơ học QV/Capping. Ứng dụng giữ cờ thiếu bằng chứng về quyền, quy tắc, triển khai và thực thi quản trị; không coi ví là người đã xác minh hoặc nhận diện các ví quan sát là tác nhân thao túng.

## 4.5.2. Kiến trúc và công nghệ

Phiên bản đầu sử dụng Streamlit chạy cục bộ trên Python. Lựa chọn này phù hợp với repository hiện có và cho phép gọi trực tiếp các module nghiên cứu. pandas hỗ trợ bảng và lọc dữ liệu, Plotly hiển thị đồ thị từ kết quả mô hình, pytest và Streamlit AppTest phục vụ kiểm chứng tự động. Ứng dụng khởi động bằng một lệnh và chỉ lắng nghe trên máy cục bộ theo hướng dẫn mặc định.

Kiến trúc gồm ba lớp. Lớp mô hình giữ nguyên các hàm lợi ích, luật hành vi, sổ nguồn lực và chính sách tính phiếu đã phát triển. Lớp dịch vụ kiểm tra request, tạo thế giới, chuyển tham số, gọi mô hình và chuẩn hóa đầu ra. Lớp giao diện tiếp nhận thao tác, trình bày bảng, đồ thị và thông báo. Cách tách này tránh viết lại thuật toán outcome trong giao diện hoặc dùng một công thức JavaScript đơn giản hóa thay cho Python đã kiểm toán.

Một lượt mô phỏng đi từ service đến wrapper quyền thông tin 4.4 V2, driver 4.3 và lõi attack_core. Lõi này tái sử dụng utility và các chính sách 4.2. Mỗi kết quả ghi phiên bản, nguồn/hợp đồng, seed, hash đầu vào và fingerprint mã. Thời gian thực thi phần mềm được đo bằng đồng hồ hiệu năng và tách khỏi thời gian hành động trong lịch sự kiện mô phỏng.

## 4.5.3. Quy trình tương tác

Giao diện tiếng Việt có sáu khu vực. Tổng quan giới thiệu phạm vi, nguồn và trạng thái kiểm thử. Dữ liệu DAO cung cấp bộ lọc, lựa chọn đề xuất, phân bố VP, outcome tính lại, trạng thái quan sát và các cờ bất định. Cấu hình và thực thi cho phép chọn mẫu tổng hợp, kiểm tra request rồi bấm chạy. So sánh cơ chế giữ chung trạng thái nguồn cho các policy tương thích. Độ nhạy tách tái trọng số Type A và tái mô phỏng Type B. Tái lập và xuất cho phép lưu, nhập lại cấu hình và tải báo cáo.

Các điều khiển cơ bản gồm tổng VP và phân bố của nguồn tổng hợp, số ví SPLIT, ngân sách TEST_COIN, trần theo ví, seed, lịch snapshot/hành động và những chi phí utility đã được module chấp nhận. Những mặc định là giả định của bộ sinh 4.3, không phải tham số được suy ra từ động cơ ví thật. JSON đầy đủ cho phép điều chỉnh thêm những trường hợp lệ của hợp đồng, chẳng hạn beliefs và lịch sử khóa từng ví, nhưng không tự bổ sung dữ liệu thiếu.

Mô hình chỉ chạy khi người dùng bấm nút. Thay một điều khiển không tự kích hoạt Monte Carlo lớn. Batch được giới hạn 1–30 world và chạy tuần tự với tiến trình thật; lưới Type B có 2–8 giá trị được thực thi riêng. Không có cache đầu ra mô hình. Kết quả giữ trong phiên bị loại khi cấu hình hoặc fingerprint thay đổi, tránh hiển thị kết quả cũ như thể ứng với tham số mới.

## 4.5.4. So sánh cơ chế và điều kiện thông tin

TW, QV và Capping được đánh giá trên cùng nguồn VP, quần thể, quyền, sở thích và lịch sự kiện. Chỉ cơ chế trọng số thay đổi giữa các bản sao cấu hình. QV được chú thích là biến thể căn bậc hai theo ví, không làm tròn xuống và không đại diện toàn bộ QV cổ điển. Capping là trần theo ví, không phải trần theo chủ thể. Bảng đối chiếu trình bày outcomes hai nhánh, eligible, attempted, policy success, chi phí theo đơn vị và mức tập trung. Chênh lệch được tính bằng cặp world tương ứng, không coi các cơ chế trên cùng world là mẫu độc lập.

Vote-Escrow sử dụng nhóm riêng có MANA và lịch sử khóa được khai báo. Người sử dụng điều chỉnh lượng nguồn theo hệ số, tỷ lệ tài sản khóa và thời gian còn lại khả thi tại snapshot. Giao diện hiển thị amount, thời điểm kết thúc và số giây còn lại thực tế. VE không được đưa vào một bảng xếp hạng chung khi nguồn quyền không tương thích với nhóm VP. Các sự kiện tương lai không được dùng để làm thay đổi snapshot đã chốt.

Đối với SPLIT nhắm proposal, chọn nhãn informed chưa đủ để hành động. Người dùng phải cấp grant ngoại sinh; validator kiểm actor, vai trò, nguồn quyền, nội dung kế hoạch và thứ tự các mốc thời gian. Quyền này được ghi rõ là một tiền đề tổng hợp, không phải bằng chứng proposer thật biết trước. Không có thông tin trước thì kế hoạch nhắm proposal bị chặn; phân bổ tổng quát chưa nhắm proposal vẫn được ghi NOT_READY vì hành vi đó chưa triển khai. Nhánh BLOCKED yêu cầu một quy tắc cấm cụ thể thay vì suy ra tính bất khả thi chỉ từ tên nhãn.

Type A kế thừa vector và bootstrap đã kiểm toán của 4.4, nên không được gọi là một thế giới mới vừa mô phỏng. Điểm giao QV–TW 2,9056% được trình bày cùng giới hạn chỉ 75,65% bootstrap có nghiệm trong miền [0,1]. Ứng dụng không sử dụng khoảng hẹp đã bị loại hoặc khẳng định đảo thứ tự chắc chắn tại 2,91%. Type B gọi lại module cho từng giá trị, không nội suy điểm chưa chạy.

## 4.5.5. Kiểm chứng và tái lập

Kiểm chứng tự động đạt 505/505 bài, gồm 62 kiểm thử mới của ứng dụng và 443 bài hồi quy. Các phạm vi được chạy bằng tiến trình mới, có thu thập bài kiểm tra thực tế, không skip và kiểm hash nguồn trước/sau. Đối chiếu service với lời gọi trực tiếp wrapper gốc cho cùng điểm theo lựa chọn và policy success. Những kiểm tra khác bao phủ số không hữu hạn, cap sai, grant thiếu hoặc sai thời gian, bảo toàn VP/tiền, không đọc khóa tương lai, mẫu số 0 và kết quả phiên lỗi thời.

Các trạng thái INFEASIBLE, NOT_READY, DECLINED, ATTEMPTED_SUCCESS, ATTEMPTED_FAILURE và outcome chưa xác định được giữ riêng. Không thực hiện hành động không bị báo là tấn công thất bại. Tỷ lệ với mẫu số 0 hiển thị Không xác định; chi phí USD và thực thi quản trị thực tế không biết được giữ trống thay vì gán 0 hoặc False.

Năm demo hoạt động bao gồm TW với quyền không đồng đều, QV khi chia nguồn cố định, Capping theo trần, VE theo amount/thời gian và quyền thông tin SPLIT. Mỗi demo có cấu hình, kỳ vọng kiểm tra, đầu ra thực thi và giới hạn. Các trường hợp này được chọn để minh họa, không được dùng làm mẫu ước lượng rủi ro ngẫu nhiên. Ứng dụng cũng đã khởi động và được thao tác thực tế trên trình duyệt, với ảnh desktop và mobile lưu trong hồ sơ.

Kết quả có thể xuất thành JSON cấu hình, CSV từng lượt và tổng hợp, manifest, báo cáo ngắn và SVG. Nhập lại JSON hợp lệ tạo cùng đầu ra khoa học với cùng seed/cấu hình. Timing phần mềm có thể khác. Manifest batch/lưới giữ toàn bộ request để kiểm toán; phiên bản hiện chưa có nút nhập nguyên manifest để chạy lại cả nhóm. SHA-256 xác nhận 1.854 tệp nghiên cứu đã có không thay đổi sau tích hợp.

## 4.5.6. Giới hạn sử dụng

Công cụ đã đủ cho trình diễn và khám phá các giả định trong phạm vi mô hình. Nó không phải hệ thống giám sát thời gian thực, không kết nối ví, không gửi giao dịch và không tạo một điểm rủi ro 0–100 thiếu căn cứ. Các mô hình hành vi, quyền thông tin và nguồn lực vẫn phụ thuộc đặc tả tổng hợp. Một phần hành vi như phân bổ tổng quát hoặc khoản vay nắm giữ chưa có hợp đồng đầy đủ được hiển thị chưa khả dụng, không thay bằng kết quả giả.

Kết quả so sánh chỉ có ý nghĩa trong quần thể và điều kiện đối chứng tương thích. Thành công của phần mềm và số bài kiểm thử không xác nhận rằng tần suất mô phỏng bằng xác suất DAO bị thao túng ngoài thực tế. Ứng dụng vì vậy được sử dụng như công cụ nghiên cứu có khả năng tái lập, cùng các giới hạn và nguồn bằng chứng được công bố.
