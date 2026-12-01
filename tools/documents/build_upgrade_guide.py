"""Build a separate illustrated guide; retain the previous 20-page edition."""
from pathlib import Path
import csv
import json

# Reuse the user's established document typography, margins and figure helpers.
base = Path(__file__).with_name('build_demo_guide.py')
exec(compile(base.read_text(encoding='utf-8').split('# Page 1')[0], str(base), 'exec'), globals())
OUT = ROOT/'artifacts/demo_upgrade_20261202'
IMAGES = OUT/'ui'
TARGET = OUT/'Huong_dan_demo_T_Alpha.docx'
doc.core_properties.title = 'Hướng dẫn chạy và thuyết trình demo Decentraland DAO phiên bản T Alpha'
doc.core_properties.subject = 'Hướng dẫn năm phần kèm ảnh thực tế và kết quả khảo sát mở rộng'
original_table = table


def h(text):
    text=text.rstrip('?').replace('α=100%', 'Alpha 100 phần trăm').replace('α=1/10', 'Alpha một phần mười').replace('95%', '95 phần trăm')
    doc.add_heading(text,level=2)


def table(headers, rows, widths=None):
    tab = original_table(headers, rows, widths)
    borders = OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        element=OxmlElement('w:'+edge)
        for key,value in [('val','single'),('sz','4'),('color','D9D9D9')]:element.set(qn('w:'+key),value)
        borders.append(element)
    tab._tbl.tblPr.append(borders)
    for row in tab.rows:
        for cell in row.cells:
            margins=OxmlElement('w:tcMar')
            for edge in ['top','left','bottom','right']:
                element=OxmlElement('w:'+edge);element.set(qn('w:w'),'90');element.set(qn('w:type'),'dxa');margins.append(element)
            cell._tc.get_or_add_tcPr().append(margins)
    return tab


p('Hướng dẫn chạy và thuyết trình demo Decentraland DAO','Title')
p('Phiên bản khảo sát ngưỡng T và giới hạn Alpha','Subtitle')
p('Nhóm 06 PTIT  |  Cập nhật ngày 02 tháng 12 năm 2026')
p('Tài liệu dành cho thành viên trình bày trước giảng viên. Bạn sẽ biết cách mở demo, thao tác theo năm phần, đọc kết quả, giải thích một đề xuất thật và trả lời câu hỏi phản biện. Ảnh trong tài liệu được chụp từ phiên bản Streamlit đã chạy trên máy.')
fig('01_mechanism_desktop.png','Màn hình khám phá cơ chế của phiên bản mới',max_height=8.4)
p('**Kết luận cần nhớ:** chưa đủ bằng chứng xác định α tối ưu cho Decentraland DAO. Trong bộ mô phỏng tham chiếu đã khảo sát, cả ba ngưỡng T chưa có mức α vượt đồng thời hai chỉ tiêu trong mọi điều kiện. Đây là kết quả có phạm vi, không phải bằng chứng mọi chính sách giới hạn đều thất bại.')
p('**Lộ trình:** cơ chế → khảo sát hàng loạt → kết quả T × α → đề xuất thật → kết luận. Bản Word cũ được giữ riêng để tham khảo; khi trình diễn phiên bản mới, sử dụng tài liệu này.')

page('1 Mở demo từng bước')
step(1,'Trên máy hiện tại, mở PowerShell trong thư mục D:\\BTL_Blockchain. Chạy hai dòng sau:')
code('Set-Location -LiteralPath D:\\BTL_Blockchain\n.\\.venv-v3\\Scripts\\python.exe project.py run --port 8503')
step(2,'Mở trình duyệt tại http://127.0.0.1:8503. Giữ cửa sổ lệnh mở. Nếu báo cổng đang được dùng, đổi 8503 thành 8504 trong lệnh và địa chỉ trình duyệt.')
step(3,'Kiểm tra thanh điều hướng có đủ năm phần. Có thể mở Kết quả T × α ngay để xem bộ tham chiếu đã đóng gói, không phải chờ chạy lại toàn lưới.')
h('Cài trên máy khác')
step(1,'Giải nén toàn bộ Decentraland_BTL_Streamlit.zip vào một thư mục mới, giữ nguyên cấu trúc. Cài Python 3.12 trở lên; môi trường đã thử là Windows với Python 3.14.')
step(2,'Mở PowerShell tại thư mục vừa giải nén rồi chạy:')
code('python -m venv .venv\n.\\.venv\\Scripts\\python.exe -m pip install -r requirements-streamlit.txt\n.\\.venv\\Scripts\\python.exe project.py run --port 8503')
step(3,'Lần cài thư viện cần mạng hoặc bộ wheel/cache. Sau cài đặt, dữ liệu và tính toán của demo chạy ngoại tuyến; mở liên kết nguồn bên ngoài vẫn cần mạng.')
p('**Dừng demo:** quay lại cửa sổ lệnh, nhấn Ctrl+C. **Giao diện còn cũ:** dừng đúng máy chủ, chạy lại, sau đó Ctrl+F5. Không chép nguyên môi trường .venv-v3 sang máy khác. Bản ZIP gọn dành cho lệnh run; các công cụ nghiên cứu đầy đủ nằm trong repository.')

page('2 Hiểu đúng cơ chế trước khi bấm')
table(['Thuật ngữ','Cách giải thích'],[
('VP','Điểm quyền biểu quyết của ví trong phiếu ghi nhận; có thể phản ánh nhiều chiến lược và ủy quyền.'),
('T','Số VP Thuận tối thiểu cần đạt, đồng thời vẫn phải thắng đa số.'),
('α','Tỷ lệ xác định trần đóng góp mỗi ví Thuận vào T; trần bằng α × T.'),
('M0','Yes > No theo VP gốc và tổng VP Yes ≥ T.'),
('QC1','Yes > No theo VP gốc và tổng min(VP từng ví Yes, αT) ≥ T.'),
('Whale','Ví tham gia lớn nhất với ít nhất 10% tổng VP tham gia; hòa VP chọn ví xuất hiện trước.'),
('Pivotality','Rút phiếu của ví đã xác định làm đổi kết quả qua/trượt. Không chứng minh ý định thao túng.'),
('ABM','Mô hình đa tác tử; tác tử ở đây là ví, không mặc nhiên là một người.')],[3,13.5])
step(1,'Chọn Khám phá cơ chế và tình huống Giới hạn tạo phụ thuộc mới. Giữ α = 1/3, T = 100; ba ví đều Thuận với VP 100, 60, 60.')
step(2,'Mỗi ví chỉ tính tối đa 33⅓ VP vào T dưới QC1. Tổng đúng 100 nên cả hai cơ chế đều qua. Quyết định dùng phân số chính xác; số hiển thị có thể làm tròn.')
step(3,'Bật Rút ví lớn nhất. M0 còn 60+60=120 VP nên qua. QC1 còn 33⅓+33⅓=66⅔ VP nên trượt. Ví A trở thành quyết định dưới QC1.')
p('**Điểm cần nói rõ:** trần chỉ áp vào phép đạt T; khi so Yes và No vẫn dùng VP gốc. Rút là loại phiếu, không chuyển VP cho ví khác và không chọn whale mới. Ở α=100%, quyết định tương đương M0 dù con số đóng góp vào ngưỡng có thể được trình bày khác.')

page('3 Chạy khảo sát hàng loạt')
fig('02_batch_desktop.png','Biểu mẫu chạy mọi tổ hợp đã chọn',max_height=8.5)
step(1,'Chọn Mô phỏng nhiều lượt, giữ tab Khảo sát hàng loạt. Nhập T ngăn bằng dấu phẩy: 500000, 1000000, 6000000.')
step(2,'Giữ sáu α: 1, 1/2, 1/3, 1/4, 1/5, 1/10. Có thể thêm phân số trung gian; dùng 1/3 thay cho chuỗi thập phân dài.')
step(3,'Chọn mức tập trung, tham gia và số seed. Để diễn tập nhanh, dùng một mức mỗi loại, 2 seed và 5 đề xuất/seed. Khi báo cáo, nói rõ đây là bộ nhỏ minh họa thao tác.')
step(4,'Mở giả định quần thể nếu muốn thay ngân sách VP, xác suất hoặc phản ứng. Nhấn Chạy toàn bộ kịch bản và chờ tiến độ hoàn tất; sau đó mở Kết quả T × α.')
p('Kết quả đã chạy gắn với cấu hình hiển thị. Sửa biểu mẫu chưa thay kết quả cho đến lần chạy thành công tiếp theo; cấu hình không hợp lệ sẽ báo lỗi và giữ bộ trước đó. Tab Xem từng lượt minh họa giữ ABM cũ, với ngân sách 3 triệu VP riêng.')

page('4 Thiết kế bộ tham chiếu và phạm vi áp dụng')
table(['Thành phần','Bộ đã chạy'],[
('Ngưỡng T','500.000; 1.000.000; 6.000.000 VP'),('Giới hạn α','1; 1/2; 1/3; 1/4; 1/5; 1/10'),
('Điều kiện','3 tập trung × 3 tham gia × 3 phản ứng = 27'),('Seed và lượt','50 seed từ 2026 đến 2075; 30 đề xuất/seed'),
('Quần thể','35 ví, tổng 12 triệu VP giả định, bảo toàn ngân sách'),('Xác suất giả định','Thuận cơ sở 0,68; trắng 0,05; thiên hướng giữa ví có sai khác'),
('Đầu ra','729.000 kết quả cặp; 486 ô kịch bản; 18 ô T × α')],[4.3,12.2])
p('Ba mức T có căn cứ theo loại và thời kỳ trong registry V3. Draft dùng 1 triệu và Governance dùng 6 triệu trong cửa sổ lịch sử được hỗ trợ; 500 nghìn lấy POI trong cửa sổ cấp B năm 2025. Không áp một T cho mọi loại đề xuất hoặc mọi thời điểm. Poll có ngữ nghĩa thăng cấp riêng, không đồng nhất với M0.')
p('Ngân sách 12 triệu VP là lựa chọn thiết kế tổng hợp, không phải số VP thực tế của DAO. Ba T lần lượt bằng khoảng 4,17%, 8,33% và 50% ngân sách. Bảng chi tiết còn có T/VP tham gia trung bình để thấy ngưỡng có quá cao trong điều kiện tham gia thấp hay không.')
p('Các cơ chế dùng cùng số ngẫu nhiên theo seed; thay T hoặc α không đổi quần thể và chuỗi phiếu tiềm ẩn. Phản ứng 0 giữ nguyên phiếu. Phản ứng −0,5 hoặc +0,5 chỉ là giả định thay xác suất tham gia theo mức bị giới hạn; không phải hành vi đã đo được.')
p('Nếu người tham gia thay đổi, whale lớn nhất có thể đổi giữa hai cơ chế. Chỉ tiêu chính giữ định nghĩa whale của V3 trong từng tập tham gia; xuất riêng số lượt đổi danh tính và phép rút đúng địa chỉ whale M0 dưới QC1 để đối chiếu. Nhánh này không được gọi là tác động cơ học của cùng một ví.')
p('Mô hình này mở rộng demo lớp học. Nó không thay mô hình ABM V3 học đặc trưng quá khứ, không vượt thêm cổng kiểm định và không nâng bằng chứng lịch sử từ B lên A.')

page('5 Đọc ma trận T và Alpha')
fig('03_matrix_reference_desktop.png','Bộ tham chiếu đầy đủ với 50 seed và 27 điều kiện',max_height=9)
p('**H1:** R = 1 − tỷ lệ pivotal QC1 / tỷ lệ pivotal M0; cần R ≥ 20%. Nếu baseline pivotal bằng 0 thì R không xác định, không gán bằng 0 hoặc 100%.')
p('**Chỉ tiêu đại diện H2:** L = tỷ lệ thông qua M0 − QC1; cần L ≤ 5 điểm phần trăm. Do chưa có nhãn độc lập đề xuất bình thường, không gọi đây là kiểm định đầy đủ H2.')
p('**H3 đại diện:** cả hai điều kiện phải đạt trong mọi kịch bản đã chọn. Xanh: cả hai đạt toàn bộ; vàng: một cổng đạt toàn bộ; đỏ: không cổng nào đạt toàn bộ; xám: có R chưa xác định. Có thể vài kịch bản riêng lẻ đạt dù ô tổng hợp chưa đạt.')
p('Trong bộ tham chiếu này, cả ba T chưa tìm được α đủ điều kiện trong sáu mức đã khảo sát. Chưa có ô xám ở cấp tổng hợp 50 seed; khi chạy nhỏ hoặc T quá cao, ô xám vẫn có thể xuất hiện. Không suy ra khoảng α liên tục từ các điểm rời rạc.')

page('6 Mở một ô và giải thích bất định')
fig('10_cell_detail_reference_desktop.png','Chọn T và α để xem từng điều kiện thay vì chỉ nhìn trung bình',max_height=8.5)
step(1,'Dùng bộ chọn Ngưỡng T cần phân tích và Giới hạn α cần phân tích bên dưới ma trận. Đọc R thấp nhất, L cao nhất và số điều kiện đạt cả hai.')
step(2,'Mở bảng từng mức tập trung, tham gia và phản ứng. Xem đồng thời pass M0/QC1, pivotal M0/QC1, blocked, phụ thuộc mới và mất phụ thuộc do bị chặn.')
step(3,'Mở Độ ổn định qua seed và khoảng bất định 95%. Khoảng được lấy bằng bootstrap seed cặp, chỉ là bất định Monte Carlo của mô hình giả định; không phải CI nhân quả cho DAO và chưa hiệu chỉnh nhiều phép thử.')
p('**Ví dụ đọc tỷ lệ:** pivotal 25→20 nghĩa là giảm tương đối 20%, không phải giảm 20 điểm phần trăm. Pass 110/133→97/133 mất 13/133 = 9,77 điểm phần trăm. R và L khác đơn vị; không cộng thành điểm tùy ý.')
p('Hai cực trị R thấp nhất và L cao nhất trong một ô có thể thuộc hai kịch bản khác nhau. Đường biểu đồ trung bình chỉ mô tả xu hướng; quyết định khả thi dựa mọi điều kiện. Nhấn Chuẩn bị gói kết quả ZIP rồi tải về để giữ cấu hình, bảng tổng hợp, từng seed và từng lượt.')

page('7 Đề xuất thật và căn cứ lịch sử')
fig('05_case_overview_desktop.png','Đề xuất về quy trình thay đổi thành viên DAO Committee',max_height=7.4)
p('Tên gốc: **Establish a Formal Process for Adding/Removing DAO Committee Members**. Nội dung đề nghị quy trình thay đổi thành viên Committee, gồm tiếp nhận ứng viên, phỏng vấn và bỏ phiếu cuối; đây là bản Draft để cộng đồng xem xét.')
p('Đề xuất bỏ phiếu từ 28/03/2022 đến 04/04/2022 theo UTC, loại Draft, ngưỡng T = 1.000.000 VP, 25 ví tham gia. Tổng Thuận 2.078.227,97 VP, Chống 0; ví lớn nhất có khoảng 1.056.124,22 VP, chiếm 50,82% VP tham gia.')
p('Trạng thái hồ sơ gốc là passed; M0 tính lại cũng qua. Trạng thái đã thực thi là trường khác và không được suy ra từ thông qua phiếu. Dữ liệu lưu có enacted=false.')
p('Mở Nội dung đề xuất, ID và nguồn kiểm chứng để xem toàn văn, Snapshot ID, địa chỉ whale, hồ sơ governance và nguồn quy tắc. Metadata được nối bằng đúng ID, không lấy nhầm liên kết đề xuất tiền đề trong nội dung.')
p('Quy tắc Draft 1 triệu có căn cứ báo cáo DAO ngày 07/02/2022 và registry V3. Bằng chứng vẫn ở cấp B, chưa có ràng buộc triển khai/cấu hình chính xác cấp A. Áp QC1 bên dưới là phản thực tế nghiên cứu, không nói DAO đã triển khai QC1.')

page('8 Rút cùng ví trên đề xuất thật')
fig('07_case_withdraw_desktop.png','Ở α bằng một phần ba rút whale khiến QC1 trượt nhưng M0 vẫn qua',max_height=7.6)
step(1,'Chọn Đối chiếu thực tế, để α = 1/3. Trước khi rút, M0 qua và QC1 có khoảng 1.242.749,73 VP hiệu dụng nên cũng qua.')
step(2,'Bật Rút đúng ví lớn nhất trong cả M0 và QC1. M0 còn 1.022.103,75 VP ≥ 1 triệu; QC1 còn 909.416,40 VP < 1 triệu nên trượt. Đây là phụ thuộc mới.')
table(['α','QC1 trước rút','QC1 sau rút','Diễn giải'],[
('1','Qua','Qua','Tương đương quyết định M0'),('1/2','Qua','Qua','Giữ qua sau rút trong trường hợp này'),
('1/3','Qua','Trượt','Phụ thuộc mới'),('1/4','Qua','Trượt','Phụ thuộc mới'),
('1/5','Trượt','Trượt','Đã bị chặn từ đầu'),('1/10','Trượt','Trượt','Đã bị chặn từ đầu')],[2,3,3,8.5])
p('Không chọn lại ví lớn thứ hai sau khi rút. α=1/2 có vẻ thuận lợi trong ví dụ này nhưng một đề xuất không đủ chứng minh tối ưu cho cả DAO. Bảng cả sáu mức và toàn bộ ví có thể tải CSV để kiểm tra phép tính.')

page('9 Vì sao mô phỏng khác lịch sử')
p('Phần đối chiếu cùng điều kiện sử dụng đúng vector VP và T của đề xuất thật, nhưng tạo phiếu giả định: 50 seed × 10 lượt, xác suất tham gia 70%, Thuận 68%, trắng 5%. Đây là mô phỏng có điều kiện để giải thích cơ chế, không phải dự báo ngược hoặc mô hình đã hiệu chỉnh.')
matched=list(csv.DictReader((OUT/'experiments/real_case_matched_simulation.csv').open(encoding='utf-8-sig')))
table(['α','Pass M0','Pass QC1','Pivotal M0','Pivotal QC1'],[
    [r['alpha']]+[f'{float(r[k])*100:.1f}%' for k in ['m0_pass_rate','qc1_pass_rate','m0_pivotal_rate','qc1_pivotal_rate']] for r in matched],[2,3.5,3.5,3.7,3.8])
p('Trong lịch sử, 25 ví được quan sát đều bỏ Yes. Trong mô phỏng, ví có thể không tham gia hoặc bỏ No/trắng; tổng VP Thuận và điều kiện đa số vì vậy khác. Giữ VP và T giống nhau không làm hành vi của hai mẫu trở nên tương đương.')
p('Ở α=1/3, tỷ lệ qua giả định chỉ 7,8%, trong khi phiếu lịch sử đầy đủ qua. Đây là kết quả của giả định xác suất, không phải bằng chứng phiếu lịch sử sai. Không được bỏ các lượt bất lợi hoặc đổi xác suất sau khi nhìn kết quả để làm hai mẫu khớp.')
p('Nếu thầy hỏi khả năng ứng dụng, có thể trả lời: công cụ giúp thử trước cơ chế trên dữ liệu quan sát và nhiều giả định, nhận diện rủi ro chặn/phụ thuộc mới, rồi xác định bằng chứng còn thiếu. Chưa đủ để khuyến nghị DAO triển khai mức α cụ thể.')
h('Toàn bộ 133 đề xuất vẫn ở đâu')
p('Mở Nâng cao · Đối chiếu toàn bộ 133 đề xuất. Có thể đổi α, loại, năm và nhóm Phụ thuộc mới/Bị chặn/Tất cả, chọn một đề xuất, rút whale và tải phiếu hoặc bảng kết quả. Mẫu gồm 37 Draft, 32 Governance và 64 POI; nguồn cấp B.')

page('10 Đọc đúng xu hướng khi Alpha giảm')
history=json.loads((OUT/'experiments/historical_regression.json').read_text(encoding='utf-8'))
table(['α','Qua M0→QC1','Pivotal M0→QC1','Bị chặn','Phụ thuộc mới'],[
    [r['alpha'],f"{r['m0_pass']} → {r['qc1_pass']}",f"{r['m0_pivotal']} → {r['qc1_pivotal']}",r['blocked'],r['new_pivotal']] for r in history],[2,4,4.4,2.7,3.4])
p('Khi giữ nguyên phiếu, hạ α làm tổng đóng góp vào ngưỡng không tăng, nên khả năng thông qua không tăng. Nhưng pivotality có thể không đơn điệu: trần làm một đề xuất đang qua phụ thuộc vào whale; hạ tiếp có thể chặn cả đề xuất, khiến whale không còn làm đổi kết quả.')
p('Vì vậy, đường ví lớn quyết định tăng ở α thấp không tự động là lỗi. Nó không đếm số ví trở nên giàu hơn hoặc số “cá mập” tăng lên; nó đếm số đề xuất đổi kết quả khi rút ví lớn đã xác định. Mẫu số là mọi đề xuất đủ điều kiện, không chỉ đề xuất qua hoặc có whale.')
p('Tại α=1/3 trên 133 đề xuất: thông qua 110→97, pivotal 25→28, có 13 đề xuất bị chặn và 16 phụ thuộc mới. R = −12% cho thấy pivotality tăng tương đối; L = 9,77 điểm phần trăm vượt mức cho phép. Không gọi α=1/3 là phương án hiệu quả cho mẫu gộp này.')
p('Tại α=1/10, pivotal chỉ còn 1 nhưng số qua cũng chỉ còn 19. Chỉ nhìn pivotality thấp sẽ bỏ qua chi phí rất lớn. Đây là lý do demo trình bày các chỉ tiêu cùng nhau và không cộng thành một điểm tổng hợp tùy ý.')

page('11 Kết luận trình bày với giảng viên')
fig('09_policy_conclusion_desktop.png','Kết luận chính sách được tách khỏi kết quả mô phỏng minh họa',max_height=8.2)
p('**Kết quả bộ tham chiếu:** với mỗi T trong ba mức, chưa tìm được α thỏa đồng thời H1 và chỉ tiêu đại diện H2 trong mọi điều kiện đã khảo sát. Ở T=6 triệu, α=1/5 có R thấp nhất 21,56% nhưng L cao nhất 46,73 điểm phần trăm; đạt giảm phụ thuộc vẫn không đủ.')
p('**Kết quả lịch sử:** replay sáu mức trên 133 đề xuất cấp B không có mức đủ cả hai chỉ tiêu ở mẫu gộp. Đây là phản thực tế giữ phiếu; chưa mô tả hành vi sau triển khai.')
p('**Kết luận nghiên cứu:** chưa đủ bằng chứng xác định α tối ưu cho Decentraland DAO. Thiếu nhãn đề xuất bình thường, chưa có bằng chứng cấp A và mô hình hành vi V3 chưa đạt đầy đủ cổng kiểm định. Khảo sát tổng hợp mới không nâng mức bằng chứng này.')
p('**Đóng góp:** phân biệt điều kiện đa số/ngưỡng, kiểm tra rút ví, chỉ ra phụ thuộc mới và chi phí chặn, cung cấp quy trình sàng lọc theo T có thể tái lập. Kết quả âm hoặc chưa đủ điều kiện vẫn là kết quả nghiên cứu cần báo cáo.')

page('12 Kịch bản trình bày từ phút không đến phút ba')
h('0 phút đến 1 phút 10 giây')
p('Mở Khám phá cơ chế, giữ ví dụ ba ví và α=1/3. Nói: “Nhóm kiểm tra xem giới hạn đóng góp của mỗi ví có giảm quyền quyết định của ví lớn mà vẫn duy trì khả năng thông qua đề xuất hay không. QC1 chỉ giới hạn phần tính vào ngưỡng T; đa số vẫn dùng VP gốc.”')
p('Bật rút ví A rồi chỉ hai kết quả: “M0 còn 120 VP nên qua. QC1 chỉ còn 66⅔ VP nên trượt. Vậy áp trần có thể tạo phụ thuộc mới; không phải cứ hạ α là tốt.” Tắt rút hoặc đặt lại để giữ trạng thái rõ ràng.')
h('1 phút 10 giây đến 2 phút 05 giây')
p('Mở Mô phỏng nhiều lượt, tab khảo sát hàng loạt. Nói: “Một α có thể tốt ở một điều kiện nhưng không ổn định ở điều kiện khác. Công cụ chạy mọi tổ hợp T, α, mức tập trung, tham gia và seed; dùng chung nguồn ngẫu nhiên để so sánh cặp.”')
p('Chỉ ba T, số seed và mục giả định: “Ngưỡng có căn cứ theo loại và thời kỳ; 12 triệu VP là ngân sách mô phỏng, không phải tổng VP thực tế của DAO. Mặc định phản ứng bằng 0 để xét cơ học; nhánh phản ứng khác 0 chỉ là độ nhạy giả định.”')
p('Có thể chạy bộ nhỏ để chứng minh nút hoạt động, nhưng phải nói đúng cấu hình bộ nhỏ. Nếu thời gian ngắn, mở Kết quả ngay từ phiên mới để dùng bộ tham chiếu đầy đủ; tránh chờ cả lưới trong giờ báo cáo.')
h('2 phút 05 giây đến 3 phút 25 giây')
p('Mở ma trận và chỉ dòng mô tả cấu hình. Nói: “H1 cần giảm tính quyết định ít nhất 20%; H2 hiện chỉ có chỉ tiêu đại diện toàn mẫu, cần mất thông qua không quá 5 điểm phần trăm. Muốn ổn định thì phải đạt cả hai ở mọi điều kiện.”')
p('Chỉ màu và mở một ô: “Trong bộ tham chiếu 729 nghìn kết quả cặp, cả ba T chưa có mức đủ điều kiện. Ví dụ T=6 triệu, α=1/5 có giảm phụ thuộc nhưng mất thông qua quá lớn. Màu dùng ước lượng điểm; bảng seed và khoảng Monte Carlo cho biết bất định, chưa phải kiểm định chính sách thực tế.”')

page('13 Kịch bản trình bày đến phút sáu')
h('3 phút 25 giây đến 4 phút 45 giây')
p('Mở Đối chiếu thực tế. Nói: “Đây là đề xuất thật năm 2022 về quy trình thay đổi thành viên DAO Committee, không phải dữ liệu giả. Đề xuất dạng Draft, 25 ví, T=1 triệu; mọi phiếu quan sát đều Thuận. Trạng thái hồ sơ là passed. Áp QC1 là giả định của nghiên cứu.”')
p('Để α=1/3 và bật rút đúng ví lớn. Nói: “Trước khi rút cả hai đều qua. Sau rút, M0 còn khoảng 1,022 triệu VP vẫn qua; QC1 còn khoảng 909 nghìn, thấp hơn 1 triệu nên trượt. Đây là phụ thuộc mới. α=1/2 giữ được thông qua sau rút ở trường hợp này, nhưng một đề xuất không chứng minh tối ưu toàn DAO.”')
p('Mở nguồn nếu cần. Chỉ bảng sáu α rồi nói về mô phỏng cùng VP/T: “Lịch sử có 25 ví đều Thuận, còn mô phỏng cho phép vắng mặt và No/trắng, nên kết quả khác là hệ quả giả định. Nhóm không dùng nó để xác nhận dự báo.”')
h('4 phút 45 giây đến 6 phút 10 giây')
p('Mở Kết luận nghiên cứu. Nói: “Ở α=1/3 trên 133 đề xuất, số qua giảm 110 xuống 97, số đề xuất có whale quyết định tăng 25 lên 28. Có 13 trường hợp bị chặn và 16 phụ thuộc mới. Vì vậy không thể chỉ nhìn chỉ tiêu pivotality.”')
p('Kết thúc: “Đóng góp là làm rõ đánh đổi và đưa ra công cụ sàng lọc có thể tái lập theo T. Nhóm chưa đủ bằng chứng khuyến nghị mức α cụ thể cho DAO: thiếu nhãn bình thường, quy tắc mới ở cấp B và mô hình hành vi chưa đạt đủ cổng kiểm định. Chưa tìm được trong lưới này không có nghĩa mọi chính sách đều thất bại.”')
h('Nếu còn thời gian hoặc thầy yêu cầu')
p('Chuẩn bị ZIP kết quả để tải cấu hình và bảng chi tiết. Mở Nâng cao để đối chiếu một đề xuất khác trong 133 trường hợp. Không thay tham số tùy tiện để tìm kết quả đẹp ngay trong giờ báo cáo; nếu thử độ nhạy, nói rõ cấu hình và phạm vi kết luận đã thay đổi.')

page('14 Câu hỏi về cơ chế và kết quả')
qas=[
('Vì sao α càng thấp đôi khi ví lớn càng quyết định?', 'Trần thấp làm phần đóng góp còn lại sau rút không đủ T. Hạ tiếp có thể chặn đề xuất từ đầu, khiến pivotality lại giảm; đường này không bắt buộc đơn điệu.'),
('Biểu đồ có nói số cá mập tăng không?', 'Không. Nó đo tỷ lệ đề xuất đổi kết quả khi rút whale đã xác định. Không đo số ví giàu hay chủ sở hữu tài sản.'),
('QC1 có cắt VP của phiếu Chống hoặc đa số không?', 'Không. Yes > No dùng VP gốc. Chỉ tổng đóng góp của ví Yes vào ngưỡng T bị áp min(VP,αT).'),
('α=100% có giống M0 không?', 'Có về quyết định qua/trượt với cùng phiếu và T, kể cả T=0. Con số effective Yes có thể khác raw Yes nhưng điều kiện đạt T tương đương.'),
('T=0 có tự động qua không?', 'Không. Điều kiện ngưỡng khi đó không ràng buộc, nhưng vẫn phải Yes > No. Không ai tham gia hoặc tất cả trắng thì không qua.'),
('Rút ví Chống có thể là pivotal không?', 'Có. Nếu rút No làm đa số đổi từ trượt sang qua thì kết quả đổi. Chỉ tiêu rút phiếu xét đổi kết quả hai chiều, không chỉ qua thành trượt.'),
('Nếu không có whale hoặc baseline pivotal bằng 0?', 'Không có whale thì không ghi nhận pivotal do rút whale. Baseline pivotal bằng 0 khiến mức giảm tương đối R không xác định; ô tổng hợp xám nếu có điều kiện như vậy.'),
('Tại sao không chọn α=1/10 khi pivotal rất thấp?', 'Phải đồng thời xem số đề xuất bị chặn và pass loss. Trên 133 đề xuất, α=1/10 chỉ còn 19 trường hợp qua, nên chi phí không đáp ứng chỉ tiêu đại diện H2.')]
for question,answer in qas:h(question);p(answer)

page('15 Câu hỏi về bằng chứng và ứng dụng')
qas=[
('Với mỗi T Alpha nào tốt nhất?', 'Bộ tham chiếu hiện chưa có mức đáp ứng mọi điều kiện tại cả ba T. Nếu một cấu hình khác có nhiều mức đạt, demo liệt kê tất cả điểm đã khảo sát, không ép chọn bằng điểm tổng hợp.'),
('Không tìm được có nghĩa đề tài thất bại không?', 'Không. Kết quả xác định giới hạn của cơ chế và các đánh đổi. Chỉ được nói không có nghiệm trong phạm vi đã kiểm tra, không phủ định mọi chính sách.'),
('Đã kiểm định H2 và H3 đầy đủ chưa?', 'Chưa. Thiếu nhãn độc lập đề xuất bình thường nên pass loss toàn mẫu chỉ là đại diện H2. Mọi kịch bản tổng hợp đạt cũng không thay kiểm định mô hình hành vi và bằng chứng chính sách.'),
('Vì sao nguồn lịch sử chỉ cấp B?', 'Có căn cứ quy tắc theo thời kỳ nhưng chưa gắn chắc cấu hình/triển khai chính xác với từng đề xuất như cấp A. Khớp kết quả hồ sơ không tự nâng cấp bằng chứng.'),
('Đã tính VP được ủy quyền thế nào?', 'Dùng điểm vp cuối cùng của Snapshot đúng một lần cho mỗi phiếu ví; không cộng thêm số dư hoặc vp_by_strategy. Không suy ra một địa chỉ là một người và không xác định toàn bộ chủ ủy quyền.'),
('Cùng seed có đảm bảo giống lịch sử không?', 'Không. Seed giúp tái lập mô phỏng và so sánh cặp; không biến giả định xác suất thành hành vi thực tế. Các thiếu hụt kiểm định V3 vẫn còn.'),
('Khoảng 95% có chứng minh α tốt cho DAO không?', 'Không. Đây là khoảng Monte Carlo qua seed của mô hình giả định, chưa hiệu chỉnh nhiều phép thử; khác CI cụm tháng trong nghiên cứu V3 và không là bằng chứng nhân quả.'),
('Cần gì trước khi đề xuất triển khai?', 'Cần nhãn bình thường độc lập, quy tắc và cấu hình được xác minh, mô hình hành vi vượt cổng ngoài mẫu, phân tích ổn định và phản ứng sau giới hạn. Demo hiện là công cụ sàng lọc và giải thích.')]
for question,answer in qas:h(question);p(answer)

page('16 Kiểm tra lỗi thường gặp và tái lập')
table(['Hiện tượng','Cách xử lý'],[
('Không tìm thấy Python','Cài Python 3.12+ và kiểm tra python --version; trên máy dự án dùng đúng .venv-v3.'),
('Thiếu Streamlit hoặc thư viện','Cài requirements-streamlit.txt bằng chính Python sẽ chạy ứng dụng.'),
('Cổng bận','Đổi --port và mở đúng URL mới; không tắt tiến trình không biết chủ sở hữu.'),
('Thay tham số nhưng số vẫn cũ','Nhấn Chạy toàn bộ kịch bản; đọc nhãn cấu hình đã commit, không nhầm với biểu mẫu đang sửa.'),
('Ô xám','Có điều kiện baseline pivotal=0; xem chi tiết, không tự đổi R thành 0 hoặc 1.'),
('Không có α phù hợp','Đây có thể là kết quả đúng. Xem lý do R/L và điều kiện; không sửa tiêu chí để tạo ô xanh.'),
('Chưa có file tải ZIP','Nhấn Chuẩn bị gói kết quả ZIP rồi tải; chạy mới sẽ xóa bản chuẩn bị cũ.'),
('Bảng rộng trên điện thoại','Vuốt ngang vùng bảng; các điều khiển và nội dung chính vẫn xếp theo màn hình.')],[5,11.5])
p('**Tái lập đầy đủ từ repository:** python tools/run_demo_grid.py. Cấu hình đã chốt nằm trong docs/EXPERIMENT_T_ALPHA_PROTOCOL.md. Mọi đầu ra mới vào artifacts/demo_upgrade_20261202, không ghi đè RESEARCH_HANDOVER_V3.')
p('**Tệp bàn giao:** experiments/all_results.zip chứa cấu hình và kết quả từng lượt; các CSV và ba PNG nằm cạnh ZIP. Gói ứng dụng là artifacts/streamlit_demo/Decentraland_BTL_Streamlit.zip. Mã băm trong manifest giúp kiểm tra đúng file.')
p('**Kiểm tra:** 734 bài đạt trong 17 nhóm, có một assertion đóng băng UI cũ được deselect theo quy ước đã có và được ghi rõ. Dữ liệu 177.802 phiếu không có trùng đề xuất–ví hoặc VP sai; 11.195 tệp được bảo vệ giữ nguyên hash. Xem docs/UPGRADE_REVIEW_20261202.md và review/test_results.json để biết phạm vi, ngoại lệ và những việc chưa xác minh.')

page('17 Nguồn và nội dung cần bổ sung vào báo cáo')
p('Hồ sơ đề xuất thật: https://decentraland.org/governance/proposal/?id=5fd09520-ae73-11ec-87a7-6d2a41508231')
p('Snapshot ID: QmchxF8CU2ehk9svKfZUSUCpzqwEsFG6ZDEanQhmdiaEaL. Metadata và body lưu ngoại tuyến ở dao_demo/data/proposal_metadata.json.gz; phiếu lấy từ proposal_cards V2 và raw Snapshot/governance, nối bằng ID chính xác.')
p('Nguồn quy tắc ba giai đoạn: https://decentraland.org/blog/project-updates/dao-committee-report-16-2. Registry và lịch sử truy cập nguồn: RESEARCH_HANDOVER_V3/GOVERNANCE_RULE_REGISTRY_V3.csv và SOURCE_REFRESH_V3.csv. Nguồn POI forum24018 không truy cập lại được qua công cụ web trong phiên nâng cấp; dùng bản lưu V3, không nâng mức bằng chứng.')
h('Cập nhật báo cáo dưới dạng phụ lục mới')
bullet('Giữ nguyên protocol, kết quả đóng băng và kết luận V3; thêm phụ lục độ nhạy tổng hợp T × α với ngày chốt cấu hình, seed, nguồn ngẫu nhiên và toàn bộ dữ liệu đầu ra.')
bullet('Tách quần thể VP giả định khỏi ngưỡng có căn cứ lịch sử theo loại và thời kỳ. Không thay ngưỡng quan sát của đề xuất thật bằng ngưỡng thử mới.')
bullet('Gọi kết quả là các điểm α đủ điều kiện trong lưới hoặc chưa tìm được; không gọi miền liên tục hay tối ưu chính sách nếu chưa có chứng minh tương ứng.')
bullet('Thêm ví dụ DAO Committee, phụ thuộc mới, mất pivotality do chặn và đối chiếu toàn bộ 133 đề xuất để tránh chọn mẫu thuận lợi.')
bullet('Giữ rõ H2 đại diện, H3 đại diện, CI Monte Carlo và mô hình hành vi chưa vượt cổng; chưa có khuyến nghị triển khai.')
h('Giới hạn việc kiểm tra bản demo')
p('Đã thử trên Windows, giao diện trình duyệt desktop/tablet/mobile và môi trường Python mới trên cùng máy. Chưa thử máy chiếu thật, thiết bị di động vật lý, mọi hệ điều hành hoặc triển khai DAO. Các kiểm tra đó cần được phân biệt với kết quả kiểm thử tự động và ảnh mô phỏng kích thước màn hình.')

OUT.mkdir(parents=True,exist_ok=True)
doc.save(TARGET)
# Human-readable guide in Markdown shares exactly the same verified prose.
markdown=[]
for para in doc.paragraphs:
    text=para.text.strip()
    if text:
        prefix='# ' if para.style.name=='Title' else '## ' if para.style.name=='Heading 1' else '### ' if para.style.name=='Heading 2' else ''
        markdown.append(prefix+text)
(ROOT/'docs/DEMO_BTL.md').write_text('\n\n'.join(markdown)+'\n',encoding='utf-8')
print(TARGET)
