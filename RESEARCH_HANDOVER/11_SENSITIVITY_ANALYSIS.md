# Phân tích độ nhạy

Tám nhánh mỗi nhánh đầy đủ ma trận: participation .4/.9; reaction 0/.3; whale cutoff .2/.5; rounds 12/48. Các thông số khác giữ nguyên, cùng seed để so sánh. Bảng Sensitivity_Analysis ghi dominance, normal_pass, manipulation và chênh lệch so M0 trong chính nhánh đó. Không dùng baseline MAIN khi thay hành vi nhánh sensitivity.

Whale cutoff cao hơn thị phần chủ lớn nhất làm tỷ lệ whale bằng 0 theo định nghĩa, không phải đã bảo vệ thành công; relative reduction null nếu M0=0. reaction=0 vẫn còn phản hồi learning theo outcome kỳ trước; không gọi là toàn bộ hành vi cố định. Với fixed ballots structural stress mới có điều kiện thích hợp để áp định lý subset.

Margin_Sensitivity khảo sát H1=.1/.2/.3; H2/H3=.025/.05/.1 bằng CI đã có, là quyết định khám phá. Seed_Sensitivity so prefix 25 với toàn bộ 50, không phải replicate độc lập. Hình 15 cho nhánh medium/k1; full CSV mới là kết quả đầy đủ. Phân tích theo proposal type/giai đoạn lịch sử chỉ có ở dữ liệu quan sát và replay; mô hình chưa nhận diện hành vi theo từng regime nên chưa thể kết luận tính bền xuyên giai đoạn. Tăng số vòng không đồng nghĩa tăng số seed độc lập.

Kết luận cấu trúc bền: QC1 không cắt quyền đa số; trần ví có thể bị pha loãng bằng aliases; HHI ví khác HHI chủ. Miền α đáp ứng phụ thuộc tập trung, turnout, phản ứng và giới hạn hoạt động; không ngoại suy các ô meets sang toàn DAO.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
