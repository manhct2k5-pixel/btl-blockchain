"""Normalize editorial spacing only; do not touch code blocks or source files."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parent
BEFORE=r'(Python|Streamlit|pandas|numpy|Plotly|pytest|Windows|Chrome|JASSS|Proceedings|Chương|mục|mẫu số|số|gồm|có|tổng|giây|đạt|trong|từ|cổng|khóa|factor|bài|và|trên|dưới|đúng|hash|bảng|hình|công thức|đợt|nhóm|commit|seed|world|CI|pointwise|eligible|attempted|success|SPLIT|MAIN|OTHER|CAP|TW|QV|VE|SnapshotID|không|hợp|gọi|lại|với|lịch sử|HTTP|học|collection)(?=\d)'
AFTER=r'(?<=\d)(?=bài|lượt|phạm vi|tệp|phiếu|ví|đề xuất|giây|world|demo|biến thể|SnapshotID|bootstrap|draw|ô|dòng|eligible|attempted|success|MB|byte|công thức|bảng|hình|skip|lỗi|test|khóa|và|điểm|đối chứng|phút|là)'
def main():
    for p in ROOT.glob('*.md'):
        if p.name=='RUNTIME_README.md':continue
        text=p.read_text(encoding='utf-8');out=[];code=False
        for line in text.splitlines():
            if line.startswith(('~~~','```')):code=not code;out.append(line);continue
            if not code:
                line=line.replace('--server.port8502','--server.port 8502')
                line=re.sub(BEFORE,r'\1 ',line);line=re.sub(AFTER,' ',line)
                line=re.sub(r',(?!\s|\d|$)',', ',line)
                line=re.sub(r'(?<!\d),(?=\d)',', ',line)
                line=re.sub(r',(\d+ (?:bảng|hình|công thức|demo))',r', \1',line)
                line=re.sub(r'(\.md:)(?=\d)',r'\1 ',line)
                for a,b in [('4.4V2','4.4 V2'),('4.3V2','4.3 V2'),('TypeA','Type A'),('TypeB','Type B'),
                    ('schemaJSON','schema JSON'),('rawJSON','raw JSON'),('runtimeZIP','runtime ZIP'),
                    ('sourceVP','source VP'),('SnapshotID','Snapshot ID'),('seedstream','seed stream'),
                    ('demotrace','demo trace'),('bootstrapdraw','bootstrap draw'),('SPLITeligible','SPLIT eligible')]:line=line.replace(a,b)
            out.append(line)
        p.write_text('\n'.join(out)+'\n',encoding='utf-8')
if __name__=='__main__':main()
