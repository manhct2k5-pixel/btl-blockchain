# 4.1. Đặc tả mô hình ABM theo tiêu chuẩn ODD

Mô hình được tổ chức theo bảy thành phần ODD cập nhật của [Grimm và cộng sự, 2020](https://www.jasss.org/23/2/7.html). Trong mục 4.1.1, nghiên cứu triển khai việc khởi tạo thực thể, nguồn lực, môi trường và dữ liệu, đồng thời giữ các phần hành vi chưa hoàn thành ở trạng thái dự kiến. Một bộ khởi tạo đã kiểm chứng chưa đồng nghĩa toàn bộ ABM đã được triển khai hoặc kiểm định.

## 4.1.1. Khởi tạo mạng lưới tác tử

### Quần thể và hai chế độ sử dụng

Kế thừa Chương 3, đơn vị quan sát là ví và đơn vị đề xuất là Snapshot ID. Một ví không mặc nhiên tương ứng một con người độc lập. Mô hình không nhận diện chủ thể thao túng từ mức VP, lựa chọn hoặc vị trí trong biểu quyết.

Bộ khởi tạo đọc lại dữ liệu và xác minh mẫu B binding gồm 1.023 đề xuất, 63.662 phiếu và 6.004 ví phân biệt. Mẫu C gồm 1.006 đề xuất và 5.921 ví được chọn có điều kiện nên không dùng thay quần thể chính. Giữ B binding còn bảo toàn 17 đề xuất ngoài C và bảy trường hợp không khớp nhãn quản trị đã nêu ở Chương 3.

Hai chế độ được tách vì có ý nghĩa thông tin khác nhau. Chế độ A tạo registry các ví từng xuất hiện và hàng đợi phiếu còn lưu để tái dựng hồi cứu. Danh sách đầy đủ chỉ có sau khi quan sát dữ liệu; nó không chứng minh đã dự báo ai sẽ tham gia. Chế độ B dùng cùng tập địa chỉ làm một quần thể kịch bản cố định, có nhãn giả định, nhưng không nhập lịch tham gia hay lựa chọn lịch sử. Khi chưa biết quyền của một ví đối với đề xuất, trạng thái đó được để chưa xác minh.

**Bảng 4.1. Quy mô khởi tạo mặc định**

| Chỉ tiêu | Chế độ A | Chế độ B |
| --- | ---: | ---: |
| Tác tử theo đơn vị ví | 6.004 | 6.004 |
| Môi trường đề xuất | 1.023 | 1.023 |
| Tài khoản nguồn lực chưa biết số dư | 6.004 | 6.004 |
| Phiếu đã đưa vào trạng thái đầu | 0 | 0 |
| Phiếu giữ lại trong hàng đợi bộ kiểm | 63.662 | 0 |
| Cạnh delegation lịch sử đủ chuẩn được nhập | 0 | 0 |
| Cạnh ảnh hưởng được nhập | 0 | 0 |

Nguồn: outputs/SUMMARY.json của bộ khởi tạo. Đơn vị là số thực thể, tài khoản, phiếu hoặc cạnh theo từng hàng. Số 0 biểu thị trạng thái rỗng hoặc không nhập được quan hệ đủ chuẩn, không phải khẳng định ngoài thực tế không có quan hệ.

### Cấu trúc tác tử và quan hệ

Mỗi ví có một thực thể toàn cục. VP, component và lựa chọn thuộc trạng thái riêng theo từng đề xuất, vì cùng ví có thể có trọng số khác nhau giữa các snapshot. Các trạng thái cặp được tạo khi cần. Ban đầu, khi chưa có phiếu hoặc khai báo VP kịch bản, truy vấn một cặp trả về lựa chọn rỗng, VP chưa biết và quyền chưa xác minh; không tự gán trọng số bằng không.

Ba loại quan hệ được giữ riêng. Quan hệ ví–đề xuất có thể xác định từ 63.662 phiếu giữ lại nhưng là cấu trúc hồi cứu phục vụ kiểm. Quan hệ delegation cần bằng chứng lịch sử và thời gian hiệu lực; 1.451 quan sát delegation hiện tại không được chuyển thành mạng năm 2021–2023. Quan hệ ảnh hưởng hoặc phối hợp chưa có nguồn đáng tin, nên không suy từ việc hai ví chọn giống nhau.

Mô hình tối thiểu vì vậy không có mạng xã hội tường minh. Tác tử tương tác qua môi trường biểu quyết chung. Cách thiết kế này cho phép kiểm cơ học của hệ thống mà chưa áp đặt một mạng phối hợp không có chứng cứ. Nếu bổ sung mạng tổng hợp sau này, cấu trúc, tham số và nguồn ngẫu nhiên phải được công bố như giả định riêng.

### Nguồn lực và trạng thái ban đầu

Mỗi tài khoản nguồn lực được quản lý theo một mã chủ thể mô hình. Mặc định số dư tiền, sở thích và tham số lợi ích đều chưa biết. Nếu kịch bản khai báo nhiều ví cùng chủ thể, chúng cùng trỏ tới một tài khoản thay vì được cấp lại ngân sách. Cách chia tài khoản mặc định chỉ là tổ chức dữ liệu, không xác nhận các ví khác chủ.

VP của phiếu được giữ theo giá trị Total VP đã ghi nhận. Các component nối với strategy của đúng proposal để giải thích nguồn điểm, không cộng thêm vào Total VP. Chế độ B chỉ nhận VP hoặc ngân sách khi chúng được khai báo rõ trong cấu hình; dữ liệu giả định không tự trở thành bằng chứng quyền hợp lệ.

Môi trường từng đề xuất giữ danh sách lựa chọn, thời gian, snapshot, ngưỡng và Governance ứng viên. Các cờ DEFAULT, deployment, mismatch, lớp ngân sách và điều chỉnh thủ công được giữ riêng cho kiểm toán. Mạng chính có tham chiếu block từ metadata; mạng phụ chưa có mapping đã kiểm để trống, không dùng số block của mạng chính thay thế. Kết quả biểu quyết và thực thi tiếp tục là hai trạng thái khác nhau.

### Thời gian và giới hạn thông tin

Đồng hồ bắt đầu tại start sớm nhất của tập chọn. Trước một lượt ở giây t, chỉ các phiếu giữ lại có thời điểm nhỏ hơn t đã được cập nhật. Tất cả phiếu cùng giây được xử lý một lô, không dùng thứ tự dòng để tạo lợi thế thông tin. Trạng thái đầu của các đề xuất không được nạp tổng cuối hoặc lựa chọn tương lai.

Thông tin tác tử được cung cấp qua một giao diện riêng. Trước start, proposal chưa được giao diện này công bố. Khi mở, lựa chọn và cửa sổ được cung cấp theo giả định thời gian công khai đã gắn nhãn; threshold chưa tự đưa cho tác tử nếu thiếu căn cứ thời điểm biết. Archive đầy đủ, danh sách người sẽ vote, phiếu người khác, outcome cuối và thống kê tập trung không thuộc thông tin quyết định mặc định.

Việc tách giao diện là yêu cầu đối với mã luật hành vi sau này, không phải một cơ chế bảo mật chống truy cập nội bộ Python. Bộ kiểm có thể đọc dữ liệu hậu nghiệm để đối chiếu, còn tác tử không được dùng cùng dữ liệu như kiến thức trước quyết định.

### Kiểm chứng và chuyển tiếp

Bộ kiểm phát lại 63.662 phiếu còn lưu và thu được đúng vector VP, số phiếu cùng outcome ứng viên của Baseline trên 1.023/1.023 đề xuất. Giữ nguyên bảy sai khác với trạng thái chính thức, 49 khoảng trống DEFAULT và 10 cờ ngân sách. Kết quả này kiểm cơ học replay, không chứng minh production hoặc khôi phục đầy đủ lịch thay phiếu.

33 bài kiểm thử đạt cho các điều kiện danh tính, VP, choice, thời gian, network, nguồn lực chung, thông tin và tái lập. Chạy lại với mạng bị chặn tạo 17 tệp giống từng byte. Không sử dụng số ngẫu nhiên; seed chỉ được lưu để quản lý cấu hình, chưa đại diện các lần thử độc lập.

Khung khởi tạo đủ để chuyển sang đặc tả 4.1.2. Trước khi chạy hành vi cần chốt quần thể và quyền VP, utility, ngân sách, tập hành động, thông tin quan sát được và cam kết thanh toán nếu có. Những tham số này chưa được suy từ việc một ví từng bỏ phiếu. Phần khởi tạo không tạo kết quả hối lộ, tấn công, Monte Carlo hoặc hiệu năng phòng thủ.

Tài liệu phương pháp: Grimm, V. và cộng sự (2020). *The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism*. JASSS, 23(2), 7. DOI: 10.18564/jasss.4259. Chi tiết dữ liệu, mã và bằng chứng kiểm tra đi kèm INPUT_DATA_CONTRACT, STATE_VARIABLES và INITIALIZATION_VALIDATION.
