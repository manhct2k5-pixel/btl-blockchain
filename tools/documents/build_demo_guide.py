from pathlib import Path
import re
from PIL import Image
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'artifacts/huong_dan_demo'
OUT.mkdir(parents=True, exist_ok=True)
IMAGES = ROOT / 'docs/assets/demo_guide'
TARGET = OUT / 'Huong_dan_chay_va_thuyet_trinh_demo_Decentraland_DAO.docx'
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.7)
sec.left_margin, sec.right_margin = Cm(2.1), Cm(1.9)
sec.header_distance, sec.footer_distance = Cm(.7), Cm(.7)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','Heading 3','Caption','List Bullet','List Number']:
    s = doc.styles[name]
    s.font.name = 'Arial'
    s.font.color.rgb = RGBColor(0,0,0)
    s.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Arial')
    if name in ['Title','Subtitle','Heading 1','Heading 2','Heading 3']:
        for border in list(s.element.get_or_add_pPr().findall(qn('w:pBdr'))):
            border.getparent().remove(border)
normal = doc.styles['Normal']
normal.font.size = Pt(11)
normal.paragraph_format.line_spacing = 1.12
normal.paragraph_format.space_after = Pt(6)
doc.styles['Title'].font.size = Pt(25)
doc.styles['Title'].font.bold = True
doc.styles['Subtitle'].font.size = Pt(13)
for style,size in [('Heading 1',17),('Heading 2',11.5),('Heading 3',11)]:
    doc.styles[style].font.size = Pt(size)
    doc.styles[style].font.bold = True
    doc.styles[style].paragraph_format.space_before = Pt(9)
    doc.styles[style].paragraph_format.space_after = Pt(6)
doc.styles['Caption'].font.size=Pt(9)
doc.styles['Caption'].font.italic=True
doc.styles['Caption'].paragraph_format.space_after=Pt(7)
code_style = doc.styles.add_style('Command',1)
code_style.font.name='Consolas'; code_style.font.size=Pt(9)
code_style.paragraph_format.space_after=Pt(5)
code_style.paragraph_format.line_spacing=1.05
code_style.paragraph_format.left_indent=Cm(.2)
sec.different_first_page_header_footer=True
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
footer.add_run('Governance Lab  |  Trang ').font.size=Pt(8)
for field in ['PAGE']:
    e=OxmlElement('w:fldSimple');e.set(qn('w:instr'),field)
    r=OxmlElement('w:r');t=OxmlElement('w:t');t.text='1';r.append(t);e.append(r);footer._p.append(e)
doc.core_properties.title='Hướng dẫn chạy và thuyết trình demo Decentraland DAO'
doc.core_properties.subject='Hướng dẫn thao tác từng bước và lời trình bày trước giảng viên'
doc.core_properties.author='Nhóm 06 PTIT'
doc.core_properties.keywords='Streamlit, Decentraland, DAO, QC1, ABM, hướng dẫn demo'
figure_no=0


def p(text='',style=None):
    para=doc.add_paragraph(style=style)
    for i,part in enumerate(re.split(r'\*\*(.*?)\*\*',text)):
        r=para.add_run(part)
        if i%2: r.bold=True
    if style in ('Title','Subtitle'):
        borders=OxmlElement('w:pBdr')
        for edge in ['top','left','bottom','right','between','bar']:
            b=OxmlElement('w:'+edge);b.set(qn('w:val'),'nil');borders.append(b)
        para._p.get_or_add_pPr().append(borders)
    return para


def h(text): doc.add_heading(text,level=2)
def bullet(text): p(text,'List Bullet')
def step(n,text): p(f'**Bước {n}**  {text}')
def page(title):
    doc.add_page_break();doc.add_heading(title,level=1)


def code(text):
    para=p(text,'Command')
    shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'F1F3F5');para._p.get_or_add_pPr().append(shade)
    return para


def say(text):
    h('Lời nói mẫu với thầy')
    para=p('“'+text+'”')
    para.paragraph_format.left_indent=Cm(.3)
    para.paragraph_format.right_indent=Cm(.2)


def fig(name,caption,max_height=10.5):
    global figure_no
    path=IMAGES/name
    width,height=Image.open(path).size
    w=min(16.7,max_height*width/height)
    para=doc.add_paragraph();para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_after=Pt(3)
    para.paragraph_format.keep_with_next=True
    pic=para.add_run().add_picture(str(path),width=Cm(w))
    pic._inline.docPr.set('descr',caption)
    figure_no+=1
    cap=p(f'Hình {figure_no}  {caption}','Caption');cap.alignment=WD_ALIGN_PARAGRAPH.CENTER


def table(headers,rows,widths=None):
    tab=doc.add_table(rows=1,cols=len(headers));tab.alignment=WD_TABLE_ALIGNMENT.CENTER
    tab.style='Table Grid';tab.autofit=False
    if widths:
        for col,w in zip(tab.columns,widths):col.width=Cm(w)
    for cell,text in zip(tab.rows[0].cells,headers):cell.text=str(text)
    header=OxmlElement('w:tblHeader');tab.rows[0]._tr.get_or_add_trPr().append(header)
    for row in rows:
        for cell,text in zip(tab.add_row().cells,row):cell.text=str(text)
    for ri,row in enumerate(tab.rows):
        cant=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(cant)
        if widths:
            for cell,w in zip(row.cells,widths):cell.width=Cm(w)
        for cell in row.cells:
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for para in cell.paragraphs:
                para.paragraph_format.space_after=Pt(4);para.paragraph_format.space_before=Pt(4)
                para.paragraph_format.line_spacing=1.05
                for run in para.runs:
                    run.font.name='Arial';run.font.size=Pt(10)
                    run.font.color.rgb=RGBColor(0,0,0);run.bold=ri==0
            if ri==0:
                sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EDF0F4');cell._tc.get_or_add_tcPr().append(sh)
    p()
    return tab


# Page 1
p('Hướng dẫn chạy và thuyết trình demo Decentraland DAO','Title')
p('Thao tác từng bước kèm hình ảnh và lời giải thích trước giảng viên','Subtitle')
p('Governance Lab  |  Nhóm 06 PTIT  |  Cập nhật ngày 01 tháng 12 năm 2026')
p('Tài liệu giúp bạn mở ứng dụng, trình diễn cơ chế M0 và QC1, chạy mô phỏng nhiều lượt, đối chiếu phiếu thật và trả lời câu hỏi của thầy. Mỗi phần nêu rõ **bấm gì**, **kết quả cần nhìn** và **cách giải thích**.')
fig('01_giao_dien.png','Giao diện mở đầu của demo với ba phần trình bày',max_height=12.1)
p('**Thông điệp cần nhớ:** giới hạn đóng góp có sự đánh đổi. Nó có thể tạo phụ thuộc mới hoặc làm đề xuất bị chặn. Nghiên cứu hiện chưa xác định được một α tối ưu cho DAO thực tế.')
p('Tên đề tài: Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử.')

# Page 2
page('1 Lộ trình đọc và trình bày')
p('Khi tập trước ở nhà, đọc theo toàn bộ tài liệu. Khi lên báo cáo, giữ sẵn trang kịch bản và chạy theo thứ tự Khám phá cơ chế → Mô phỏng nhiều lượt → Đối chiếu thực tế.')
table(['Nội dung cần tra','Trang'],[
('Mở demo trên máy hiện tại','3'),('Chuẩn bị trên máy khác','4'),('Giải thích M0 QC1 VP và α','5'),
('Chạy các tình huống với từng ví','6 đến 9'),('Chạy ABM và đọc kết quả','10 đến 12'),
('Đối chiếu dữ liệu lịch sử','13 đến 15'),('Lời trình bày liền mạch','16'),('Câu hỏi thầy có thể đặt','17 đến 18'),
('Xử lý lỗi và danh sách chuẩn bị','19 đến 20')],[13.7,3])
h('Chuẩn bị trước giờ báo cáo')
bullet('Dùng máy đã chạy thử thành công; cắm sạc và chuẩn bị bản ZIP để dự phòng.')
bullet('Mở trình duyệt ở mức thu phóng 100% hoặc điều chỉnh để cả hai bảng M0 và QC1 cùng hiện trên máy chiếu.')
bullet('Đặt ví dụ ban đầu về mặc định: Giới hạn tạo phụ thuộc mới, α=1/3, chưa rút ví.')
bullet('Giữ bộ tham số ABM mặc định cho lần trình diễn đầu; chỉ thay một tham số mỗi lần.')
bullet('Dữ liệu thật để tất cả loại và tất cả năm; α đối chiếu lịch sử bằng 1/3.')
h('Thời lượng gợi ý')
table(['Phần','Thời gian'],[('Nêu câu hỏi và giải thích cơ chế','45 giây'),('Ba ví và thao tác rút ví','2 phút'),('Chặn đề xuất và chạy ABM','1 phút 30 giây'),('Phiếu thật và kết luận','1 phút 45 giây')],[13.7,3])
p('Nếu chỉ có 5 phút, ưu tiên ví dụ ba ví, thao tác rút ví và bộ số lịch sử 133 đề xuất. Phần ABM trình bày một lần chạy, còn các tình huống khác dùng khi thầy hỏi.')

# Page 3
page('2 Mở demo trên máy hiện tại')
step(1,'Mở thư mục dự án D:\\BTL_Blockchain bằng File Explorer hoặc VS Code.')
step(2,'Mở PowerShell tại thư mục này. Có thể bấm thanh địa chỉ của File Explorer, nhập powershell rồi nhấn Enter.')
step(3,'Chạy lần lượt hai dòng sau. Dòng đầu chuyển đúng thư mục; dòng sau dùng môi trường Python đã có của dự án.')
code(r'Set-Location -LiteralPath D:\BTL_Blockchain'+'\n'+r'.\.venv-v3\Scripts\python.exe project.py run --port 8503')
step(4,'Chờ cửa sổ lệnh hiện URL http://127.0.0.1:8503. Giữ cửa sổ PowerShell mở trong suốt buổi trình diễn.')
step(5,'Mở Chrome hoặc Edge, gõ địa chỉ dưới đây vào thanh địa chỉ. Không gõ địa chỉ vào ô tìm kiếm của demo.')
code('http://127.0.0.1:8503')
step(6,'Kiểm tra tiêu đề “Một ví lớn có thể quyết định cả DAO?” và ba phần điều hướng. Chọn Khám phá cơ chế nếu đang ở phần khác.')
h('Dấu hiệu mở đúng')
bullet('Có các mục Khám phá cơ chế, Mô phỏng nhiều lượt và Đối chiếu thực tế.')
bullet('Ví dụ mặc định có ba ví A B C với VP lần lượt 100 60 60; ngưỡng T=100.')
bullet('α=1/3 và công tắc Rút ví lớn nhất đang tắt. Cả M0 và QC1 đều thông qua.')
h('Kết thúc buổi trình diễn')
p('Quay lại PowerShell và nhấn Ctrl+C để dừng máy chủ. Chỉ đóng tab trình duyệt thì tiến trình Python có thể vẫn chạy. Địa chỉ 127.0.0.1 là máy của bạn; thầy mở địa chỉ này trên một máy khác sẽ không tự truy cập được máy bạn.')
say('Em chạy demo bằng Streamlit từ mã Python của dự án. Trình duyệt là giao diện thao tác; phần tính toán chạy trên máy này. Dữ liệu lịch sử đã được đóng gói để dùng trong buổi báo cáo.')

# Page 4
page('3 Chuyển demo sang máy khác')
step(1,'Chép tệp Decentraland_BTL_Streamlit.zip trong artifacts/streamlit_demo sang máy sẽ dùng để báo cáo.')
step(2,'Giải nén toàn bộ vào một thư mục, ví dụ D:\\Demo_DAO. Giữ nguyên các thư mục dao_demo, qc1_v3, RESEARCH_HANDOVER_V2 và RESEARCH_HANDOVER_V3.')
step(3,'Cài Python 3.11 trở lên nếu máy chưa có. Mở PowerShell ở thư mục đã giải nén và kiểm tra phiên bản.')
code('python --version')
step(4,'Tạo môi trường riêng và cài các thư viện của bản gọn. Lần cài đầu cần kết nối mạng.')
code(r'python -m venv .venv'+'\n'+r'.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt')
step(5,'Khởi động ứng dụng trên cổng 8503.')
code(r'.\.venv\Scripts\python.exe project.py run --port 8503')
step(6,'Mở http://127.0.0.1:8503, thử công tắc rút ví và mở phần Đối chiếu thực tế. Mẫu toàn bộ phải hiện 133 đề xuất.')
h('Những tệp cần có trong bản giải nén')
table(['Tệp hoặc thư mục','Vai trò'],[('app.py và project.py','Điểm chạy ứng dụng'),('dao_demo và qc1_v3','Giao diện và cơ chế tính'),('requirements-streamlit.txt','Danh sách thư viện của bản ZIP'),('RESEARCH_HANDOVER_V2/data','Phiếu lịch sử nén'),('RESEARCH_HANDOVER_V3','Bảng kết quả nghiên cứu để đối chiếu')],[7,9.7])
p('Sau khi cài xong, demo dùng dữ liệu đóng gói và có thể trình diễn ngoại tuyến. Bản gọn hỗ trợ lệnh run; các công cụ nghiên cứu và bảo trì đầy đủ nằm trong repository. Nếu dùng cổng 8501 mặc định, đổi địa chỉ truy cập tương ứng thành http://127.0.0.1:8501.')

# Page 5
page('4 Giải thích cơ chế trước khi bấm')
p('Mỗi ví có quyền biểu quyết VP và chọn Thuận Yes, Chống No hoặc phiếu trắng. T là mức VP Thuận tối thiểu mà đề xuất phải đạt theo quy tắc đang xét. α là tỷ lệ dùng để tính trần đóng góp của từng ví vào ngưỡng này.')
table(['Nội dung','M0 cơ chế gốc','QC1 giới hạn đóng góp'],[
('Điều kiện đa số','Tổng VP Yes > tổng VP No','Giữ nguyên VP gốc như M0'),
('Điều kiện ngưỡng','Tổng VP Yes ≥ T','Tổng min(VP từng ví Yes, αT) ≥ T'),
('VP của ví Yes trong phép cộng ngưỡng','Toàn bộ VP Yes','Tối đa αT từ mỗi ví'),
('VP dùng khi so Yes với No','VP gốc','VP gốc'),
('Khi rút một ví','Bỏ phiếu của đúng ví đó','Bỏ phiếu của cùng ví đó')],[4.2,6.25,6.25])
h('Cách nói công thức bằng lời')
p('M0 cần đồng thời thắng đa số và đủ ngưỡng. QC1 cũng cần hai điều kiện đó; riêng phép cộng để đạt ngưỡng, mỗi ví Yes chỉ góp tối đa α nhân T. Nếu T=100 và α=1/3, trần mỗi ví là 33⅓ VP.')
h('Ví lớn và tính quyết định')
p('Trong nghiên cứu này, ví lớn được xét là ví có VP lớn nhất và chiếm ít nhất 10% tổng VP tham gia cuộc biểu quyết. Ví đó mang tính quyết định nếu rút lá phiếu của nó làm kết quả chuyển giữa thông qua và không thông qua. Khi rút ví, VP không chuyển sang ví khác và không chọn một ví lớn mới để thay thế trong phép so sánh.')
h('Ba điểm cần nói đúng')
bullet('VP là quyền biểu quyết, không nhất thiết chỉ là số dư token trong ví.')
bullet('Một địa chỉ ví không bảo đảm tương ứng với một người sở hữu độc lập.')
bullet('α=100% cho cùng quyết định với M0. Giá trị VP hiển thị ở cột ngưỡng QC1 vẫn có thể khác M0 do công thức min(VP,T), nhưng kết quả đạt ngưỡng tương đương.')
say('Em chỉ thay cách tính đóng góp vào ngưỡng. Việc so Thuận với Chống vẫn dùng VP gốc. Vì vậy, cần xem đủ cả điều kiện đa số và điều kiện ngưỡng để giải thích kết quả.')

# Page 6
page('5 Chọn ví dụ ba ví để bắt đầu')
step(1,'Chọn Khám phá cơ chế. Nhấn Đặt lại ví dụ để đưa ứng dụng về trạng thái chuẩn.')
step(2,'Để Tình huống minh họa là Giới hạn tạo phụ thuộc mới; α là 33⅓% tương ứng 1/3.')
step(3,'Kiểm tra công tắc Rút ví lớn nhất đang tắt. Đọc ba thẻ ví ở bên phải.')
fig('02_ba_vi.png','Ba ví cùng chọn Yes trước khi rút phiếu',max_height=7.4)
table(['Ví','VP gốc','Phiếu','Đóng góp QC1 tại α bằng 1 phần 3'],[('A','100','Yes','33⅓'),('B','60','Yes','33⅓'),('C','60','Yes','33⅓')],[2,3,3,8.7])
h('Điều cần chỉ trên màn hình')
p('Ví A có VP gốc lớn nhất. Dù VP gốc của các ví khác nhau, cả ba đều vượt trần 33⅓ nên đóng góp vào ngưỡng QC1 bằng nhau. Đây là số VP được tính trong phép kiểm tra ngưỡng, không phải VP bị xóa khỏi ví.')
say('Em dùng ví dụ nhỏ để thầy có thể kiểm tra bằng tay. Cả ba ví đều chọn Thuận, với VP là 100, 60 và 60. Ngưỡng là 100. Khi đặt α bằng một phần ba, mỗi ví đóng góp tối đa ba mươi ba và một phần ba VP vào ngưỡng QC1.')

# Page 7
page('6 So sánh trước và sau khi rút ví')
step(1,'Khi chưa rút ví, nhìn hai bảng M0 và QC1. Cả hai có nhãn THÔNG QUA.')
fig('03_truoc_rut_vi.png','Đủ ba phiếu thì M0 đạt 220 VP và QC1 đạt đúng 100 VP',max_height=6.4)
step(2,'Bật Rút ví lớn nhất. Ví A hiện mờ và có nhãn ĐÃ RÚT PHIẾU. Đọc lại hai bảng.')
fig('04_sau_rut_vi.png','Rút ví A làm QC1 trượt trong khi M0 vẫn thông qua',max_height=8.1)
table(['Trạng thái','M0','QC1 tại α bằng 1 phần 3'],[('Đủ phiếu','220 ≥ 100 nên đạt','33⅓ × 3 = 100 nên đạt'),('Rút ví A','60 + 60 = 120 nên đạt','33⅓ × 2 = 66⅔ nên trượt')],[4.2,6.25,6.25])
say('Khi em rút ví A, M0 vẫn có 120 VP nên còn thông qua. QC1 chỉ còn hai lần ba mươi ba và một phần ba, thấp hơn ngưỡng 100. Như vậy, chính giới hạn này tạo một sự phụ thuộc mới vào ví A. Cần kiểm tra tác động thực tế thay vì giả định giới hạn thấp hơn luôn tốt hơn.')

# Page 8
page('7 Kiểm tra mốc 100 phần trăm và trần thấp')
step(1,'Trong ví dụ ba ví, giữ công tắc rút ví đang bật và chọn α là 100%.')
fig('06_alpha_100.png','Sau khi rút A và đặt α bằng 100 phần trăm thì cả hai cơ chế đạt 120 VP',max_height=7.2)
p('Đây là mốc kiểm tra: quyết định M0 và QC1 trùng nhau ở α=1. Nếu muốn mở lại ví dụ ban đầu, nhấn Đặt lại ví dụ.')
step(2,'Chọn tình huống Giới hạn thấp làm đề xuất bị chặn. Ứng dụng tự chọn α=10% và tắt thao tác rút ví.')
fig('07_chan_de_xuat.png','Hai ví có 100 và 20 VP nhưng QC1 chỉ tính 10 cộng 10 bằng 20 VP',max_height=6.6)
say('Ở mức 10%, mỗi ví chỉ được tính tối đa 10 VP vào ngưỡng 100. Tổng có 20 nên đề xuất đã trượt ngay khi cả hai còn bỏ phiếu. Chỉ tiêu ví quyết định có thể giảm vì không còn đề xuất được thông qua. Vì vậy em phải đọc cùng tỷ lệ thông qua và số đề xuất bị chặn.')
p('Trong tình huống này, M0 ban đầu có 120 VP và thông qua; rút ví 100 VP thì M0 trượt. QC1 tại 10% trượt cả trước và sau thao tác rút ví. Không diễn giải việc QC1 mất tính quyết định của ví lớn là bằng chứng về hiệu quả chính sách.')

# Page 9
page('8 Giải thích đa số và tình huống ví lớn quyết định')
step(1,'Chọn Phiếu Chống vẫn giữ nguyên VP. Sau đó đổi α từ mức gợi ý 50% sang 100%. Để công tắc rút ví tắt.')
fig('08_da_so_vp_goc.png','QC1 vẫn so 100 VP Thuận với 80 VP Chống dù chỉ tính 50 VP vào ngưỡng',max_height=6.4)
p('Ví A bỏ Yes với 100 VP, hai ví còn lại bỏ No với 40 VP mỗi ví. T=50. Đa số là 100 > 80. Ở α=1, QC1 tính min(100,50)=50 vào ngưỡng nên vẫn đạt. Nếu lấy 50 để so với 80 thì đã đổi sai điều kiện đa số.')
say('Em tách rõ hai phép kiểm tra. Một là Thuận lớn hơn Chống theo VP gốc. Hai là tổng đóng góp hiệu dụng phải đạt ngưỡng. Phần 50 VP trên bảng QC1 chỉ dùng cho phép kiểm tra thứ hai.')
h('Tình huống bổ sung nếu thầy hỏi')
step(2,'Chọn Một ví lớn quyết định kết quả. Mức gợi ý là α=100%. Đọc các phiếu: Yes 120, Yes 30, No 20 và Yes 10; T=100.')
p('Ban đầu Yes=160 > No=20 và đủ ngưỡng nên cả hai thông qua. Bật rút ví lớn nhất 120 VP: Yes còn 40, vẫn lớn hơn No=20 nhưng không đủ T=100. Hai cơ chế cùng trượt. Ví dụ này cho thấy một ví có thể quyết định qua điều kiện ngưỡng, ngay cả khi đa số Yes > No vẫn giữ.')
p('Trước khi chuyển sang phần tiếp theo, nhấn Đặt lại ví dụ. Những tình huống ở phần Khám phá là dữ liệu minh họa được thiết kế để dễ tính tay, không phải phiếu thật của Decentraland.')

# Page 10
page('9 Chạy mô phỏng nhiều lượt')
step(1,'Chọn Mô phỏng nhiều lượt trên thanh điều hướng hoặc nút Tiếp theo ở cuối phần Khám phá.')
step(2,'Giữ ba lựa chọn chính là α=1/3, tập trung Trung bình, tham gia Trung bình. Mở Thiết lập nâng cao và kiểm tra bộ tham số sau.')
fig('10_tham_so_mo_phong.png','Biểu mẫu mô phỏng với các tham số mặc định dùng cho tài liệu',max_height=7.4)
table(['Tham số','Giá trị chuẩn','Cách hiểu'],[('Số ví','35','Số tác tử trong quần thể'),('Số đề xuất','20','Số lượt biểu quyết'),('Tổng VP','3.000.000','Cố định trong thí nghiệm'),('Ngưỡng T','400.000','Điều kiện ngưỡng'),('Xu hướng Thuận','0,68','Tham số giả định của tác tử'),('Phản ứng tham gia','0','Giữ cùng phiếu ở M0 và QC1'),('Seed','2026','Tái lập cùng chuỗi ngẫu nhiên')],[5.3,3.3,8.1])
step(3,'Nhấn Chạy mô phỏng. Chờ kết quả và đọc dòng ĐANG HIỂN THỊ để xác nhận đúng cấu hình đã chạy.')
say('Em mở rộng từ vài ví sang một quần thể tác tử ví. VP của từng ví và hành vi tham gia được sinh theo giả định của mô hình. Em giữ seed và đặt phản ứng bằng không để hai cơ chế được so trên cùng phiếu. Phần này minh họa cách kiểm tra, chưa phải mô hình hành vi được xác nhận cho DAO thực tế.')

# Page 11
page('10 Đọc kết quả ABM và thay một tham số')
fig('09_mo_phong.png','Ba chỉ tiêu và các ô đề xuất của lần chạy mặc định',max_height=12.8)
p('Với đúng bộ tham số ở trang trước, bản demo này cho 19/20 đề xuất thông qua dưới M0 và 17/20 dưới QC1; số lượt ví lớn quyết định là 5 → 3; có 2 đề xuất bị chặn. Các con số thuộc một lần chạy tổng hợp cụ thể, không phải bộ số lịch sử 133 đề xuất.')
step(1,'Đọc đồng thời ba chỉ tiêu. Màu xanh của ô nghĩa là QC1 thông qua; cam là M0 thông qua nhưng QC1 chặn; xám là cả hai không thông qua.')
step(2,'Giữ seed 2026 và các tham số còn lại; đổi riêng α sang 100%, nhấn Chạy mô phỏng. Kiểm tra hai cơ chế cho cùng kết quả.')
step(3,'Đổi lại α=1/3 rồi nhấn Chạy. Nếu muốn thử mức tập trung Cao, chỉ đổi mức tập trung và chạy lại để dễ giải thích nguyên nhân.')
say('Trong lần chạy minh họa này, số lượt ví lớn quyết định giảm, nhưng hai đề xuất cũng bị chặn. Em đọc cả hai chiều tác động. Kết quả một seed không đủ để đề xuất α tối ưu cho DAO thực tế.')
p('Thay giá trị trong biểu mẫu chưa tự thay kết quả cũ. Sau mỗi lần chỉnh, phải bấm Chạy mô phỏng; biểu đồ và tệp tải xuống thuộc cấu hình ở dòng ĐANG HIỂN THỊ.')

# Page 12
page('11 Xem một lượt cụ thể và lưu kết quả')
step(1,'Chạy lại bộ tham số chuẩn. Trong Xem đề xuất số, chọn 7. Đây là một lượt bị chặn trong lần chạy mặc định; nếu dùng tham số khác, hãy chọn một ô màu cam hiện có.')
step(2,'Cuộn xuống hai biểu đồ. Biểu đồ trái quét sáu mức α trên cùng môi trường. Biểu đồ phải cho biết VP gốc và VP được tính của các ví trong đề xuất đang chọn.')
fig('11_bieu_do_va_xuat.png','Biểu đồ đề xuất số 7 và các nút tải kết quả',max_height=12.8)
step(3,'Mở Phiếu chi tiết và kết quả từng lượt để xem lựa chọn Yes No, VP từng ví và các kết quả thông qua. Cột đóng góp của ví No bằng 0 vì nó không cộng vào ngưỡng Yes.')
step(4,'Bấm Tải kết quả CSV để lưu từng lượt; bấm Tải cấu hình và kết quả JSON để lưu cả tham số, quần thể, đường α và kết quả. Tệp do trình duyệt tải về vị trí tải xuống của máy.')
say('Hai biểu đồ trả lời hai câu hỏi: toàn bộ thí nghiệm đổi thế nào khi thay α, và một đề xuất cụ thể thay đổi vì lá phiếu nào. Em có thể mở bảng phiếu để kiểm tra lại phép cộng và lưu cấu hình để chạy lại sau buổi báo cáo.')

# Page 13
page('12 Đối chiếu với dữ liệu lịch sử')
step(1,'Chọn Đối chiếu thực tế. Đặt α=1/3, loại đề xuất Tất cả, năm Tất cả năm.')
fig('12_lich_su_tong_quan.png','Mẫu lịch sử đầy đủ tại α bằng 1 phần 3',max_height=11.5)
table(['Chỉ tiêu','M0','QC1 tại α bằng 1 phần 3'],[('Số đề xuất trong mẫu','133','133'),('Thông qua','110','97'),('Ví lớn quyết định','25','28'),('Đề xuất bị chặn so với M0','0','13')],[7,4.85,4.85])
say('Em dùng 133 đề xuất có bằng chứng quy tắc cấp B, giữ nguyên phiếu, VP và ngưỡng lịch sử rồi chỉ thay α. Tại một phần ba, số đề xuất thông qua giảm từ 110 xuống 97, còn số trường hợp ví lớn quyết định tăng từ 25 lên 28. Đây là tác động cơ học trên mẫu lịch sử.')
p('Tỷ lệ ví lớn quyết định là 25/133≈18,80% và 28/133≈21,05%, tăng khoảng 2,26 điểm phần trăm. Mức giảm tương đối R=1−28/25=−12%, nghĩa là tăng 12% so với M0. Mất thông qua toàn mẫu L=(110−97)/133≈9,77 điểm phần trăm. Nếu tính riêng 110 đề xuất từng thông qua thì 13/110≈11,82%; đó là mẫu số khác.')

# Page 14
page('13 Kiểm tra một đề xuất thật trước và sau rút ví')
step(1,'Giữ bộ lọc toàn mẫu tại α=1/3. Chọn nhóm Phụ thuộc mới và chọn một đề xuất trong danh sách Đề xuất để kiểm tra.')
step(2,'Đọc ID, loại, năm, ngưỡng T, căn cứ quy tắc và địa chỉ ví lớn nhất. Hình dưới dùng đề xuất đầu tiên của nhóm ở bản demo hiện tại.')
fig('13_lich_su_truoc_rut.png','Kiểm phiếu của một đề xuất lịch sử khi còn đủ phiếu',max_height=6.3)
step(3,'Bật Rút ví lớn nhất trong đề xuất này. So sánh kết quả M0 và QC1, rồi đọc hai ô trước và sau rút ví.')
fig('14_lich_su_sau_rut.png','Cùng đề xuất sau khi bỏ đúng lá phiếu của ví lớn ban đầu',max_height=7.7)
say('Em kiểm tra trực tiếp một trường hợp trong nhóm phụ thuộc mới. Danh tính, VP, lựa chọn và ngưỡng được giữ nguyên. Khi bỏ cùng một ví, em đối chiếu kết quả trước và sau ở cả M0 và QC1. Phép thử cho thấy sự phụ thuộc ở chính đề xuất này; nó chưa mô tả cách cộng đồng sẽ thay đổi hành vi nếu chính sách được triển khai.')
p('Chỉ các thẻ ví lớn nhất được hiển thị để màn hình gọn; kết quả kiểm phiếu tính trên toàn bộ phiếu. Khi đổi sang đề xuất khác, công tắc rút ví được đặt lại để tránh so sánh nhầm trạng thái.')

# Page 15
page('14 Đọc toàn bộ lưới α và kết luận đúng mức')
step(1,'Trong phần lịch sử, mở Toàn bộ ví và phép tính đóng góp để kiểm tra bảng và tải CSV của đề xuất đang xem.')
step(2,'Dùng Tải kết quả toàn bộ mẫu đang lọc CSV để lưu mẫu theo loại năm và α. Nhóm Phụ thuộc mới hoặc Bị chặn chỉ chọn đề xuất chi tiết; ba chỉ tiêu đầu trang vẫn dùng toàn mẫu của bộ lọc loại năm.')
step(3,'Mở Kết luận nghiên cứu và các bảng trong báo cáo. Có thể tải bảng kết quả V3 dạng Excel.')
table(['α','Thông qua','Ví lớn QĐ','Bị chặn','Phụ thuộc mới'],[
('1','110','25','0','0'),('1/2','106','25','4','4'),('1/3','97','28','13','16'),
('1/4','84','20','26','13'),('1/5','73','21','37','15'),('1/10','19','1','91','1')],[2,3.6,3.6,3.6,3.9])
p('Bảng trên tính trên cùng 133 đề xuất cấp B, lấy từ REPLAY_SUMMARY.csv. Tại α=1/3 có 16 phụ thuộc mới, đồng thời 13 trường hợp phụ thuộc mất đi do đề xuất bị chặn: 25+16−13=28. Vì vậy mức tăng ròng 3 không có nghĩa chỉ xuất hiện 3 phụ thuộc mới.')
h('Trình bày ba giả thuyết')
bullet('H1 xét giảm tính quyết định của ví lớn. Cần đọc ước lượng, độ bất định và tác động chặn đề xuất cùng nhau.')
bullet('H2 xét duy trì đề xuất bình thường. Thiếu nhãn đề xuất bình thường độc lập nên tỷ lệ thông qua toàn mẫu chỉ là chỉ tiêu đại diện.')
bullet('H3 xét độ ổn định qua kịch bản. ABM minh họa trực tiếp không thay thế quá trình hiệu chỉnh và kiểm định mô hình.')
say('α thấp có thể giảm số trường hợp ví lớn quyết định nhưng đồng thời làm DAO khó thông qua đề xuất. Chẳng hạn 10% chặn 91 trong 110 đề xuất từng thông qua. Từ các bằng chứng hiện có, em chưa đủ cơ sở xác định một α tối ưu để khuyến nghị triển khai thực tế.')

# Page 16
page('15 Lời trình bày liền mạch trong khoảng sáu phút')
h('Mở đầu khoảng bốn mươi lăm giây')
p('“Em xin trình bày demo kiểm tra cơ chế giới hạn đóng góp quyền biểu quyết tại Decentraland DAO. Câu hỏi của em là: giới hạn mỗi ví có giảm khả năng ví lớn quyết định kết quả, đồng thời duy trì khả năng thông qua đề xuất hay không. Demo gồm ví dụ nhỏ để tính tay, mô phỏng nhiều tác tử ví và phần đối chiếu phiếu lịch sử.”')
h('Ví dụ ba ví khoảng hai phút')
p('“Ở đây có ba ví cùng chọn Thuận với 100, 60 và 60 VP; ngưỡng là 100. M0 cộng VP Thuận theo giá trị gốc. QC1 vẫn xét đa số theo VP gốc, nhưng mỗi ví chỉ đóng góp tối đa αT vào ngưỡng. Khi α bằng một phần ba, mỗi ví đóng góp ba mươi ba và một phần ba VP. Cả hai cơ chế đều thông qua.”')
p('Bật công tắc rút ví và chỉ hai bảng: “Em rút ví A, là ví lớn nhất ban đầu. M0 vẫn còn 120 VP nên thông qua. QC1 chỉ còn sáu mươi sáu và hai phần ba nên không đạt ngưỡng. Như vậy một giới hạn có thể tạo thêm phụ thuộc mới. Em đổi α về 100% để kiểm tra quyết định của hai cơ chế trùng nhau.”')
h('Chặn đề xuất và ABM khoảng một phút rưỡi')
p('“Nếu trần quá thấp, đề xuất có thể trượt ngay từ đầu. Khi đó số ví mang tính quyết định giảm chưa chứng minh hiệu quả. Ở phần mô phỏng nhiều lượt, em sinh quần thể ví giả lập, giữ seed và đặt phản ứng bằng không để so cùng phiếu. Em đọc đồng thời số đề xuất thông qua, số lượt ví lớn quyết định và số đề xuất bị chặn. Một lần chạy chỉ minh họa sự đánh đổi, chưa suy ra chính sách cho DAO thực tế.”')
h('Phiếu thật và kết luận khoảng một phút bốn mươi lăm giây')
p('“Ở phần đối chiếu, mẫu có 133 đề xuất cấp B. Em giữ nguyên phiếu, VP và ngưỡng theo lịch sử, chỉ thay α. Tại một phần ba, thông qua giảm từ 110 xuống 97, còn ví lớn quyết định tăng từ 25 lên 28; 13 đề xuất bị chặn. Em mở một trường hợp phụ thuộc mới và thử rút cùng một ví để kiểm tra nguyên nhân.”')
p('“Kết luận của em là cần xem khả năng giảm phụ thuộc cùng khả năng vận hành. Dữ liệu hiện thiếu nhãn đề xuất bình thường độc lập, còn mô hình hành vi cần đáp ứng các kiểm định cần thiết. Vì vậy, nghiên cứu chưa đủ bằng chứng đề xuất một α tối ưu cho Decentraland DAO thực tế. Em xin mời thầy chọn tham số hoặc đề xuất để em kiểm tra trực tiếp.”')
p('Nếu bị giới hạn còn 3 phút: giữ phần ba ví và rút ví, đọc bộ số 133 đề xuất, kết luận đúng mức. Dành các ví dụ khác và ABM cho phần hỏi đáp.')

# Page 17
page('16 Trả lời câu hỏi về cơ chế và phương pháp')
for question,answer in [
('Vì sao dùng Streamlit','Streamlit cho phép chạy mã Python cùng giao diện điều chỉnh tham số, biểu đồ và bảng phiếu. Nó phục vụ trình diễn và kiểm tra kết quả. Demo không thực hiện giao dịch hay bỏ phiếu thật trên blockchain.'),
('VP là số dư token phải không','VP là quyền biểu quyết gắn với địa chỉ trong dữ liệu và quy tắc đang xét. Không nên đồng nhất toàn bộ VP với số token đang nằm trực tiếp trong ví.'),
('QC1 có cắt phiếu Chống hoặc thay cách xác định đa số không','Không. Đa số Yes > No dùng VP gốc. QC1 chỉ giới hạn phần đóng góp của từng ví Yes vào phép kiểm tra ngưỡng T.'),
('Rút ví khác với chia ví thế nào','Rút ví là bỏ đúng một lá phiếu khỏi cuộc biểu quyết để đo tính quyết định. VP đó không chuyển cho ví khác. V3 tập trung ở cấp ví và không mô phỏng chia VP hoặc thí nghiệm Sybil.'),
('Vì sao chọn ví lớn nhất và mốc 10 phần trăm','Đó là định nghĩa thao tác đang dùng trong nghiên cứu: ví tham gia có VP lớn nhất và ít nhất 10% tổng VP tham gia. Đây là tiêu chí đo đã chỉ rõ, không phải bằng chứng về danh tính hay ý định thao túng.'),
('Vì sao α bằng 100 phần trăm cho cùng quyết định với M0','Nếu tổng Yes đã đạt T thì cắt riêng từng đóng góp ở mức T vẫn giữ tổng ít nhất T; nếu tổng Yes chưa đạt T thì không thể đạt ngưỡng. Đa số cũng giữ nguyên. Giá trị hiển thị VP ngưỡng có thể khác, nhưng quyết định đạt ngưỡng tương đương.'),
('Tại sao 33 phẩy 33 nhân ba không bằng 100 trên máy tính','33,33 chỉ là cách làm tròn để hiển thị. Mã quyết định dùng phân số 1/3 chính xác nên ba lần 33⅓ bằng 100 và đề xuất được thông qua ở đúng ranh giới.'),
('Các ví trong ABM làm gì','Mỗi tác tử ví có VP cố định trong thí nghiệm, xác suất tham gia và xu hướng chọn Yes. Mô hình dùng cùng nguồn ngẫu nhiên cho M0 và QC1; khi bật phản ứng giả định, xác suất tham gia có thể đổi theo cơ chế.')]:
    h(question);p(answer)

# Page 18
page('17 Trả lời câu hỏi về dữ liệu và kết luận')
for question,answer in [
('Seed dùng để làm gì','Seed giúp tái lập việc sinh quần thể và các lựa chọn ngẫu nhiên. Giữ seed và tham số sẽ tái lập cùng lần chạy. Một seed không cung cấp bằng chứng về tính ổn định trên mọi môi trường.'),
('Phản ứng bằng không có nghĩa không ai bỏ phiếu phải không','Không. Nó nghĩa là không thêm thay đổi hành vi giữa M0 và QC1 theo giả định phản ứng. Các ví vẫn có xác suất tham gia ban đầu; hai cơ chế sử dụng cùng phiếu trong trường hợp này.'),
('133 đề xuất cấp B có phải toàn bộ DAO không','Đây là mẫu có bằng chứng quy tắc cấp B được dùng để kiểm tra cơ học, không đại diện cho mọi đề xuất của DAO một cách mặc định. Cấp B không tương đương bằng chứng cấp A.'),
('Vì sao không gọi 13 đề xuất bị chặn là đề xuất xấu','Dữ liệu chưa có nhãn đề xuất bình thường hoặc chất lượng được xác minh độc lập. Bị chặn chỉ mô tả thay đổi kết quả theo quy tắc, chưa thể suy ra lợi ích hoặc thiệt hại xã hội của từng đề xuất.'),
('Vì sao số phụ thuộc tăng ba nhưng có mười sáu phụ thuộc mới','Tại α=1/3, đồng thời có 16 trường hợp mới và 13 phụ thuộc mất đi do đề xuất bị chặn. Mức thay đổi ròng là 16−13=3, nên tổng từ 25 lên 28.'),
('Nếu 10 phần trăm giảm mạnh phụ thuộc thì sao không chọn luôn','Mẫu lịch sử tại 10% chỉ còn 19 đề xuất thông qua và chặn 91 trong 110 đề xuất từng thông qua. Chỉ tiêu phụ thuộc tốt hơn phải được cân bằng với khả năng vận hành, nhãn đề xuất và độ tin cậy của mô hình.'),
('Demo chứng minh quan hệ nhân quả khi triển khai chính sách chưa','Phần lịch sử là phản thực tế cơ học giữ nguyên phiếu. Khi triển khai thật, người tham gia có thể đổi hành vi. ABM đang trình diễn dùng giả định chưa hiệu chỉnh, nên chưa xác nhận tác động chính sách ngoài thực tế.'),
('Kết quả chính và hướng nghiên cứu tiếp là gì','Kết quả là chỉ ra và kiểm tra được sự đánh đổi, gồm khả năng phát sinh phụ thuộc mới. Bước tiếp theo cần củng cố bằng chứng quy tắc, nhãn đề xuất bình thường độc lập, hiệu chỉnh hành vi và kiểm định độ ổn định trước khi khuyến nghị α tối ưu.')]:
    h(question);p(answer)

# Page 19
page('18 Xử lý sự cố khi trình diễn')
h('Không mở được địa chỉ trên trình duyệt')
p('Kiểm tra PowerShell còn chạy và có URL. Nhập đúng http://127.0.0.1:8503. Nếu đã đóng cửa sổ lệnh hoặc nhấn Ctrl+C, chạy lại lệnh khởi động ở trang 3.')
h('Báo cổng 8503 đã được dùng')
p('Nếu đó là máy chủ demo đang chạy, dùng ngay địa chỉ hiện có. Nếu cần một phiên khác, chọn cổng 8504 và mở đúng URL mới; không dừng một tiến trình lạ chỉ để giải phóng cổng.')
code(r'.\.venv-v3\Scripts\python.exe project.py run --port 8504')
h('Không tìm thấy Python hoặc không tìm thấy app.py')
p('Quay lại đúng thư mục dự án. Trên máy hiện tại, dùng đầy đủ đường dẫn .\\.venv-v3\\Scripts\\python.exe. Trên máy mới, tạo .venv theo trang 4. Nếu bản ZIP chưa giải nén đầy đủ, giải nén lại rồi mở PowerShell ngay trong thư mục chứa project.py.')
h('Báo thiếu streamlit hoặc thư viện')
p('Ở bản ZIP, cài lại đúng danh sách bằng chính Python sẽ dùng để chạy. Không trộn lệnh pip của một môi trường với python của môi trường khác.')
code(r'.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt')
h('Giao diện cũ hoặc tham số đổi nhưng số chưa đổi')
p('Với ABM, nhấn Chạy mô phỏng và đọc dòng ĐANG HIỂN THỊ. Nếu mã giao diện đã được cập nhật nhưng trình duyệt giữ trang cũ, tải lại bằng Ctrl+F5. Khi cần, Ctrl+C ở máy chủ rồi khởi động lại.')
h('Lịch sử không có đề xuất hoặc nhóm phụ thuộc mới rỗng')
p('Chọn Tất cả loại, Tất cả năm và α=1/3. Tại α=1, nhóm Phụ thuộc mới rỗng là kết quả hợp lý. Nếu ứng dụng báo thiếu nguồn dữ liệu, kiểm tra RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz có trong bản giải nén.')
h('Con số khác tài liệu')
p('Đối chiếu lần lượt α, tình huống, trạng thái rút ví, bộ lọc loại năm và seed. Số ABM thuộc một cấu hình giả lập; số lịch sử thuộc mẫu thực. Không so 20 lượt mô phỏng với 133 đề xuất như thể cùng một tập dữ liệu.')

# Page 20
page('19 Tờ nhắc nhanh trước khi báo cáo')
h('Kiểm tra trong hai phút')
for text in [
    'Máy đã cắm sạc; PowerShell đang chạy; trình duyệt mở đúng URL và máy chiếu nhìn rõ hai bảng.',
    'Khám phá ở ví dụ Giới hạn tạo phụ thuộc mới, α=1/3, rút ví tắt.',
    'ABM đặt 35 ví, 20 đề xuất, T=400.000, seed=2026, α=1/3, phản ứng=0, tập trung và tham gia Trung bình.',
    'Lịch sử để Tất cả loại, Tất cả năm và α=1/3; kiểm tra 133 đề xuất.',
    'Có bản ZIP đã giải nén và các ảnh trong Word để giải thích nếu thiết bị trình chiếu gặp sự cố.'
]:bullet(text)
h('Bốn phép tính phải nhớ')
table(['Nội dung','Phép tính'],[('Ba ví khi chưa rút','M0 100+60+60=220; QC1 33⅓×3=100'),('Sau khi rút ví A','M0 60+60=120; QC1 33⅓×2=66⅔'),('Hai ví với α bằng 10 phần trăm','QC1 10+10=20 < T=100'),('Lịch sử tại α bằng 1 phần 3','133 đề xuất; thông qua 110→97; phụ thuộc 25→28; chặn 13')],[6.2,10.5])
h('Câu kết luận cần nói rõ')
p('“Demo cho thấy phải cân bằng giảm phụ thuộc vào ví lớn với khả năng thông qua đề xuất. Các bằng chứng hiện có chưa đủ để xác định α tối ưu cho DAO thực tế.”')
h('Nguồn để kiểm tra lại trong dự án')
for text in [
    'dao_demo/engine.py và qc1_v3/mechanism.py: quy tắc quyết định, rút ví và mô phỏng ghép cặp.',
    'dao_demo/views.py: tên nút, bộ lọc và cách trình bày các kết quả đang hiển thị.',
    'RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz: phiếu lịch sử kế thừa.',
    'RESEARCH_HANDOVER_V3/REPLAY_SUMMARY.csv: bảng tổng hợp sáu mức α trên 133 đề xuất.',
    'docs/DEMO_BTL.md và project.py: hướng dẫn chạy và lệnh khởi động.'
]:p(text)
p('Các hình trong tài liệu được chụp từ demo đang chạy. Số trên hình có thể làm tròn; khi ra quyết định, chương trình sử dụng phép tính chính xác ở ranh giới ngưỡng.')

doc.save(TARGET)
print(TARGET)
print('Figures:',figure_no,'planned pages:20')
