# Đặc tả cơ chế và quy tắc kết quả

## Trọng số, ngân sách và đơn vị

Với mỗi ví i trong đề xuất j, w_ij là Total VP cuối của nguồn, u=1 VP là mốc cố định. Tín dụng giả định B_ij=w_ij/u không có đơn vị. Phiếu chọn duy nhất c_ij được gán:

$$
v_{ij}=\sqrt{B_{ij}},\qquad
S_{jk}=\sum_{i:c_{ij}=k}v_{ij}.
$$

Điểm được gọi SQRT_CREDIT_POINT. Số 0 tạo 0 điểm, vẫn đếm phiếu cuối lịch sử hợp lệ. Không làm tròn số phiếu xuống nguyên. Không bình phương S, không chuẩn hóa về tổng VP, không đổi sang USD. Mỗi đề xuất có ngân sách tín dụng riêng; không tiêu hao VP gốc hoặc số dư tiền của tác tử. Đây không phải mô hình tài sản dùng chung có thể chi qua nhiều đề xuất.

Không cộng components vào Total VP; không cộng delegation lần nữa. Khi tồn tại nhiều ví cùng chủ, biến thể hiện tại vẫn tính theo từng ví và không chống Sybil. Thay mốc u chung dương sẽ nhân mọi điểm với cùng hệ số nên không đổi dấu chênh lệch nhị phân theo chính sách này, nhưng thay cách ghi đơn vị và số điểm. Phiên bản mã từ chối mốc khác 1 VP để tránh đổi thang ngầm.

## OutcomePolicy riêng

HYPOTHETICAL_BINARY_STRICT_SCORE_MAJORITY_NO_QUORUM_V1 là **quy tắc thử nghiệm**, chưa phải chính sách DAO được xác minh. Trên proposal đủ điều kiện:

$$
\mathrm{ACCEPTED}\iff S_{\mathrm{Yes}}-S_{\mathrm{No}}>0.
$$

Chênh lệch bằng 0, không phiếu hoặc toàn VP 0 đều REJECTED. Không có quorum tuyệt đối. Tham số threshold của giao diện được đặt tường minh bằng 0 điểm chênh lệch, không nhận ngưỡng VP thắng cũ. Chính sách không suy outcome thành thực thi. winner_label ở kết quả từ chối là nhãn No theo trạng thái quyết định, không chứng minh một bên dẫn điểm duy nhất khi hòa.

Chỉ đánh giá metadata có đúng Yes, No theo thứ tự sau chuẩn hóa khoảng trắng/chữ hoa, và họ ứng viên threshold, invalid_votes hoặc invalid_scores. Các họ đặc biệt early/abstain và lựa chọn thứ ba được giữ UNASSESSED_SEMANTICS. Bộ lọc không nhận điểm hay nhãn chính thức làm đầu vào. Dù Yes/No có thể đọc được, vẫn loại các họ đặc biệt để không che lấp khác biệt lịch sử. Không loại theo mức thuận lợi cho QV.

So sánh với outcome lịch sử thay **cả trọng số lẫn quy tắc kết quả**. Do đó bảng còn có token_same_new_outcome_policy: VP gốc được đánh giá theo cùng đa số nghiêm ngặt mới. So QV với đối chứng này chỉ tách tác động thay trọng số trên phiếu cố định trong tập đủ điều kiện; không phải phân tích độ nhạy hay kiểm định nhân quả.

## Tích hợp giao diện và trạng thái phiếu

WalletSqrt thực hiện WeightPolicy; StrictBinaryScoreMajority thực hiện OutcomePolicy; QVBox kế thừa BallotBox cũ. HistoricalGovernance vẫn từ chối trọng số QV. Chỉ các số hiển thị không đủ cho một quyết định được chứng nhận: evaluate của policy trả trạng thái cần chứng nhận; certify dùng VP gốc chính xác và được QVBox gọi sau khi kiểm dữ liệu.

Các kiểm proposal, choice, network/block, provenance, cửa sổ thời gian, một trạng thái cuối mỗi ví, phiên bản phiếu và commit nguyên tử được giữ. Không đọc nhãn chính thức để chọn chính sách. Historical retained không tự tái tạo lịch thay phiếu; trùng bị từ chối. Scenario chỉ thay khi caller cho phép, phiên bản mới hơn và không đổi VP/components. Tầng hành vi cũ đã kiểm quyền thay trước khi chuyển sang bộ tính điểm.

Để hỗ trợ số thập phân kịch bản dài hơn 120 chữ số, QVBox kiểm tổng components bằng Fraction trên giá trị gốc, sau đó tái sử dụng kiểm metadata/quyền của lớp cha bằng bản sao zero. Không thay phiếu lưu, không bỏ kiểm component và không sửa lớp cha. VP nguồn tổng hợp lại chính xác bằng hữu tỷ.

## Sai số và biên

Điểm hiển thị dùng Decimal 100 chữ số có nghĩa, tổng bằng ngữ cảnh 120. Chỉ số phân bố xuất 40 chữ số sau chuyển đổi, mô tả gần đúng trên các trọng số đã tính. Không dùng điểm hiển thị hoặc Gini để quyết định kết quả.

Để so dấu Σ_i σ_i sqrt(w_i/u), mã dùng khoảng hữu tỷ từ integer isqrt trên lưới 10^-d, với d lần lượt 40, 80, 160, 320. Khoảng dưới/dưới và trên/trên được cộng theo dấu chính xác. Chỉ kết luận thắng/thua khi khoảng không chứa 0; căn hữu tỷ hoặc các căn tỷ lệ triệt tiêu cho phép chứng minh hòa đúng. Nếu vẫn chưa chứng minh được, trả UNASSESSED_NUMERIC. Không có epsilon coi số nhỏ là 0. numeric_certificate_json ghi phương pháp và độ sâu; có thể tính lại từ phiếu nguồn. Đã kiểm trường hợp điểm hiển thị hòa nhưng VP gốc khác ở chữ số 120 và trường hợp chưa thể quyết định ở giới hạn đã khai báo.

## Chỉ tiêu

Hai phân bố có cùng tập ví có phiếu cuối trong một đề xuất, bao gồm VP 0: một trên raw VP, một trên sqrt(VP/u). Gini dùng tổng chênh lệch trên tổng trọng số và HHI=Σ_i(s_i/Σ_l s_l)², đều không đơn vị. Tổng 0 khiến các chỉ tiêu tập trung không xác định và để trống. Phân vị nội suy tuyến tính; top-k dùng k ví lớn nhất hoặc toàn bộ nếu ít hơn k. Không gộp VP qua các snapshot thành tài sản một thời điểm. Các phân bố không đại diện eligible universe hoặc chủ thể kinh tế.
