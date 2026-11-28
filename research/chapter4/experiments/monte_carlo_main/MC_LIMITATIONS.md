# GIỚI HẠN KHOA HỌC VÀ KHUYẾN CÁO PHƯƠNG PHÁP LUẬN (MC LIMITATIONS)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Cấp độ:** Cấp A (`A_SYNTHETIC_ASSUMPTION`)  
**Tài liệu:** Cảnh báo phương pháp luận và phân định ranh giới giá trị khoa học cho Mục 4.3.

---

## 1. PHÂN BIỆT RÕ RÀNG NĂM NGUỒN BIẾN ĐỘNG VÀ BẤT ĐỊNH

Trong việc diễn giải kết quả mô phỏng, người đọc và nhà nghiên cứu cần phân biệt rạch ròi 5 tầng bất định:

```
[ TOÀN BỘ KẾT QUẢ MONTE CARLO CẤP A ]
       |
       +---> 1. Sai số lấy mẫu Monte Carlo (Sampling Error):
       |        Được định lượng chuẩn xác bằng khoảng tin cậy 95% Wilson và Cluster Bootstrap.
       |        Mô tả biến động ngẫu nhiên khi rút 1.000 thế giới từ bộ phân phối cố định.
       |
       +---> 2. Bất định về phân phối giả định (Distributional Uncertainty):
       |        Bộ phân phối (ngân sách, thỏa dụng, niềm tin) là GIẢ ĐỊNH TỔNG HỢP (`SYNTHETIC`).
       |        Thay đổi miền giá trị hoặc hình dạng phân phối sẽ làm dịch chuyển các tỷ lệ này.
       |
       +---> 3. Thiếu dữ liệu hành vi và thị trường thực nghiệm (Empirical Data Gap):
       |        Chưa quan sát được chi phí cơ hội thực, chi phí vay mượn token ngoài sàn, hay
       |        nguồn tài trợ thực của các nhóm lợi ích trong Decentraland DAO.
       |
       +---> 4. Khác biệt nội tại do cơ chế biểu quyết (Mechanism Effect):
       |        Đặc tính toán học của hàm căn bậc hai (QV), trần Capping (CAP) hay tuyến tính (TW)
       |        khi tương tác với các hành vi Sybil hay mua phiếu. Đây là đóng góp cốt lõi của Mục 4.3.
       |
       +---> 5. Khác biệt do lựa chọn chỉ tiêu và mẫu số (Estimand & Denominator Selection):
                Tỷ lệ thành công dao động từ 2,4% (trên toàn bộ eligible) lên tới 23,3% (khi baseline REJECTED).
                Mẫu số khác nhau phục vụ các câu hỏi chính sách khác nhau.
```

---

## 2. KHOẢNG TIN CẬY KHÔNG CHỨNG MINH TÍNH NGOẠI SUY THỰC TẾ

- Các khoảng tin cậy 95% (Wilson score interval và Bootstrap interval) được trình bày trong các báo cáo **chỉ mô tả độ chuẩn xác thống kê của quá trình lấy mẫu ngẫu nhiên có điều kiện dưới các phân phối giả định đã chốt trước**.
- **Tuyệt đối không được diễn giải khoảng tin cậy này như là khoảng tin cậy của xác suất thao túng ngoài đời thực tại Decentraland DAO.**
- Kết quả mô phỏng không khẳng định rằng một cuộc tấn công ngoài thực tế sẽ có xác suất thành công từ 1,5% đến 3,8% dưới Token-Weighted. Bất kỳ tuyên bố nào như vậy đều là ngụy biện khoa học do thiếu dữ liệu kiểm định Cấp B.

---

## 3. MƯỜI THIẾU HỤT CỦA CẤP B VẪN CHƯA ĐƯỢC GIẢI QUYẾT

Thí nghiệm Mục 4.3 hoàn thành xuất sắc mục tiêu Cấp A (kiểm chứng cơ chế trên phân phối giả định), nhưng các thành phần thuộc Cấp B (hiệu chỉnh thực nghiệm) vẫn chưa sẵn sàng:

| Thành phần Cấp B còn thiếu | Tác động cụ thể lên khả năng khái quát |
|---|---|
| **1. Ngân sách thực của attacker** | Phân phối ngân sách hiện tại được chọn đều trên $[0; 32]$ TEST_COIN, chưa phản ánh túi tiền thực tế của các quỹ hay nhóm lợi ích. |
| **2. Hàm thỏa dụng và lợi ích từ grant** | Giá trị thỏa dụng $\chi_i$ hiện lấy từ $[-6; 6]$, chưa liên kết định lượng với giá trị hợp đồng tài trợ (Grant USD) thực tế. |
| **3. Niềm tin thích nghi theo cơ chế** | Niềm tin hiện được rút ngoại sinh độc lập. Trong thực tế, khi DAO đổi sang QV, cử tri có thể thay đổi chiến lược bỏ phiếu và kỳ vọng. |
| **4. Quan hệ kiểm soát ví thực tế** | Bản đồ chủ thể kiểm soát ví (`principals`) là giả định, chưa có dữ liệu giải mã cụm ví on-chain (clustering analysis). |
| **5. Cử tri hợp lệ không bỏ phiếu (Eligible Nonvoters)**| Quần thể mô phỏng gồm 4 ví cơ sở và 3 ví alias, chưa bao phủ hàng ngàn cử tri thụ động thực tế trong Decentraland DAO. |
| **6. Định giá chi phí huy động VP** | `TEST_COIN` chưa được neo vào tỷ giá USD/MANA thực tế hay lãi suất thị trường cho vay DeFi. |
| **7. Hành vi tối ưu hóa thời hạn khóa (VE)** | Tỷ lệ và thời hạn khóa trong VE được rút ngẫu nhiên, chưa phải là bài toán tối ưu hóa danh mục của nhà đầu tư. |
| **8. Bảo chứng sản xuất (Production Verifier)** | Cơ chế xác thực phiếu bầu trong BRIBE_E được giả định hoàn hảo, chưa tính đến các rủi ro kỹ thuật hay tranh chấp hợp đồng thông minh. |
| **9. Cho vay có hoàn trả (`HELD_LOAN`)** | Chưa được kích hoạt do thiếu mô hình hợp đồng nợ và lịch hoàn trả token có thanh khoản. |
| **10. Phản ứng cân bằng của toàn bộ DAO** | Tham số $\rho$ hiện cố định cử tri ngoài cuộc ở mức cơ sở, chưa phải là trạng thái cân bằng Nash toàn diện của một trò chơi động. |

---

## 4. ĐIỀU KIỆN SỬ DỤNG TRONG LUẬN VĂN HỌC THUẬT

1. **Phần kết quả Mục 4.3:** Trình bày đầy đủ dữ liệu mô phỏng như một khảo sát kiểm chứng cơ chế có đối chứng hoàn hảo trên các kịch bản chuẩn hóa. Nhấn mạnh việc phát hiện lỗ hổng Sybil của QV/Capping như một đóng góp lý thuyết - thực nghiệm quan trọng.
2. **Khuyến nghị chính sách:** Mọi khuyến nghị về cải cách quản trị cho Decentraland DAO chỉ được nêu dưới dạng suy luận có điều kiện ("Nếu cử tri hành xử theo giả định A và attacker có năng lực chia ví B, thì cơ chế C sẽ bộc lộ rủi ro D").
3. **Chuyển tiếp nghiên cứu:** Phân tích độ nhạy (Mục 4.4) sẽ là bước đi cần thiết để kiểm tra xem khi thay đổi các giả định này, trật tự phòng thủ giữa các cơ chế có bị đảo lộn hay không.
