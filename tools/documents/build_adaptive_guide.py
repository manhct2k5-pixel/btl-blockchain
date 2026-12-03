"""New guide for adaptive policy screening; preserve previous editions."""
from pathlib import Path
import csv
base=Path(__file__).with_name('build_demo_guide.py')
exec(compile(base.read_text(encoding='utf-8').split('# Page 1')[0],str(base),'exec'),globals())
OUT=ROOT/'artifacts/adaptive_governance';IMAGES=OUT/'ui'
TARGET=OUT/'Huong_dan_Adaptive_DAO_Governance.docx'
doc.core_properties.title='Hướng dẫn sàng lọc chính sách quản trị DAO theo dữ liệu'
base_table=table
def table(headers,rows,widths=None):
    tab=base_table(headers,rows,widths)
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement('w:'+edge)
        for k,v in [('val','single'),('sz','4'),('color','D9D9D9')]:e.set(qn('w:'+k),v)
        borders.append(e)
    tab._tbl.tblPr.append(borders)
    return tab

p('Hướng dẫn sàng lọc chính sách quản trị DAO theo dữ liệu','Title')
p('Adaptive DAO Governance  |  Hướng dẫn thao tác và thuyết trình','Subtitle')
p('Nhóm 06 PTIT  |  Ngày 02 tháng 12 năm 2026')
p('Tài liệu giải thích cách chạy khu vực mới, đọc bảng bốn cơ chế, kiểm tra Pareto và chứng minh giảm phụ thuộc thật trên phiếu quan sát. Năm phần demo cũ và kết quả V3 vẫn được giữ nguyên.')
fig('01_adaptive_overview.png','Khu vực mới chọn Draft và kết quả tham chiếu lịch sử',max_height=8.5)
p('**Phát hiện chính:** trên 37 Draft, hạ ngưỡng từ 1 triệu xuống 600 nghìn VP giữ nguyên 33 đề xuất qua, giảm pivotality từ 6 xuống 1, có 5 trường hợp giảm phụ thuộc thật. Cơ chế kết hợp chưa tạo thêm lợi ích rõ so với chỉ đổi T. Đây là ứng viên nghiên cứu tiếp theo, chưa phải khuyến nghị triển khai DAO.')
p('POI có kết quả tốt trong mẫu toàn bộ nhưng không tái hiện ở phần dữ liệu cuối kỳ. Governance có thêm đề xuất qua khi hạ T. Tài liệu giữ cả những kết quả này để tránh chỉ trình bày phương án thuận lợi.')

page('1 Mở demo và cài đặt')
step(1,'Trên máy hiện tại, mở PowerShell tại D:\\BTL_Blockchain và chạy:')
code('Set-Location -LiteralPath D:\\BTL_Blockchain\n.\\.venv-v3\\Scripts\\python.exe project.py run --port 8503')
step(2,'Mở http://127.0.0.1:8503 và chọn Adaptive DAO Governance trên thanh điều hướng. Giữ cửa sổ lệnh mở. Đổi cổng nếu cổng bận; Ctrl+C để dừng máy chủ.')
step(3,'Chọn Draft để bắt đầu. Trang mặc định đọc bộ kết quả tham chiếu đã đóng gói; không phải đợi chạy lại toàn nghiên cứu. Nếu thấy giao diện cũ, dừng đúng máy chủ, chạy lại và Ctrl+F5.')
h('Trên máy khác')
p('Giải nén toàn bộ Decentraland_BTL_Streamlit.zip, cài Python 3.12 trở lên, mở PowerShell trong thư mục vừa giải nén rồi chạy:')
code('python -m venv .venv\n.\\.venv\\Scripts\\python.exe -m pip install -r requirements-streamlit.txt\n.\\.venv\\Scripts\\python.exe project.py run --port 8503')
p('Cài thư viện lần đầu cần nguồn gói hoặc mạng. Sau cài đặt, dữ liệu và tính toán chạy ngoại tuyến; liên kết nguồn bên ngoài cần mạng khi mở. Môi trường đã kiểm tra là Windows/Python 3.14; chưa xác nhận mọi hệ điều hành hoặc thiết bị vật lý.')
h('Phân biệt ba phạm vi')
bullet('Lịch sử: giữ nguyên phiếu, VP, whale và T0 trong baseline, chỉ thay quy tắc giả định.')
bullet('Mô phỏng template thực nghiệm: lấy vector VP/lựa chọn/số ví theo loại từ phần dữ liệu đầu, thêm stress tham gia và tập trung giả định.')
bullet('Mô hình hành vi V3: kết quả và các cổng kiểm định cũ được giữ nguyên; nhánh mới không tự nâng mức xác nhận đó.')

page('2 Bấm tìm kiếm tự động')
fig('01_search_annotated.png','Ảnh trình duyệt đánh số các điều khiển cần thao tác',max_height=8.2)
table(['Số trong ảnh','Điều khiển và thao tác'],[
('45','Chọn loại Draft; chuyển POI/Governance khi muốn so phạm vi.'),
('47','Chọn ngân sách L là 2 hoặc 5 điểm phần trăm.'),
('36','Mở cấu hình tìm kiếm để xem beta, alpha và mức khảo sát.'),
('334 và 335','Nhập beta và các alpha bổ sung; dùng phân số để giữ chính xác.'),
('341 hoặc 342','Chạy nhanh dùng 4 beta định trước; đầy đủ dùng beta đã nhập. Alpha vẫn tìm theo điểm gãy chính xác.'),
('339','Nhấn Tìm phương án quản trị khả thi và chờ tiến độ hoàn tất.')],[3,13.5])
p('Các số là chú thích của ảnh chụp, không phải ID cố định của ứng dụng; khi chạy hãy bấm theo tên điều khiển. Mọi cơ chế luôn so với M0 tại T lịch sử. Thay bộ lọc không đồng nghĩa thay dữ liệu đã chạy; đọc nhãn cấu hình và chế độ tham chiếu trước khi giải thích.')

page('3 Đọc bốn cơ chế và tránh bù trừ')
fig('02_policy_table.png','Bảng so sánh bốn phương án trên cùng baseline của Draft',max_height=8)
table(['Phương án','T','Alpha'],[('M0','T0 lịch sử','1'),('QC1','T0 lịch sử','Thay đổi'),('Chỉ T','beta × T0','1'),('QC T','beta × T0','Thay đổi')],[4,7,5.5])
p('**R** là mức giảm tương đối pivotality so với M0 lịch sử; cần ít nhất 20%. Baseline pivotality bằng 0 thì R không xác định, không gán 0 hoặc 100%. **L** là tỷ lệ qua M0 trừ tỷ lệ qua mới; cần không quá 5 điểm phần trăm, ưu tiên ngân sách 2 điểm phần trăm. Thiếu nhãn đề xuất bình thường nên L vẫn chỉ là đại diện H2.')
p('Đọc cùng số chặn, qua mới và giảm phụ thuộc thật. L=(chặn−qua mới)/n có thể thấp vì hai nhóm bù trừ. L âm nghĩa qua mới nhiều hơn chặn; không được gọi là giữ nguyên quyết định. Kiểm tra bổ sung “không qua mới” giúp thấy mức cải thiện khi không thay các quyết định trượt trước đây.')
p('Draft chỉ T: R=83,33%, L=0, chặn=0, qua mới=0, giảm phụ thuộc thật=5. QC-T tương đương trên mẫu này nên giải pháp chỉ đổi T đơn giản hơn có lý do để được ưu tiên nghiên cứu.')

page('4 Pareto và nguyên nhân thay đổi')
fig('03_pareto.png','Biểu đồ Pareto và các đánh đổi của chính sách đã khảo sát',max_height=8.4)
p('Một phương án bị trội nếu có phương án khác R không thấp hơn, L không cao hơn và ít nhất một chỉ tiêu tốt hơn. Pareto không biến mọi điểm còn lại thành phương án nên triển khai; vẫn cần xem chặn/qua mới, phạm vi dữ liệu và độ ổn định.')
p('Tìm kiếm dùng chín beta đã chốt và toàn bộ điểm gãy quyết định theo alpha. Các khoảng giữa hai điểm gãy có cùng trạng thái trên phiếu quan sát. Alpha hiển thị là một điểm đại diện, không nhất thiết là duy nhất; không suy ra tối ưu trên mọi beta ngoài phạm vi đã chạy.')
p('Ở POI, chỉ T cho R=50%, L=0 và hai trường hợp giảm phụ thuộc thật. QC-T cho R=75% nhưng cũng chỉ hai trường hợp giảm phụ thuộc thật, thêm một đề xuất bị chặn. Phần R tăng thêm không chứng minh trần alpha giúp giảm phụ thuộc thật hơn.')
p('Với cùng T, nếu sau rút whale còn raw Yes<T thì capped Yes còn lại cũng<T. Giới hạn không thể giúp phần còn lại đủ ngưỡng. Vì vậy phải phân biệt xóa phụ thuộc khi vẫn qua với mất pivotality do đề xuất đã bị chặn. HHI của VP gốc cũng không giảm chỉ vì thay T hoặc alpha.')

page('5 Kiểm tra một đề xuất thật')
fig('04_real_case.png','Đề xuất thật có giảm phụ thuộc trong phép tính giữ nguyên phiếu',max_height=8.4)
p('Một ví dụ trong dữ liệu là **DAO Committee Compensation**, Draft, Snapshot QmSoXxcKtYtLD4HwChdEAHnPQxh91ZW2REWWTYrTJWyHuc. T0=1 triệu, Yes khoảng 1.303.181,52 VP, No=0; whale khoảng 339.332,79 VP.')
p('Rút đúng whale còn 963.848,73 VP: M0 trượt vì thiếu 1 triệu, nhưng ngưỡng mới 600 nghìn vẫn đạt và đa số vẫn Thuận. Đề xuất qua cả trước và sau rút theo chính sách mới. Đây là giảm phụ thuộc thật, không sửa phiếu hoặc thay danh tính whale.')
p('Trên giao diện, chọn phương án có giảm phụ thuộc thật rồi chọn đề xuất bằng tên. Bảng ví dụ so bốn cơ chế tại cùng bộ beta và alpha đang chọn, khác bảng tối ưu từng họ phía trên. Khi chọn chỉ T với alpha=1, QC1 tương đương M0 và QC-T tương đương chỉ T; chọn họ QC-T để xem trần nhỏ hơn1. Phiếu và tên đề xuất đều lấy từ dữ liệu thật.')
p('Nguồn hồ sơ ví dụ: https://governance.decentraland.org/proposal/?id=9e324210-e01d-11ec-8ad9-ab7454ba5993. Áp dụng T mới hoặc QC-T là phản thực tế của nghiên cứu, không nói Decentraland đã triển khai. Ví dụ tác dụng ngược của demo cũ vẫn được giữ ở Đối chiếu thực tế.')

page('6 Kiểm tra độ ổn định và kết quả bất lợi')
table(['Chỉ đổi T','Mẫu cuối kỳ','R','L đpt','Chặn và qua mới'],[
('POI beta .9','22 đề xuất; pivotal2→2','0%','0','0 và 0'),
('Draft beta .6','13 đề xuất; pivotal2→1','50%','0','0 và 0'),
('Governance beta .5','11 đề xuất; pivotal4→1','75%','−9,09','0 và 1')],[3.6,5.3,2,2,3.6])
p('Chọn tham số trên 2/3 đầu mỗi loại, kiểm tra 1/3 cuối. Dữ liệu đã xem trong V3 nên đây là kiểm tra thời gian khám phá, không phải xác nhận độc lập hoàn toàn. POI không tái hiện lợi ích ở cuối kỳ; Draft chỉ có hai baseline pivotal trong phần test, nên chưa đủ độ chắc chắn cho chính sách thực tế.')
p('Mô phỏng dùng 50 seed tham chiếu và 50 seed độc lập, 30 lượt mỗi seed; 27 điều kiện tham gia/tập trung/phản ứng đã chốt. Template lấy từ phần training theo loại, nhưng chính sách ABM được chọn trên lịch sử toàn bộ. Vì vậy seed mới chỉ độc lập ngẫu nhiên, không tạo xác nhận độc lập của bước chọn chính sách.')
p('Draft chỉ T đạt hai cổng ở 27/27 điều kiện trong cả hai bộ seed; bộ độc lập có R từ 25% đến 100%, L từ −15,47 đến 0,267 điểm phần trăm. L âm ở các điều kiện này có thể đi cùng nhiều đề xuất qua mới. Không lấy riêng R cao để bỏ qua sự thay đổi chuẩn thông qua.')
p('Các stress giữ tham gia .7/.85/1, lũy thừa VP .8/1/1.2 và phản ứng−.2/0/.2 là giả định, chưa phải phân bố hành vi đã đo. VP tham gia không được gọi là VP khả dụng toàn DAO. Các ví chưa thương lượng, bắt chước hoặc học hỏi trực tiếp nhau.')
p('Mở phần Kiểm chứng thời gian và mô phỏng độc lập trên giao diện để đọc từng điều kiện và số seed. Mọi trường hợp bất lợi được giữ trong CSV; không chỉ hiển thị các điều kiện đạt.')

page('7 Lời thuyết trình khoảng ba phút')
h('Không đến ba mươi giây')
p('“Nhóm xây dựng công cụ sàng lọc chính sách quản trị DAO dựa trên dữ liệu. Câu hỏi là làm sao giảm tính quyết định của ví lớn mà vẫn duy trì khả năng vận hành. Cơ chế QC1 cũ chỉ áp trần đóng góp vào ngưỡng, nên chưa chắc loại được phụ thuộc nếu phần VP còn lại vốn không đủ ngưỡng.”')
h('Ba mươi giây đến một phút')
p('“Nhóm mở rộng so sánh bốn phương án: M0 lịch sử, QC1, chỉ điều chỉnh T và kết hợp T–Alpha. Mọi phương án đều dùng cùng baseline lịch sử. Thuật toán khảo sát các beta định trước và các điểm gãy alpha chính xác; không chỉ thử thủ công vài giá trị.” Chọn Draft và chỉ bảng bốn cơ chế.')
h('Một phút đến hai phút')
p('“Trên 37 Draft, hạ T từ 1 triệu xuống 600 nghìn giữ nguyên 33 đề xuất qua, giảm pivotality từ 6 xuống 1, tức R 83,33%, L 0. Có 5 trường hợp giảm phụ thuộc thật và không chặn hay phát sinh qua mới. Kết hợp Alpha không tạo thêm lợi ích rõ trong mẫu này, vì vậy phương án đơn giản hơn là chỉ đổi T đáng nghiên cứu tiếp.”')
p('Mở đề xuất thật và kết quả sau rút. “Ở ví dụ DAO Committee Compensation, sau rút whale còn khoảng 964 nghìn VP. M0 thiếu 1 triệu nên trượt; ngưỡng 600 nghìn vẫn qua. Đây là giảm phụ thuộc mà giữ khả năng thông qua, không phải loại phụ thuộc bằng cách chặn.”')
h('Hai phút đến ba phút')
p('“Nhóm kiểm tra cả dữ liệu cuối kỳ và seed độc lập. Draft còn R 50%, L 0 trên 13 đề xuất cuối kỳ, nhưng mẫu nhỏ. POI không tái hiện lợi ích ở phần cuối, Governance có thêm đề xuất qua. Vì vậy không khẳng định chính sách tốt cho toàn DAO. Giá trị sản phẩm là tách nguyên nhân cải thiện, phát hiện bù trừ và sàng lọc ứng viên trước triển khai.”')
p('Kết thúc: “Đây là kết quả khám phá cấpB, chưa có nhãn độc lập đề xuất bình thường và mô hình hành vi chưa vượt các cổng V3. Nhóm đề xuất nghiên cứu tiếp theo theo từng loại, chưa khuyến nghị triển khai thực tế.”')

page('8 Câu hỏi phản biện và nội dung cho slide')
h('Vì sao không chỉ chọn R cao nhất')
p('R cao có thể do chặn hoặc baseline pivotal quá ít. Phải đọc cùng L, số chặn, qua mới, giảm phụ thuộc thật và kiểm tra thời gian. POI QC-T R75% có một trường hợp mất phụ thuộc do chặn, trong khi chỉ T R50% giữ nguyên kết quả.')
h('L bằng không có chắc không ảnh hưởng kết quả')
p('Không. Chặn và qua mới có thể bù nhau. Chỉ khi hai số đều0 mới nói quyết định qua/trượt trên mẫu được bảo toàn. Demo xuất riêng cả hai và bốn trạng thái chuyển đổi.')
h('Có chứng minh Alpha vô ích trong mọi DAO không')
p('Không. Trong phạm vi này, chỉ T giải thích phần lớn lợi ích và đôi khi Alpha chỉ thêm chặn. Các cơ chế, dữ liệu hoặc phản ứng khác có thể khác; không suy luận ngoài phạm vi đã kiểm tra.')
h('Mức tập trung lấy từ đâu')
p('Các tầng lịch sử lấy phân vị HHI/số ví thực tế từng loại. ABM lấy template VP quan sát và công bố HHI, Top1, Nakamoto; các lũy thừa stress là giả định. Không gọi chúng là ba mức xã hội đã được hiệu chỉnh hay VP khả dụng toàn DAO.')
h('Có thể triển khai ngay T bằng sáu trăm nghìn không')
p('Chưa. Đó là ứng viên theo dữ liệu đã dùng nhiều lần, chỉ37Draft và13mẫu cuối kỳ. Cần căn cứ quy tắc cấpA, nhãn bình thường độc lập, mô hình ngoài mẫu và đánh giá chuẩn đại diện trước quyết định thực tế.')
h('Kết luận đưa vào slide')
p('“Adaptive DAO Governance hỗ trợ lượng hóa tập trung quyền lực, thử chính sách trước triển khai và sàng lọc T–Alpha theo loại đề xuất. Dữ liệu Draft cho thấy điều chỉnh T có thể giảm phụ thuộc mà giữ thông qua; đóng góp của Alpha cần được chứng minh riêng. Công cụ công bố cả tác dụng ngược và giới hạn bằng chứng.”')

page('9 Tệp bàn giao và cập nhật báo cáo')
table(['Tệp hoặc thư mục','Nội dung'],[
('historical_all.csv.gz','Toàn bộ ứng viên lịch sử, tầng dữ liệu và trạng thái, kể cả bất lợi.'),
('best_by_type.csv và pareto.csv','Phương án dưới ngân sách2/5đpt và tập Pareto.'),
('strict_no_new.csv','Phân tích bổ sung không phát sinh qua mới.'),
('temporal_validation.csv','Chọn trên phần đầu và kiểm tra phần cuối theo thời gian.'),
('simulation_seed_results.csv.gz','Đầu ra từng seed của mô phỏng điều kiện thực nghiệm.'),
('simulation_conditions.csv','Tổng hợp mọi điều kiện, gồm kết quả không đạt.'),
('case_replays.csv','Phiếu thật được tính lại, trước/sau rút cùng whale.'),
('review và docs/ADAPTIVE_RESULTS.md','Kiểm thử, bảo toàn dữ liệu, giải thích và giới hạn.')],[6,10.5])
p('Tất cả tệp nằm trong artifacts/adaptive_governance. Hướng dẫn đầy đủ và giao thức ở docs/ADAPTIVE_RESULTS.md và docs/ADAPTIVE_PROTOCOL.md. Dựng lại lịch sử bằng python tools/run_adaptive_research.py; mô phỏng bằng python tools/run_adaptive_simulation.py.')
p('Kết quả toàn suite hiện có 753 bài đạt, một assertion đóng băng UI cũ được deselect theo quy ước đã có và được ghi rõ; kiểm thử nhánh bổ sung chạy riêng sau sửa. Dữ liệu và nghiên cứu gốc được kiểm tra bằng hash, không ghi đè V3. Kiểm tra máy khác bằng môi trường sạch trên cùng máy không thay thử phần cứng/OS khác.')
p('Đưa vào báo cáo V3 dưới dạng phụ lục mới: bất biến QC1 cùng T, thiết kế beta/alpha, so sánh bốn cơ chế, Pareto, chuyển trạng thái, giảm phụ thuộc thật, kiểm tra thời gian và ABM template. Giữ nguyên các cổng và kết luận đóng băng. Tách rõ bằng chứng lịch sửB, giả định mô phỏng và khuyến nghị nghiên cứu.')
p('Nguồn ngưỡng ba giai đoạn: https://decentraland.org/blog/project-updates/dao-committee-report-16-2. Cửa sổ theo loại và nguồn POI xem GOVERNANCE_RULE_REGISTRY_V3.csv trong RESEARCH_HANDOVER_V3; không coi ba T là quy tắc chung ở mọi thời điểm. Không khẳng định mô hình đã áp dụng thành công tại Decentraland.')
doc.save(TARGET)
print(TARGET)
