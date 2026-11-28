# Kiểm thử đã thực hiện

Nguồn có thể kiểm lại: VERIFICATION.json và năm tệp *_LOG.txt. Đã chạy thành công **190 bài**, không lỗi hoặc thất bại:

| Bộ kiểm | Số bài |
| --- | ---: |
| QV mới | 32 |
| Khởi tạo 4.1.1 | 33 |
| Hành vi 4.1.2 | 49 |
| Token-Weighted 4.2.1 | 31 |
| Baseline chuẩn bị dữ liệu | 45 |

32 bài QV bao phủ đủ 18 nhóm được yêu cầu:

| Nhóm | Bằng chứng tiêu biểu |
| --- | --- |
| VP 0 và không phiếu | zero_vp_and_empty, chỉ số tập trung trống |
| Một ví | 81 VP → 9 điểm |
| Hai ví bằng nhau | 25 và 25 → hòa 5 và 5 |
| VP chênh lệch | 1.000.000 và 1 → 1.000 và 1 |
| Nhiều lựa chọn | Tính đúng điểm, không gán outcome nhị phân |
| Tổng và chuẩn hóa | 9,4,1,1 → raw 15, tổng căn 7; không back-scaling |
| Thập phân | 0,04 và 0,09 → 0,2 và 0,3 |
| Hòa sau biến đổi | 4 so với 1+1; sqrt(8) so với 2sqrt(2) |
| Hai phía biên | So dấu chính xác; khác ở chữ số 120 vẫn quyết định đúng |
| Thay phiếu | Điểm chuyển lựa chọn, count/VP không tăng |
| Phiếu trùng | Từ chối batch nguyên tử, không thay lịch sử ngầm |
| Sai đầu vào | Âm, NaN, Infinity, float và đơn vị/mốc khác bị từ chối |
| Chia ví | 100 so với 4×25, total VP giữ 244 và outcome đổi |
| Nguồn VP/delegation | Không cộng component lại, từ chối component sai |
| Không nhìn tương lai | Reject commit/evaluate trước ballot time, giữ views hành vi |
| Governance không tương thích | Không nhận threshold VP cũ hoặc HistoricalGovernance với QV |
| Tái lập | Cùng nguồn và thứ tự đảo cho cùng kết quả |
| Bảo toàn dữ liệu cũ | SHA256 của 1.442 tệp cũ khớp |

Các bài bổ sung kiểm khoảng căn hữu tỷ, trường hợp vượt giới hạn chính xác phải UNASSESSED_NUMERIC, snapshot/network, không tự chứng nhận quyền production, chỉ số Gini/HHI với đáp số tay và đối chứng chung chính sách.

Hai lần tính lịch sử đầy đủ chạy khi socket mạng bị chặn. Chín tệp kết quả trong RESULT_MANIFEST.json giống byte giữa lần chính và replay/. Cả 1.023 tally VP gốc và số phiếu khớp Baseline; 943 dòng đánh giá, 80 dòng loại đúng tiêu chí, không có NUMERIC_UNRESOLVED trong lịch sử.

Fixture hành vi có chín quyết định, một replacement, views/log khớp bản đóng băng 4.1.2. Đây không là kiểm định hành vi ngoài mẫu hoặc phản ứng chiến lược QV.

Kiểm thử sát biên phát hiện hạn chế cộng components bằng ngữ cảnh 120 chữ số của lớp cha đối với số kịch bản dài bất thường. Đã bổ sung kiểm hữu tỷ ở lớp QV, giữ nguyên mọi tệp/test cũ; sau sửa cả 190 bài đều đạt. Không sửa test cũ để che lỗi.

Các kiểm này xác nhận công thức giới hạn, xử lý dữ liệu, invariants và tái lập trong phạm vi nguồn. Không chứng nhận production Snapshot, nhận dạng chủ ví hoặc hiệu quả chống thao túng.
