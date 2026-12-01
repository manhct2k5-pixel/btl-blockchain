# Giao thức mở rộng demo T × α — chốt trước khi chạy

Ngày: 02/12/2026. Đây là mở rộng minh họa độ nhạy, không thay thế mô hình ABM có điều kiện của V3 hoặc mở lại các cổng xác nhận đã không đạt.

## Thiết kế và phạm vi

Lưới tham chiếu: T ∈ {500.000, 1.000.000, 6.000.000}; α ∈ {1,1/2,1/3,1/4,1/5,1/10}; ba mức tập trung × ba mức tham gia × phản ứng {-0,5;0;+0,5}; 50 seed từ 2026 đến 2075; 30 đề xuất/seed. Tổng 729.000 kết quả cặp, 486 ô kịch bản, 18 ô T×α. Không loại bỏ seed hoặc kịch bản theo kết quả. Tất cả đề xuất, kể cả không có ví tham gia, là mẫu số. T được tái lập độc lập với ngân sách VP.

Ngân sách tổng VP giả định cố định 12 triệu, 35 ví; đây là lựa chọn thiết kế để T lần lượt chiếm 4,17%, 8,33%, 50% ngân sách, không phải ước lượng tổng VP của DAO. Báo cáo thêm T/VP tham gia trung bình. Mức tập trung lognormal σ={0,85;1,45;2,15}; lấy multinomial để VP nguyên và bảo toàn ngân sách. Mức tham gia cơ sở {0,30;0,50;0,72}, độ lệch chuẩn giữa ví 0,12, giới hạn [0,08;0,95]. Xác suất Thuận giữa ví = clip(0,68+0,15Z,0,0,95); xác suất trắng=0,05. Không mô phỏng ủy quyền mới, thêm tài sản, chủ sở hữu hoặc Sybil.

Các luồng ngẫu nhiên tách dân số, thiên hướng, phiếu và phân bổ VP bằng SeedSequence(seed). Cùng số ngẫu nhiên được dùng cho mọi T,α và phản ứng. Công thức cổng biểu quyết dùng số nguyên theo mẫu số α; không so sánh số thực ở ranh giới. Thứ tự ví cố định; hòa VP chọn ví xuất hiện trước. Whale là ví tham gia lớn nhất với ≥10% VP tham gia, gồm cả trắng; được chọn trước khi rút và không chọn lại sau rút.

## Cơ học và phản ứng

Phản ứng 0 giữ nguyên tập phiếu và cùng địa chỉ whale trong M0/QC1. Phản ứng s khác 0 là giả định độ nhạy **chỉ thay xác suất tham gia**: p_QC1=clip(p+s·[min(v,T)-min(v,αT)]/max(v,1),0,1). Phiếu tiềm ẩn và VP không đổi. Đây là công thức của demo lớp học, không phải hàm logit và hiệu chỉnh quá khứ trong ABM V3. Không diễn giải các giá trị s thành hành vi thực nghiệm đã xác nhận.

Nếu phản ứng thay tập tham gia, định nghĩa V3 có thể chọn whale khác giữa hai cơ chế. Chỉ tiêu chính vẫn giữ định nghĩa V3 (whale lớn nhất trong từng tập phiếu); xuất `identity_changed` và `qc1_reference_pivotal` rút đúng địa chỉ whale M0 như kiểm tra bổ sung. Không diễn giải chênh lệch trường hợp đổi danh tính như tác động cơ học của cùng một ví. Ví dụ lịch sử luôn giữ nguyên cùng whale trong mọi α và hai cơ chế.

## Cổng và bất định

R=1−Piv_QC1/Piv_M0; H1 đại diện: R≥0,20. Khi Piv_M0=0, R không xác định, ô xám; không gán R=0 hoặc 1. L=Pass_M0−Pass_QC1 tính bằng tỷ lệ; chỉ tiêu đại diện H2: L≤0,05 (=5 điểm phần trăm). Không có nhãn độc lập đề xuất bình thường nên không xác nhận H2 chính sách. H3 đại diện yêu cầu cả hai cổng trong **mọi** kịch bản tập trung/tham gia/phản ứng đã chọn; không thay bằng trung bình gộp.

Xanh: mọi kịch bản xác định và đồng thời đạt hai cổng; vàng: chỉ một cổng đạt trong mọi kịch bản; đỏ: không cổng nào đạt trong mọi kịch bản; xám: có R không xác định. Nhiều α đạt thì liệt kê tất cả mức rời rạc, không suy ra miền liên tục giữa các điểm. Không có α đạt và mọi R xác định: “Không tìm được Alpha phù hợp trong phạm vi khảo sát”. Có R thiếu: “Chưa đủ điều kiện đánh giá toàn bộ lưới”. Không dùng hàm điểm tổng hợp.

Khoảng 95% percentile bootstrap tái lấy mẫu **seed cặp**, 1.000 lần, cùng chỉ số bootstrap cho các ô. Đây là bất định Monte Carlo của mô hình minh họa; không phải CI nhân quả cho DAO, không phải bootstrap cụm tháng của V3 và chưa hiệu chỉnh nhiều phép thử. Hỗ trợ Monte Carlo bổ sung cần cận dưới (0,8Piv_M0−Piv_QC1)≥0, cận trên L≤0,05 và mọi bootstrap có baseline pivotal>0. Một seed không có CI. Báo cáo tỷ lệ seed đạt hai cổng và kịch bản tệ nhất, không che giấu chặn đề xuất hoặc phụ thuộc mới.

## Nguồn T và ví dụ

T=1 triệu (Draft) và 6 triệu (Governance) dựa quy tắc ba giai đoạn, báo cáo DAO 07/02/2022 và registry V3. T=500 nghìn lấy các POI thuộc cửa sổ cấp B năm 2025 trong registry; không đồng nhất pre-proposal poll với cơ chế M0 có đa số vì poll có ngữ nghĩa khác. Mọi T ngoài ba mức chỉ là độ nhạy giả định; quy tắc còn phụ thuộc loại và thời điểm. Chưa có binding cấp A cấu hình triển khai chính xác.

Ví dụ chọn trước khi chạy lưới: Snapshot QmchxF8CU2ehk9svKfZUSUCpzqwEsFG6ZDEanQhmdiaEaL, Draft “Establish a Formal Process for Adding/Removing DAO Committee Members”, T=1 triệu. Chọn để minh họa phụ thuộc mới, không vì tìm α thuận lợi. Đối chiếu mô phỏng sử dụng đúng vector VP và T của ví dụ, 50 seed, 10 phiếu giả định/seed, p=0,70, Yes=0,68, trắng=0,05; đây là điều kiện giả định, không dự đoán ngược hay kiểm định mô hình.

Đầu ra được ghi riêng trong artifacts/demo_upgrade_20261202. Không thay đổi datasets hoặc RESEARCH_HANDOVER*. Mọi kết luận chính sách của V3 và các hạn chế cấp bằng chứng/kiểm định được giữ nguyên.
