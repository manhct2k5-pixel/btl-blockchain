# Cơ sở và lựa chọn biến thể cho mục 4.2.2

## Ba cách tiếp cận

QV cổ điển cho phép chọn cường độ phiếu v với chi phí tín dụng c(v)=v². Nếu cùng ngân sách B_i dùng cho nhiều vấn đề r, cần ràng buộc Σ_r v_ir²≤B_i. Trường hợp buộc sử dụng hết chuyển thành đẳng thức. Tín dụng không mặc nhiên là tiền. Kết quả tối ưu trong lý thuyết phụ thuộc giả thiết hành vi và thông tin, không chứng minh cho dữ liệu DAO này. [Lalley và Weyl, 2018](https://www.aeaweb.org/articles?id=10.1257/pandp.20181002).

Dimitri nghiên cứu ngân sách từ stake, phân bổ qua các vòng nhị phân, sở thích và nguy cơ nhiều tài khoản. Đây là mô hình kinh tế có quyết định phân bổ, không phải phép đổi điểm tự động trên phiếu quan sát. Bài viết không cung cấp sở thích hay danh tính cho mẫu Decentraland. [Dimitri, 2022](https://www.mdpi.com/2078-2489/13/6/305).

Square-root weighting gán mỗi ví điểm sqrt(VP_i/u). Phép này nén chênh lệch giữa các ví cố định nhưng không tự tạo lựa chọn cường độ, ngân sách liên vấn đề hoặc cân bằng chiến lược.

## Đối chiếu Snapshot

Đã đọc [anti-whale](https://github.com/snapshot-labs/snapshot-docs/blob/1354a32a94cfa3b0613c2e8fc7e8c5725985fecf/user-guides/spaces/space-handbook/anti-whale.md) và [quadratic.ts](https://github.com/snapshot-labs/snapshot.js/blob/2c1198f5ead59cff427f2bd63cdb56336cdf351d/src/voting/quadratic.ts). Bản cố định và SHA-256 nằm trong SOURCE_MANIFEST.json và sources/.

Trong getScores, với trọng số khai báo a_ik, mã chuẩn hóa p_ik=a_ik/Σ_k a_ik; đóng góp sqrt(p_ik w_i); sau đó Q_k=(Σ_i sqrt(p_ik w_i))² và R_k=W Q_k/Σ_l Q_l, với W là tổng balance của phiếu hợp lệ. Choice map phải không âm, không rỗng và có phần tử dương. Choice vắng mặt đóng góp 0 qua xử lý NaN. Tỷ trọng khai báo luôn dùng toàn balance; không biểu diễn việc giữ lại một phần bằng cách giảm đồng loạt a. getScoresTotal lại cộng tất cả phiếu, còn getScores lọc hợp lệ. getScoresByStrategy có đường tính riêng, không được cộng lại vào tổng VP. Lớp này trả điểm, không quy định ACCEPTED hay thực thi.

Ví dụ tài liệu cho A=9, B=4+1+1 có tổng VP đúng là 15, điểm bình phương 9 và 16, điểm chuẩn hóa 5,4 và 9,6. Văn bản có chỗ ghi tổng 14 và số người không nhất quán. Công thức đối chiếu mã và phép cộng tay là căn cứ ở đây, không sao chép lỗi diễn giải. Đây là phiên bản đã truy cập, không chứng minh Snapshot lịch sử hay Decentraland từng triển khai nó.

## Quyết định trước khi tính outcome

Biến thể chính duy nhất: **WALLET_SQRT_SINGLE_CHOICE_V1**, tái trọng số căn VP theo ví, chọn một phương án và dùng toàn bộ tín dụng riêng cho đề xuất đó. Không triển khai Snapshot QV hay QV cổ điển đầy đủ.

Chọn biến thể vì phiếu hiện có chỉ chứa một choice và VP, không chứa phân bổ tín dụng, cường độ mong muốn hoặc ngân sách chung qua nhiều đề xuất. Giữ nguyên choice quan sát tránh tự bịa quyết định phân bổ. Khi diễn giải như trường hợp giới hạn của QV, đặt B_ij=VP_ij/u và v_ij=sqrt(B_ij) cho choice duy nhất. Việc luôn dùng hết B là giả định thiết kế, không suy ra từ tối ưu hữu trí.

Không mở rộng tập hành động 4.1.2 trong phép đối chứng cơ học. Nếu chuyển sang QV phân bổ, cần hành động vector, ràng buộc ngân sách, quy tắc phần dư và niềm tin mới. Tất cả đều ngoài triển khai hiện tại.

Nguồn đầu vào cần VP cuối đã đối soát, lựa chọn, snapshot/network, thời gian và provenance. Danh tính chủ ví, ngân sách tiền, sở thích và quyền production chưa xác minh vẫn chưa xác minh. Tham chiếu thiết kế định lượng ở QV_MECHANISM_DESIGN.md; thứ tự chuẩn bị nguồn được ghi trong prepare_qv.py, trước các mô-đun cơ chế.

## Công thức Snapshot đã kiểm từ nguồn

Đối chiếu [quadratic.ts tại commit cố định](https://github.com/snapshot-labs/snapshot.js/2c1198f5ead59cff427f2bd63cdb56336cdf351d/src/voting/quadratic.ts) cho thấy:

$$
a_{ik}=\frac{x_{ik}}{\sum_l x_{il}},\quad
R_k=\left(\sum_i\sqrt{a_{ik}w_i}\right)^2,\quad
Q_k=\left(\sum_{i\in valid}w_i\right)\frac{R_k}{\sum_lR_l}.
$$

Vector x là tỷ lệ tương đối, không là số tín dụng được trừ trực tiếp. Mọi vector hợp lệ có phần dương dùng toàn balance qua chuẩn hóa; không có số dư tín dụng tùy chọn trong getScores. Choice thiếu đóng góp 0; vector toàn 0 không hợp lệ. Tổng R bằng 0 trả tỷ lệ 0. getScoresTotal cộng cả phiếu chưa lọc, khác tổng dùng trong getScores nếu có phiếu không hợp lệ. getScoresByStrategy là lối tính khác; không được cộng lại vào getScores. Lớp này xuất điểm, không quyết định ACCEPTED/REJECTED; cần chính sách bên ngoài.

Tài liệu anti-whale minh họa cùng phép bình phương rồi chuẩn hóa nhưng có lỗi số học diễn đạt: ghi ba người dù liệt kê bốn, và ghi tổng 14 trong khi 9+4+1+1=15. Các điểm cuối 5,4 và 9,6 tương ứng tổng 15. Không dùng các lỗi đó làm chuẩn kiểm mã. [Bản tài liệu đã chốt](https://github.com/snapshot-labs/snapshot-docs/1354a32a94cfa3b0613c2e8fc7e8c5725985fecf/user-guides/spaces/space-handbook/anti-whale.md).

SOURCE_MANIFEST.json ghi commit, URL và SHA256; sources/ lưu hai bản nguồn. Phiên bản đối chiếu này không xác nhận runtime lịch sử Decentraland. Biến thể được chọn không tái tạo Snapshot QV: không bình phương tổng lựa chọn, không chuẩn hóa Q về VP, không cho phân bổ nhiều lựa chọn. Trong trường hợp một choice, thứ tự điểm S và S² giống nhau, nhưng tỷ lệ và điều kiện ngưỡng có thể khác; không suy tương đương toàn cơ chế.
