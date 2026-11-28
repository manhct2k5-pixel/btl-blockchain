# Kiểm toán nhất quán Chương 3

## Phạm vi và nguyên tắc

Đợt rà soát này biên tập một bản chương mới, không sửa hồ sơ từng mục hoặc chạy lại chương trình thu thập. Nguồn ưu tiên là các bảng chi tiết đã kiểm chứng và mã tạo chúng, sau đó mới tới SUMMARY, REVIEW và REPORT_DRAFT. Những báo cáo kiểm tra cũ chỉ cung cấp bối cảnh khi khác phạm vi. Đã đọc bằng chương trình 1.202 tệp Markdown, CSV, JSON, mã và văn bản liên quan, kiểm cấu trúc bảng và khóa; xem INPUT_AUDIT.json. Các lập luận trọng yếu được đối chiếu với UTILITY_MODEL, BUDGET_MODEL, COST_MODEL, GAME_MODEL, PAYOFF_MODEL, EQUILIBRIUM, FEASIBILITY và các mô hình 3.3.

1.273 tệp có trước nhiệm vụ được khóa bằng SHA256. Mọi đầu ra mới nằm trong chapter3_final. Phép kiểm nhỏ chỉ đối chiếu thống kê, đồng nhất thức và ví dụ toán học; không hiệu chỉnh lại mô hình, tìm thêm nghiệm, mô phỏng hành vi hoặc thay dữ liệu.

## Vấn đề và cách xử lý

| ID | Mức ảnh hưởng nếu không xử lý | Vấn đề và căn cứ | Xử lý trong bản thống nhất | Có đổi kết quả không? |
| --- | --- | --- | --- | --- |
| A01 | Cao | m là cơ chế ở 3.1 nhưng là margin ở 3.3; T vừa chuyển giao vừa ngưỡng; K vừa tập choice vừa vốn | Cơ chế thành mathfrak m, margin M_js, ngưỡng Theta_j, tập choice mathcal K_j, vốn K_cap; lập bảng ánh xạ | Không, chỉ đổi ký hiệu |
| A02 | Cao | V là payoff nền trong hối lộ nhưng là tổng VP ở 3.3; d là đánh đổi utility nhưng gần nghĩa khoảng cách VP | Payoff nền thành mathcal V_i; giữ V_j là tổng VP; d_i chỉ đánh đổi utility, delta_j chỉ khoảng cách chuẩn hóa | Không |
| A03 | Cao | T_in/out ở utility đã cùng đơn vị chi, còn eta ở trò chơi là tiền | Tách chuyển giao tiền tau, chuyển giao utility mathcal T=lambda tau; eta là khoản mới, chỉ cộng một lần | Không |
| A04 | Cao | Quy tắc epsilon>0 có thể giữ hành động chưa tối ưu, khác Nash chính xác | Nêu rõ mốc tối ưu chính xác của 3.2.1; không gọi trạng thái hành vi dừng là Nash | Không |
| A05 | Vừa | Câu “hòa thì giữ cơ sở” ở AGENT_MODEL dễ bị đọc mâu thuẫn với chọn giữa nhiều phương án cùng tốt và vượt epsilon | Giữ cơ sở nếu max không vượt epsilon; nếu nhiều max đều vượt thì dùng thứ tự ưu tiên đã khai báo | Làm rõ cách đọc; không đổi định lý hoặc số liệu |
| A06 | Cao | Chấp nhận cá nhân không đủ chứng nhận SPNE; nhánh không đề nghị có thể chưa tối ưu nếu chỉ lấy replay | Giữ kiểm Nash ở mọi h, cả ngoài đường đi; a0 trong chứng minh dùng cân bằng tiếp diễn sigma0, không ép phiếu thật thành cân bằng | Không |
| A07 | Cao | Nhiều người nhận cùng lúc không phải trò chơi hữu hạn thông tin hoàn hảo để bảo đảm thuần | Chỉ khẳng định tồn tại hỗn hợp dưới giả định trò chơi hữu hạn; không khẳng định duy nhất hoặc luôn thuần | Không |
| A08 | Cao về phạm vi định lý | Định lý Nash hữu hạn ngầm cần tập hành động tạo tích Descartes và payoff cho mọi cấu hình, không phải ràng buộc hành động chung nội sinh | Công bố rõ giả định trò chơi thông thường; khả thi hợp đồng kiểm trước. Nếu ràng buộc phụ thuộc lựa chọn nhau, cần phân tích trò chơi khác | Làm tường minh điều kiện áp dụng; không mở rộng định lý |
| A09 | Cao | Menu hữu hạn và tiền liên tục có tính đạt cực trị khác nhau | Giữ dấu nghiêm ngặt lambda eta>d khi từ chối tại hòa. Phản ví dụ liên tục chỉ loại SPNE tuân cách chọn hòa đó, không loại mọi SPNE | Không |
| A10 | Cao | Chi phí ròng, vốn đỉnh, tiền khóa và tiền hối lộ dễ tính trùng | Giữ sổ dòng tiền; khóa sang trả làm E giảm/O tăng; eta chỉ thuộc chuyển giao; P/R tách lỗ và lãi | Không |
| A11 | Cao | 76,54% toàn B và 99,32% B binding khác mẫu số; C khớp do chọn có điều kiện | Bảng 3.2 ghi cả ba phạm vi; không dùng C làm kiểm định hoặc độ khớp làm xác suất | Không |
| A12 | Cao | 391 mismatch toàn B khác bảy mismatch binding; 84 DEFAULT toàn B khác 49 binding | Ghi phạm vi cùng mỗi số; không loại bảy mismatch hoặc 49 DEFAULT khỏi mẫu chính | Không |
| A13 | Vừa | 5.921 ví/60.804 phiếu của C khác 6.004 ví/63.662 phiếu B binding | Chỉ dùng B binding cho tập trung và điều kiện tới hạn; C chỉ giải thích lịch sử lựa chọn mẫu | Không |
| A14 | Cao | Infimum, tối thiểu, cận trên và không khả thi bị diễn đạt chung là “chi phí tối thiểu” sẽ sai | Bảng 3.3–3.4 tách trạng thái; 273 S3 chỉ cận trên; không cộng epsilon hoặc 1 VP | Không |
| A15 | Cao | Không khả thi của S1/S3 chỉ trong một nguồn và một đích; S2 thiếu cung | Ghi miền hành động và nguồn cung nới lỏng. Không kết luận bất khả xâm phạm hoặc nguồn VP chắc có | Không |
| A16 | Cao | Năm S1 vướng khác đều phụ thuộc nhánh DEFAULT; mã master hiện đọc nhận diện yes/no không chứng minh lịch sử | Giữ kết quả gốc và giải thích bốn FINISHED có V>=2Theta, một mục tiêu ACCEPTED không được nhận diện | Không sửa quy tắc hoặc tăng nghiệm |
| A17 | Cao | Flash loan trực tiếp và đường quyền gián tiếp có mức chứng cứ khác | Chỉ loại tăng VP từ số dư tạm đã khôi phục trong nhánh chốt đúng; giữ subgraph/delegation/multichain chưa xác minh | Không |
| A18 | Cao | Tên “hiện tại” có thể làm người đọc suy mẫu 2021–2023 đại diện năm 2026 | Giữ tên đề cương, mở mục 3.3.2 bằng phạm vi lịch sử; không áp mã cũ cho 1.011 recent | Không |
| A19 | Cao | Thống kê sau đóng có thể rò vào thông tin tác tử hoặc hiệu chỉnh validation | Tách dữ liệu đối chiếu và thông tin quyết định; fit development theo phạm vi chốt trước | Không |
| A20 | Vừa | Tương quan HHI với ngưỡng chịu ví lặp, trạng thái nghiệm, thành phần loại và thời kỳ | Chỉ giữ hệ số mô tả tách nhóm; không p-value hoặc nhân quả | Không |
| A21 | Vừa | Nhiều bản thảo lặp utility, ngân sách, snapshot và cảnh báo VP khác USD | Mỗi mục có một nhiệm vụ lập luận; chỉ dẫn chiếu khi cần, chuyển kế toán chi tiết/chứng minh dài sang tài liệu kỹ thuật | Biên tập, không đổi nội dung nghiên cứu |
| A22 | Vừa | Tài liệu tham khảo tùy chọn chưa kiểm lại được hoặc đường dẫn khóa học dễ làm gán nhầm năm | Giữ Nash có metadata xác minh, MIT với tên tài liệu nhưng không suy năm; bỏ McFadden khỏi danh mục bản chính do lần truy cập trả 403 và không cần cho chứng minh | Không ảnh hưởng mô hình |
| A23 | Vừa | Dấu max vốn đỉnh cần đạt cực trị; không tự bảo đảm trên mọi lịch liên tục | Bản chính giới hạn lịch hữu hạn sự kiện thanh toán; phụ lục nêu dùng supremum nếu mở rộng lịch liên tục tổng quát | Làm rõ điều kiện toán học, không sửa kết quả |
| A24 | Vừa | Sáu phân vị Baseline fit toàn B-development 487 proposal/15.216 phiếu, không phải B binding-development 257 proposal | Ghi riêng trong giao diện Chương 4, không dùng tên “development” thay cho định nghĩa cohort | Không |

Không phát hiện bất đồng số liệu buộc thay kết quả nghiên cứu. Các thay đổi có thể ảnh hưởng cách áp dụng, đặc biệt A04–A09 và A14–A18, đã được ghi công khai thay vì sửa ngầm.

## Đối chiếu định lượng

FACTS.json tính lại từ bảng chi tiết: 2.852 đề xuất/177.729 phiếu; A final 2.850; B 1.667 với 101.268 phiếu, 1.276 khớp và 391 không khớp; B binding 1.023 với 1.016 khớp; C 1.006. B binding có 63.662 phiếu và 6.004 ví từng xuất hiện.

S1 giữ 307 tối thiểu, 301 infimum và 415 không khả thi. S2 giữ 850 tối thiểu, 167 infimum và sáu không khả thi. S3 giữ 335 tối thiểu đã chứng minh, 273 cận trên và 415 không khả thi. Hợp đề xuất có ngưỡng hữu hạn là 1.018, không phải tổng số dòng hữu hạn của ba kịch bản.

Điều kiện tới hạn giữ 410 vướng tổng VP dưới ngưỡng, cả 410 có S2 hữu hạn; năm vướng khác; 377 có phiếu đơn đổi outcome. Một đề xuất V=0 không có tập trung hoặc tỷ số theo tổng. Giữ bảy mismatch, 49 DEFAULT và 10 cờ ngân sách trong B binding.

## Kiểm chứng và giới hạn cuộc kiểm toán

Kiểm checksum 912 raw và 11 normalized, hai manifest kết quả 3.3 và khóa liên kết. Các fixture mới kiểm đồng nhất thức lãi/lỗ, chuyển tiền khóa thành tiền chi không đếm hai lần, hiệu payoff người nhận, ví dụ không có Nash thuần và điều kiện thờ ơ hỗn hợp. Đây là phép kiểm đại số trên trường hợp nhỏ, không phải dữ liệu hối lộ thực nghiệm.

Không chạy lại pipeline 3.3, collector hoặc triển khai scoring. 27 kiểm thử của 3.3.1, 18 kiểm thử và 62.347 lời gọi đối chiếu của 3.3.2 là bằng chứng lưu từ lần hoàn thành trước, được dẫn đúng như vậy. Đợt này kiểm toàn vẹn và tính nhất quán của những đầu ra đó.

Có 49 cache đuôi .json chứa mã nguồn/văn bản hoặc phản hồi khác JSON. README bộ dữ liệu đã công bố cách lưu raw body này. Chúng giữ checksum và được ghi riêng trong INPUT_AUDIT/VERIFICATION, không phải 49 lỗi proposal và không phải 49 DEFAULT. Không thay body để ép parse. Các bảng chuẩn hóa/JSON cấu trúc được dùng làm đầu vào vẫn phải hợp lệ.

Kết luận kiểm toán là bản chương nhất quán trong phạm vi mô hình và lịch sử công bố. Không phải chứng nhận production, kiểm định utility, bằng chứng thao túng hoặc đánh giá hệ thống năm 2026.
