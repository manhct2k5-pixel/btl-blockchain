# Kết luận kiểm toán 4.4 V2

**Hoàn tất trong phạm vi 4.4.** Đã tái chạy đủ 56 ô Type B, xuất 27.034 dòng world, đối chiếu độc lập toàn bộ số đếm với JSON và CSV gốc, tái chạy bootstrap ghép cặp 10.000 lần, xác minh seed/stream của 1.200 world, chạy bổ sung VE riêng 1.200 dòng và kiểm thử cuối 443/443. 1.759 tệp cũ giữ nguyên SHA-256. Không sửa Chương 3, kết quả 4.3/4.4 cũ hay triển khai 4.5.

## 1. Số liệu cũ cần sửa

- Văn bản budget 2×: **745→733 eligible**, 401 attempted; success TW/QV/CAP **20/38/39**. Tỷ lệ trên eligible là 2,7285%/5,1842%/5,3206%.
- Sáu ô UNINFORMED/BLOCKED có eligible=0: tỷ lệ phải **không xác định**, thay vì 0%. Success của không thực hiện là null, execution=NOT_EXECUTED; không coi đó là thất bại đã thử.
- Seed đăng ký/in log 4302028 không phải seed thực thi. Phạm vi VE cũ bị ghi rộng hơn code: chỉ thay thời hạn CREATE, không thay amount.
- Khoảng hẹp [1,8%; 4,5%] không được mã/dữ liệu hỗ trợ và không tìm thấy trong phiên bản tệp nguồn được giao hiện tại. Khoảng rộng trong mã được tái lập; không sửa lịch sử để giả tạo vị trí trích dẫn.
- Capping **75/59/36/22**, SPLIT **282 generated/257 eligible**, VE **7/128** ở ba ô cũ đều được xác minh, không sửa các số đúng này. Khác biệt VE 4.3 **6/128** có nguyên nhân cấu hình đã truy vết.

`NUMERICAL_RECONCILIATION.csv` có đủ 56 dòng, mỗi dòng đối chiếu số CSV, JSON và tổng hợp tái chạy; không có sai lệch số đếm. Sáu tỷ lệ mẫu số 0 được hiệu chỉnh ngữ nghĩa trong đầu ra mới.

## 2. Seed thực tế

**4302027**, từ hợp đồng main 4.3. 1.200/1.200 cấu hình và dictionary stream seed tái tạo khớp. Type B dùng lại world 4.3 để ghép cặp, không phải mẫu mới độc lập seed 4302028. Bootstrap riêng dùng **4302029**. `EFFECTIVE_SENSITIVITY_CONTRACT.json` ghi metadata hiệu chỉnh; bản gốc vẫn giữ nguyên làm bằng chứng.

## 3. Ý nghĩa của 2,91%

Điểm chính xác **257/8845=2,905596%** là nghiệm hai đường tỷ lệ QV–TW theo hỗn hợp cơ hội đủ điều kiện. Trong bootstrap, **7.565/10.000=75,65%** có nghiệm trong [0,1], **2.435=24,35%** có nghiệm ngoài miền; không có draw song song/trùng đường trong mẫu thực, nhưng có kiểm thử hai trường hợp này.

Khoảng percentile nghiệm đại số **[−12,1456%; 15,3198%]** bao gồm ngoại suy âm. Khoảng **[0%; 15,9330%]** chỉ có điều kiện trên nghiệm hợp lệ, không phải CI 95% vô điều kiện. Báo cáo dùng thêm khoảng chênh lệch tỷ lệ pointwise theo p và không kết luận đảo thứ tự chắc chắn đúng 2,91%. Capping−TW có nghiệm điểm tại biên p=0, không phải ngưỡng nội miền giống QV.

## 4. Không biết proposal được mô hình hóa đến đâu?

Kế hoạch SPLIT nhắm proposal chỉ được phép với grant ngoại sinh có actor/role/source/content/timeline phù hợp. Grant là giả định tổng hợp, không xác minh proposer thực; nhãn informed đơn độc không đủ. UNINFORMED không đủ thông tin cho kế hoạch nhắm proposal này. BLOCKED cần quy tắc cấm ngoại sinh cụ thể.

Phân bổ tổng quát từ trước, không nhắm proposal, **chưa triển khai**, trả NOT_READY, không kết luận bất khả thi. Tác tử chưa tối ưu kế hoạch từ nội dung thông tin riêng; wrapper kiểm tra khả thi của kế hoạch được cấu hình sẵn. Đây là giới hạn còn giữ lại công khai.

## 5. VE đã thực sự thử những gì?

Ba ô cũ thay **thời hạn từ CREATE**, giữ amount; remaining thực tại snapshot là f·Tmax−10 giây. Đồng nhất thời hạn từ cấu hình dị biệt làm 15 world đổi outcome nền và 16 world đổi outcome sau hành động ở mỗi factor. Quyết định/response không đổi; **VE_0022 (MOBILIZE)** là ca duy nhất thêm policy success, không có ca mất, giải thích 6→7.

Sáu ô bổ sung đăng ký riêng thay cả **tỷ lệ remaining khả thi tại snapshot** và **tỷ lệ MANA khóa**. Đã xuất 1.200 dòng; mỗi ô có 128 eligible, 61 attempted, 7 success. Đó là co giãn đồng nhất, chưa kiểm tra phân bố khóa dị biệt nội sinh hay ưu thế VE phổ quát. Xem `VOTE_ESCROW_SENSITIVITY_AUDIT.md` và bảng 600 cặp trạng thái khóa/outcome/hành vi.

## 6. Kiểm thử thực tế

**443/443 đạt**, gồm đúng 13 phạm vi cũ (400 bài) + 43 bài mới (32 đơn vị, 11 đầu ra). 0 failures/errors, không skip, không thu thập 0. Log từng phạm vi và `TEST_EXECUTION_LOG.txt` được lưu. Kiểm thử mới đóng các lỗ hổng “if exists”, pairing bằng chuỗi mã, seed chỉ in ra, không hành động và phạm vi VE.

## 7. Tái lập Type B theo world

Có: `TYPE_B_WORLD_LEVEL_RESULTS.csv` gồm **27.034 dòng**, 56 ô, từ 1.200 world nguồn phân tầng MAIN/VE; không phải 27.034 world độc lập. Tái chạy có 20.910 cấu hình cache khác nhau, mọi cell/world được xuất; cả 56 bộ số đếm khớp. CSV có seed/hash, quyền thông tin, eligible/attempted, cặp outcome, policy success, chi phí tiền/utility, thời gian, trạng thái chưa biết và phiên bản. Tất cả chạy mô hình offline; không giao dịch blockchain.

README nêu trình tự tái lập và quy tắc null. `EXECUTION_CODE_MANIFEST.json` và snapshot giữ byte mã đã qua gate lúc chạy; `EXECUTION_CODE_CHANGE_REVIEW.json` xác nhận mã replay/quyền thông tin và AST hai hàm VE bổ sung không đổi sau khởi chạy. Phiên bản cuối chỉ bổ sung script tái tạo metadata/hình và sửa hiển thị null trong chẩn đoán VE, rồi kiểm thử lại. `CHECKSUMS.json` ghi hash bộ đầu ra giao.

## 8. Nhận định khoa học phải sửa

Bỏ các khẳng định miễn nhiễm hoàn toàn của TW, bất lực tuyệt đối của QV, trần thấp luôn kém an toàn, tương đương cơ chế khi không SPLIT, ưu thế tuyệt đối VE, ngưỡng chắc chắn 2,91%, PoH/SBT là giải pháp duy nhất và snapshot delay/che phiếu chắc chắn chặn người biết kế hoạch. Thay bằng các kết luận có điều kiện trong `CONCLUSION_AND_POLICY_REVIEW.md`. Không coi tần suất mô phỏng là xác suất tấn công thực tế.

## 9. Phần đủ điều kiện đưa vào báo cáo

`CH4_4_4_REPORT_REVISED.md` có thể sử dụng với các giới hạn đã ghi: bảng số liệu 56 ô và các bảng rút gọn; Type A như phân tích hỗn hợp có bất định; thông tin SPLIT như tiền đề ngoại sinh có kiểm tra; VE thời hạn cũ và bổ sung hai chiều như hai phép khảo sát riêng; kiểm thử/checksum và khả năng tái lập. Không đưa trở lại CI hẹp hay các tuyên bố phòng thủ tuyệt đối.

Giới hạn chưa giải quyết: phân bổ tổng quát chưa mô phỏng, grant không là bằng chứng quyền thực tế, kế hoạch không được tối ưu từ thông tin riêng, VE chỉ co giãn chung và toàn bộ kết quả vẫn là Cấp A chưa hiệu chuẩn xác suất tấn công ngoài thực tế. Các giới hạn này không bị che bằng trạng thái “đạt kiểm thử”.

## 10. Có thể chuyển sang 4.5 chưa?

Hồ sơ 4.4 đã đủ để làm đầu vào cho một nhiệm vụ 4.5 riêng, với metadata/quy ước/giới hạn trên phải được kế thừa. Nếu 4.5 yêu cầu cơ chế phân bổ tổng quát hay suy luận rủi ro thực tế, cần đặc tả và kiểm chứng bổ sung trước khi đưa tính năng đó vào. **Đợt này dừng ở hoàn thiện 4.4; chưa thực hiện 4.5.**
