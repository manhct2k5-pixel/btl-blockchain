# Rà soát khoa học và kiểm chứng

## Kiểm tra đã thực hiện

Đã đọc và lập INPUT_AUDIT cho toàn bộ tệp ngoài cache của 3.3.1, bao gồm replay, mã, các CSV, SUMMARY và VERIFICATION; đọc lại các tài liệu Chương 3, Baseline và các bảng nguồn cần thiết. Audit ghi số byte, SHA256, cấu trúc và số dòng CSV. Bộ phân tích kiểm khóa metadata, ba scenario mỗi Snapshot ID, đơn vị VP, liên kết các hướng và chứng nhận ví, checksum CSV 3.3.1 và tổng phiếu B tái dựng.

18 kiểm thử mới đạt, không lỗi hoặc thất bại. Các bài gồm chuẩn hóa và mẫu số 0, khoảng cách có dấu, phân loại V<T, điểm mở/đóng, khoảng đích có cận trên, nhiều khoảng, Gini qua công thức chênh lệch từng cặp được liệt kê đầy đủ trên các bộ nhỏ, HHI, bất biến theo hoán vị và đổi thang đo, phân vị, hạng hòa và tương quan không xác định. TEST_LOG.txt lưu chi tiết.

Xác minh độc lập đã kiểm số ví đơn đổi outcome của toàn bộ 1,023 đề xuất bằng 62,347 lần gọi Governance trực tiếp. Kiểm này bỏ qua logic membership khoảng của chương trình chính, lưu cache theo lựa chọn và trọng số để không lặp phép tính giống nhau. Dùng lại cùng lõi Governance nên không phải xác minh production độc lập hoàn toàn. HHI được đối chiếu bằng phép tính float riêng với dung sai 1e−12; các phân loại vẫn dùng hữu tỷ chính xác.

Chạy lại chương trình với socket mạng bị chặn cho 6 CSV giống từng byte. 1,236 tệp có trước nhiệm vụ giữ nguyên checksum. Không sửa 3.3.1, không tăng số nghiệm S3 tối ưu và không chạy lại thu thập dữ liệu. Xem VERIFICATION.json, OUTPUT_MANIFEST.json, PROTECTED_INPUTS.json và VERIFY_LOG.txt.

## Những diễn giải bị loại

Không dùng mẫu C đại diện B. Không gộp infimum thành tối thiểu, cận trên thành tối ưu hoặc dữ liệu thiếu thành 0. Không gọi chỉ số mô tả là xác suất tấn công. Không suy ví là người, nhóm cùng chủ hoặc chủ thể có động cơ thao túng. Một tổ hợp đạt outcome không chứng minh kênh hối lộ hoặc ngân sách thực tế.

Một đề xuất không có tổng VP dương làm tập trung và chuẩn hóa theo V không xác định. Đường năng lực lưu số quan sát không chuẩn hóa được riêng. Ngưỡng chuẩn hóa theo T chỉ dùng khi đúng quy tắc và T>0. Tỷ số CSV được làm tròn để hiển thị nhưng không dùng để quyết định biên.

## Bất định và tính khái quát

Giữ bảy sai khác trạng thái chính thức, 49 khoảng trống DEFAULT và cờ ngân sách. Mọi deployment vẫn chưa được chứng minh. Năm vướng S1 ngoài thiếu tổng đều ở nhóm DEFAULT nên kết luận đặc biệt có điều kiện. Nội dung nhánh mã hiện được xem không sửa được chứng cứ lịch sử đang thiếu.

Tương quan chỉ mô tả, không có p-value hoặc suy luận nhân quả. Mỗi đề xuất được tính như một quan sát trong thống kê, không gán trọng số theo số ví. Ví lặp qua đề xuất và sự khác nhau của loại, thời kỳ, quy tắc chưa được điều chỉnh bằng mô hình nhân quả. Tương quan trong S3 còn chịu chọn lọc bởi nhóm chứng minh được và tính không chia được của phiếu.

## Mức hoàn thiện Chương 3

Đủ cơ sở hoàn thiện bản thảo Chương 3 ở mức mô hình có điều kiện và phân tích phản thực tế lịch sử. Chưa đủ để khẳng định điểm tới hạn của toàn Decentraland năm 2026, xác suất bị tấn công hoặc chi phí tiền tệ thực tế. Phải giữ đoạn giới hạn này trong bản chính. Các đầu vào cho Chương 4 mới là đặc tả và yêu cầu kiểm chứng; không có chương trình ABM hoặc kết quả phòng thủ được tạo.
