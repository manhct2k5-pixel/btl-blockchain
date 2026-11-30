# Giới hạn QC1 trước chia ví

M0: Y>N và Y≥T. QC1: Y>N và ΣYes min(VP_i,αT)≥T. Với quyền W có thể chia hoàn toàn, k ví đóng góp min(W,kαT); k≥ceil(W/(αT)) phục hồi toàn bộ đóng góp của chủ. Quyền đa số vẫn W. HHI ví giảm không chứng minh HHI chủ giảm.

Nếu tỷ lệ f của W không thể chuyển khỏi ví gốc, phần còn lại chia đều k ví cho đóng góp min(fW+(1−f)W/k,αT)+(k−1)min((1−f)W/k,αT). Khi k→∞ và T>0, giới hạn là min(fW,αT)+(1−f)W. f=1 giữ nguyên trần theo ví; f=0 cho phép khôi phục toàn W. Đây là giả định về quyền có thể chuyển trước snapshot, không phải ước lượng mạng ủy quyền lịch sử.

Chi phí c/ví mới, ngân sách B cùng chủ cho k≤1+floor(B/c); dữ liệu chưa nhận diện c/B bằng USD. Các tỷ số B/c=0,1,3,15,∞ là kịch bản. Không tạo VP/ngân sách mới do aliases; vô hạn là giới hạn lý thuyết, không giao dịch thật.

H3 V1 được giữ nguyên và báo song song. Với cùng cơ hội thêm Yes và baseline không attacker thất bại, QC1 pass là tập con của M0 nên “không tăng quá 5 điểm phần trăm” có thể đúng cơ học. Tiêu chí V2 mới đã đăng ký: giữ ≥80% phòng vệ một ví trong các mức k cho phép, chỉ khi phòng vệ một ví dương; mẫu số 0 ghi undefined. Sybil_Bounds_V2 báo 1.890 tổ hợp tham số, mỗi tổ hợp 15 tình huống phiếu tất định; đây không phải xác suất thao túng thực tế.

Trong kịch bản W≥T đủ đa số, không khóa quyền, không giới hạn ví/chi phí, chủ có thể tự đạt ngưỡng sau chia ví. Khi honest Yes không bị cắt, phần phòng vệ do cắt chủ đó có thể mất toàn bộ. Không khái quát rằng mọi outcome luôn trở về M0 nếu honest wallets vẫn bị cắt; giới hạn này phụ thuộc cấu hình. Không thể khẳng định một trần theo ví chống Sybil dưới mọi giả định không nhận diện.

