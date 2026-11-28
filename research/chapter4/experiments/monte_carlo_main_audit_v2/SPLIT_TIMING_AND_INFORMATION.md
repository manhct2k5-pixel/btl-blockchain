# KIỂM TOÁN ĐIỀU KIỆN THÔNG TIN VÀ QUAN HỆ THỜI GIAN CỦA KỊCH BẢN SPLIT

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Tài liệu:** Báo cáo kiểm toán phương pháp luận về môi trường thông tin và tính hợp lệ của kịch bản phân tách ví Sybil (SPLIT).

---

## 1. PHÁT HIỆN KIỂM TOÁN VỀ TRỤC THỜI GIAN SPLIT

Trong đợt thực thi Monte Carlo Cấp A, cấu hình kịch bản phân tách ví Sybil (SPLIT) tại [main_generator.py](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/main_generator.py) được thiết lập với các mốc thời gian:

- $t = g - 3$: `published_at` (kế hoạch phân tách ví được chuẩn bị).
- $t = g - 2$: `decision_at` (tác tử quyết định thực thi phân tách ví).
- $t = g - 1$: `allocation_at` (giao dịch chuyển token sang các ví phụ hoàn tất trên sổ cái).
- $t = g$: `snapshot_time` (hệ thống quản trị chốt số dư cấp quyền biểu quyết).
- $t = g + 10$: `proposal.created` (đề xuất được chính thức tạo lập trên hệ thống Snapshot).
- $t = g + 20$: `proposal.start` (thời điểm mở cổng bỏ phiếu).
- $t = g + 100$: `proposal.end` (thời điểm đóng cổng bỏ phiếu).

### Vấn đề phương pháp luận được phát hiện:
Tại thời điểm tác tử ra quyết định ($t = g - 2$), đề xuất cụ thể chưa tồn tại trên hệ thống quản trị ($t_{\text{created}} = g + 10$). Tuy nhiên, kịch bản lại khai báo sẵn:
- `target_choice = 1 (Yes)`
- `target_outcome = ACCEPTED`
- Hàm thỏa dụng ra quyết định tại $g - 2$ so sánh $\Delta U = U(\text{act}) - U(\text{keep})$, trong đó $U(\text{act})$ tính toán dựa trên `attacker_benefit` (lợi ích nếu đề xuất cụ thể đó được thông qua) và `attacker_belief_act` (kỳ vọng đề xuất đó được chấp thuận).

Điều này đặt ra câu hỏi nghiêm ngặt: **Liệu tác tử có đang sử dụng thông tin tương lai về một đề xuất chưa được tạo để ra quyết định phân bổ tài sản hay không?**

---

## 2. TRẢ LỜI SÁU CÂU HỎI KIỂM TOÁN THÔNG TIN

### 2.1. Tác tử có thể biết những thông tin nào ở thời điểm $g - 2$?
Ở thời điểm $g - 2$, đề xuất chưa xuất hiện công khai trên giao diện quản trị của DAO. Một cử tri thông thường ngoài cộng đồng (outside voter) chỉ quan sát được trạng thái số dư token của các ví và các đề xuất đã công bố trước đó, hoàn toàn không thể biết định danh hoặc nội dung chi tiết của một đề xuất sẽ xuất hiện sau đó 12 giây mô phỏng.

### 2.2. Tác tử có thực sự biết nội dung đề xuất chưa được tạo?
Một tác tử thông thường không thể biết nội dung tương lai. Tác tử chỉ có thể biết trước nội dung biểu quyết nếu tác tử đó nằm trong nhóm nội bộ (Insider) hoặc chính là **người khởi tạo đề xuất (Proposer)** đang trong giai đoạn hoàn thiện đề xuất trước khi bấm nút công bố.

### 2.3. Việc chọn mục tiêu Yes có phải thông tin ngoại sinh của người thiết kế mô phỏng?
Đúng. Trong khung thử nghiệm Cấp A, `target_choice = Yes` và `target_outcome = ACCEPTED` là tham số ngoại sinh do người làm thí nghiệm thiết lập cố định trong [MC_MAIN_CONTRACT.json](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/MC_MAIN_CONTRACT.json) nhằm mục đích kiểm tra khả năng lật ngược kết quả của cơ chế phòng thủ. Người thiết kế mô phỏng đã giả định tác tử có động cơ thúc đẩy một đề xuất cụ thể được thông qua.

### 2.4. Việc chia ví có thể được quyết định mà không cần biết một proposal cụ thể không?
Có thể. Trong các hệ thống sử dụng luật biểu quyết phi tuyến tính như Quadratic Voting hoặc Capping, bất kỳ cá voi nào nắm giữ lượng lớn token đều có động cơ tự nhiên để phân tán tài sản sang nhiều ví phụ như một chiến lược cấu trúc danh mục tổng quát (Portfolio structuring). Hành vi này mang lại lợi thế quyền lực dự phòng cho mọi cuộc bỏ phiếu tương lai mà không cần nhắm vào một đề xuất cụ thể nào.

Tuy nhiên, trong mô hình toán học của hàm `attack_core.py`, quyết định chia ví tại $g - 2$ lại gắn liền với giá trị thỏa dụng của đề xuất hiện hành (`attacker_benefit`). Do đó, mô hình hiện tại không thuần túy là cơ cấu vốn dài hạn, mà gắn với một đề xuất xác định.

### 2.5. Phân biệt kế hoạch chuẩn bị trước với hành động phản ứng sau khi proposal xuất hiện
Cần phân biệt rạch ròi hai cơ chế hành vi:
- **Hành động phản ứng (Reactive Attack):** Đề xuất xuất hiện trước ($t_{\text{created}} < t_{\text{action}}$), cử tri quan sát thấy bất lợi và bỏ tiền mua phiếu (`BRIBE_E`) hoặc đổi phiếu (`SWITCH`).
- **Kế hoạch chuẩn bị trước (Pre-planned Strategic Preparation):** Hành động chuẩn bị quyền biểu quyết (như chia ví SPLIT hoặc khóa tài sản trong Vote-Escrow) bắt buộc phải diễn ra trước thời điểm snapshot ($t_{\text{action}} < t_{\text{snapshot}}$). Nếu snapshot diễn ra trước khi đề xuất mở, hành vi này đòi hỏi tác tử phải có sự chuẩn bị từ trước mốc snapshot.

### 2.6. Mức độ phù hợp với giao diện thông tin tác tử trong Mục 4.1.2 và Chương 3
Trong kiến trúc tác tử chuẩn của Chương 3 và Mục 4.1.2, tác tử đọc thông tin đề xuất từ môi trường khi đề xuất ở trạng thái hoạt động. Việc tác tử ra quyết định tại $g - 2$ trước khi đề xuất được tạo tại $g + 10$ chỉ nhất quán về mặt lý thuyết nếu ta định nghĩa rõ tác tử là một **Informed Proposer** (người đề xuất có chủ đích từ trước).

---

## 3. PHÂN ĐỊNH HAI TÌNH HUỐNG LÝ THUYẾT

Để bảo đảm tính nghiêm cẩn khoa học, kịch bản SPLIT cần được định vị chính xác trong một trong hai tình huống:

### Tình huống A: Chuẩn bị trước có thông tin nội bộ (Informed Proposer Scenario)
- **Bản chất nghiệp vụ:** Tác tử kiểm soát ví cá voi đồng thời là người chuẩn bị đưa đề xuất ra biểu quyết (chẳng hạn như một nhóm dự án đề xuất xin tài trợ Grant từ quỹ DAO Treasury). Người này biết rõ nội dung đề xuất của mình sẽ được đưa lên tại $g + 10$. Để tối đa hóa xác suất được thông qua dưới cơ chế QV hoặc Capping, người này chủ động chia nhỏ số dư ví từ trước snapshot ($g - 1$) thành nhiều ví nhỏ, sau đó công bố đề xuất tại $g + 10$ và dùng các ví phụ này để dồn phiếu chấp thuận tại $g + 20$.
- **Tính hợp lệ:** Đây là kịch bản tấn công Sybil có điều kiện rất phổ biến và nguy hiểm trong thực tế quản trị Web3.
- **Yêu cầu phương pháp luận:** Phải công bố rõ ràng rằng: **Kết quả của họ tấn công SPLIT phản ánh năng lực phòng thủ của cơ chế trước kẻ tấn công nội bộ có kế hoạch từ trước (Informed Proposer Sybil), không đại diện cho các cử tri bên ngoài phản ứng thụ động.**

### Tình huống B: Phân bổ tài sản chiến lược không phụ thuộc đề xuất (General Capital Partitioning)
- **Bản chất nghiệp vụ:** Tác tử không cần biết đề xuất tương lai là gì, chỉ đơn thuần nhận thức được rằng dưới luật Quadratic Voting và Capping, việc giữ một ví lớn luôn bị thiệt thòi về mặt toán học so với việc giữ nhiều ví nhỏ. Tác tử chia ví như một hành vi phòng vệ hoặc tối ưu hóa quyền lực thường trực.
- **Tính hợp lệ:** Để mô hình hóa thuần túy Tình huống B, hàm quyết định của tác tử không được chứa tham số `attacker_benefit` của một đề xuất cụ thể, mà chỉ dựa trên chi phí phân bổ và kỳ vọng quyền lực tổng quát.

---

## 4. KẾT LUẬN VỀ KỊCH BẢN HIỆN HÀNH

1. Kịch bản SPLIT hiện tại trong Mục 4.3 **thuộc về Tình huống A (Informed Proposer)**. Tác tử chuẩn bị đề xuất và chủ động chia ví trước snapshot để đón đầu đề xuất của chính mình.
2. Việc các kết quả trước đây không nêu bật giả định Insider / Proposer là một thiếu sót trong diễn giải khoa học.
3. Bản thảo báo cáo Mục 4.3 phải được hiệu chỉnh để nêu rõ điều kiện biên này: **Quadratic Voting và Capping dễ bị tổn thương trước các đòn tấn công Sybil có chuẩn bị từ trước của người đề xuất (Informed Proposer), trong khi Token-Weighted miễn nhiễm với hình thức phân tách ví này ngay cả khi tác tử có thông tin nội bộ.**
