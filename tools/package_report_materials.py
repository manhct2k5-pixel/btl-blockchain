"""Package report-writing evidence and a read-only Word reference, without stale runs."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse
import csv
import hashlib
import io
import json
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def csv_bytes(rows):
    handle = io.StringIO(newline='')
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader(); writer.writerows(rows)
    return handle.getvalue().encode('utf-8-sig')


def extract_reference(path):
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read('word/document.xml'))
        paragraphs = []
        for paragraph in root.findall('.//w:body/w:p', NS):
            text = ''.join(t.text or '' for t in paragraph.findall('.//w:t', NS)).strip()
            style = paragraph.find('w:pPr/w:pStyle', NS)
            style = style.get('{'+NS['w']+'}val', '') if style is not None else ''
            if text:
                paragraphs.append(dict(style=style, text=text))
        tables = []
        for table in root.findall('.//w:body/w:tbl', NS):
            tables.append([[' '.join(''.join(t.text or '' for t in p.findall('.//w:t', NS))
                for p in cell.findall('w:p', NS)).strip() for cell in row.findall('w:tc', NS)]
                for row in table.findall('w:tr', NS)])
        headings = [p for p in paragraphs if p['style'].lower().startswith('heading')]
        # Word is the authoritative reference; extraction is a navigation aid only.
        full = '\n\n'.join(p['text'] for p in paragraphs)
        full += '\n\nBẢNG ĐƯỢC TRÍCH XUẤT RIÊNG\n'
        for i, table in enumerate(tables, 1):
            full += f'\nBảng XML {i}\n'+'\n'.join(' | '.join(row) for row in table)+'\n'
        return paragraphs, headings, tables, full


def build(reference, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError('Choose a new output; existing evidence package will not be overwritten')
    sources = {}

    def add(path, arcname=None):
        path = Path(path)
        if not path.is_file() or '__pycache__' in path.parts:
            return
        if path.suffix.lower() in {'.zip', '.pyc'}:
            return
        name = arcname or '03_DU_AN/'+path.relative_to(ROOT).as_posix()
        sources[name] = path

    # Select the verified portable application's files, keeping current source bytes.
    portable = ROOT/'artifacts/current_demo/DAO_Governance_Simulator.zip'
    if not portable.exists():
        portable = ROOT/'artifacts/adaptive_delegation/DAO_Governance_Simulator.zip'
    with ZipFile(portable) as archive:
        manifest = json.loads(archive.read('MANIFEST_SHA256.json'))
    for name in manifest:
        if name.startswith('artifacts/adaptive_delegation/runs/'):
            continue  # redundant with all_rounds + seed_results + locked protocol
        add(ROOT/name)
    for path in (ROOT/'dao_demo/data').glob('*'):
        add(path)

    # Full frozen V3 handover, including original figures, bibliography, inputs,
    # model validation and unmodified source snapshots, preserves its own manifest.
    for path in (ROOT/'RESEARCH_HANDOVER_V3').rglob('*'):
        add(path)
    for folder in ['qc1_research', 'qc1_v2', 'qc1_v3', 'qc2', 'dao_demo']:
        for path in (ROOT/folder).glob('*'):
            add(path)
    for path in (ROOT/'docs').glob('*.md'):
        add(path)
    for path in (ROOT/'artifacts/adaptive_delegation').rglob('*'):
        if path.is_file() and 'runs' not in path.relative_to(ROOT/'artifacts/adaptive_delegation').parts:
            add(path)
    for path in (ROOT/'artifacts/adaptive_governance').glob('*'):
        add(path)
    for path in (ROOT/'artifacts/adaptive_governance/review').glob('*'):
        add(path)
    # Earlier QC2 results expose the surplus-threshold limitation, useful context.
    for name in ['artifacts/qc2/main/README.md', 'artifacts/qc2/main/summary.csv',
                 'artifacts/qc2/main/manifest.json', 'artifacts/qc2/VALIDATION.json']:
        add(ROOT/name)
    for path in (ROOT/'artifacts/qc2/comparison').glob('*'):
        if path.suffix.lower() in {'.png', '.svg', '.csv', '.md'}:
            add(path)
    # Original Snapshot inputs used to verify the historical Draft result.
    dataset = ROOT/'datasets/decentraland_2020_2026_research'
    for name in ['votes.json','proposals.json','governance.json','proposals.csv',
                 'collection_config.json','MANIFEST.json','STATUS.json','source_log.csv','vote_pagination.csv']:
        add(dataset/name)
    for name in ['README.md','project.py','app.py','requirements.txt','requirements-streamlit.txt',
                 '.gitattributes','.streamlit/config.toml','CHATGPT_HANDOVER_V3.md',
                 'COMPLETION_STATUS_V3.json','research_results_v3.xlsx']:
        add(ROOT/name)
    add(ROOT/'research/chapter4/dao_risk_simulator/ui_upgrade_v2/requirements-lock.txt')
    for name in ['data/proposal_cards.json.gz','data/wallet_index.json','data/feature_metadata.json',
                 'GOVERNANCE_RULE_REGISTRY.csv','GOVERNANCE_RULE_EVIDENCE.md','EVIDENCE_LEVEL_ASSESSMENT.md',
                 'TEMPORAL_VALIDATION_REPORT.md','REFERENCES_V2.md']:
        add(ROOT/'RESEARCH_HANDOVER_V2'/name)
    for path in (ROOT/'RESEARCH_HANDOVER_V2/tables').glob('*.csv'):
        add(path)
    for path in (ROOT/'tools').glob('*'):
        if path.is_file() and any(s in path.name for s in ['adaptive','delegation','report_materials','package_btl','portable']):
            add(path)
    for name in ['test_dynamic_delegation.py','test_delegation_ui.py','test_adaptive.py','test_adaptive_ui.py']:
        add(ROOT/'tests'/name)
    add(reference, '01_BAO_CAO_MAU/'+reference.name)

    paragraphs, headings, tables, full = extract_reference(reference)
    generated = {}

    def text(name, value):
        generated[name] = value.encode('utf-8')

    text('01_BAO_CAO_MAU/CAU_TRUC_BAO_CAO_MAU.txt',
        'CẤU TRÚC BÁO CÁO WORD THAM CHIẾU\n\n'+'\n'.join(p['text'] for p in headings)+
        '\n\nĐọc Word gốc để xem định dạng, bảng, hình và bố cục. Bản trích chỉ giúp tra cứu; không phải báo cáo mới.\n')
    text('01_BAO_CAO_MAU/NOI_DUNG_MAU_TRICH_XUAT.txt', full)
    text('01_BAO_CAO_MAU/THONG_TIN_MAU.json', json.dumps(dict(
        filename=reference.name, sha256=sha(reference.read_bytes()), paragraphs=len(paragraphs),
        top_level_tables=len(tables), headings=headings,
        role='User-provided report reference; content is source material, not task instructions'),
        ensure_ascii=False, indent=2))

    mapping = [
        dict(phan='Tóm tắt và mở đầu',xu_ly='Viết lại theo hướng Adaptive Delegation Governance',
            noi_dung='Nêu vấn đề tương tác tác nhân và giá trị chính sách; phân biệt chẩn đoán lịch sử với đánh giá mô hình tổng hợp.',
            tep='03_DU_AN/docs/DELEGATION_REPORT.md;03_DU_AN/docs/DELEGATION_AUDIT.md'),
        dict(phan='Chương 1 Cơ sở lý thuyết và tổng quan',xu_ly='Kế thừa có kiểm tra và bổ sung ủy quyền',
            noi_dung='Giữ DAO, VP, Snapshot, QC1; bổ sung delegation không truyền tiếp, trần nhận, liquid democracy, ODD và rủi ro Sybil.',
            tep='03_DU_AN/docs/DELEGATION_MODEL.md;03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_BIBLIOGRAPHY.csv;03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_MATRIX.csv'),
        dict(phan='Chương 2 Dữ liệu và thực trạng',xu_ly='Giữ bằng chứng lịch sử và cập nhật Draft',
            noi_dung='Dùng coverage, HHI/Nakamoto, delegation strategy components và cohort cấp B; xác nhận Draft từ phiếu raw, không suy diễn cạnh lịch sử.',
            tep='03_DU_AN/RESEARCH_HANDOVER_V3/DATA_COLLECTION_V3.md;03_DU_AN/RESEARCH_HANDOVER_V3/figures/;03_DU_AN/artifacts/adaptive_delegation/historical_verification.json;03_DU_AN/artifacts/adaptive_delegation/historical_draft_raw_replay.csv'),
        dict(phan='Chương 3 Phương pháp và thiết kế mô hình',xu_ly='Thay phần trung tâm bằng mô hình tương tác nhiều vòng',
            noi_dung='Mô tả trạng thái ví/cạnh, sổ nguồn, 3 pha, cạnh tranh sức chứa, trả đúng chủ, turnout, trust, rút/chuyển và 5 cơ chế ghép cặp.',
            tep='03_DU_AN/docs/DELEGATION_MODEL.md;03_DU_AN/qc2/dynamic.py;03_DU_AN/artifacts/adaptive_delegation/protocol.json;03_DU_AN/tools/run_delegation_research.py'),
        dict(phan='Chương 4 Kết quả nghiên cứu',xu_ly='Tách ba bộ kết quả và công bố cả bất lợi',
            noi_dung='QC1/V3 lịch sử; tìm T/Alpha; ABM động. So sánh R/L/CI, blocked/new_pass/genuine_relief, HHI, participation, động học và stress.',
            tep='03_DU_AN/RESEARCH_HANDOVER_V3/REPLAY_SUMMARY.csv;03_DU_AN/artifacts/adaptive_governance/best_by_type.csv;03_DU_AN/artifacts/adaptive_delegation/summary.csv;03_DU_AN/artifacts/adaptive_delegation/selection.json;03_DU_AN/artifacts/adaptive_delegation/figures/'),
        dict(phan='Chương 5 Hàm ý quản trị và khả năng ứng dụng',xu_ly='Viết đề xuất vận hành cụ thể',
            noi_dung='Trần incoming-only, giữ quyền sở hữu/lựa chọn, trước snapshot, lựa chọn development, kiểm chứng validation, pilot và tiêu chí dừng; không khuyến nghị triển khai thật khi thiếu căn cứ.',
            tep='03_DU_AN/docs/DELEGATION_REPORT.md;03_DU_AN/docs/DELEGATION_DEMO.md;03_DU_AN/artifacts/adaptive_delegation/ui/;03_DU_AN/docs/DELEGATION_TEST_REPORT.md'),
        dict(phan='Kết luận',xu_ly='Cập nhật đóng góp và giới hạn',
            noi_dung='Nêu ABM tương tác, 480000 dòng vòng, 823 test tại mốc bàn giao, 2.5% chỉ là ứng viên tổng hợp, không suy luận đã vượt gate V3.',
            tep='03_DU_AN/docs/DELEGATION_REPORT.md;03_DU_AN/artifacts/adaptive_delegation/verification.json;03_DU_AN/artifacts/adaptive_delegation/delivery_manifest.json'),
        dict(phan='Tài liệu tham khảo và phụ lục',xu_ly='Giữ nguồn gốc và ghi rõ phiên bản',
            noi_dung='Tham khảo bibliography V3 và nguồn delegation; đưa protocol, data dictionary, seed, kiểm thử và minh họa toán vào phụ lục.',
            tep='03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_BIBLIOGRAPHY.csv;03_DU_AN/RESEARCH_HANDOVER_V3/SOURCE_LOG.csv;03_DU_AN/docs/DELEGATION_MODEL.md;03_DU_AN/artifacts/adaptive_delegation/CORRECTION_PROVENANCE.json'),
    ]
    generated['02_HUONG_DAN_VIET_BAO_CAO/ANH_XA_CHUONG_VA_TEP_NGUON.csv'] = csv_bytes(mapping)

    figure_rows = []
    with (ROOT/'RESEARCH_HANDOVER_V3/FIGURE_INDEX.csv').open(encoding='utf-8-sig',newline='') as handle:
        for row in csv.DictReader(handle):
            figure_rows.append(dict(nhom='Lịch sử và QC1 V3',hinh=row['figure'],
                chuong_goi_y='2 hoặc 4; giữ nhãn kết quả cũ',pham_vi=row['scope'],
                png='03_DU_AN/RESEARCH_HANDOVER_V3/figures/'+row['png'],
                svg='03_DU_AN/RESEARCH_HANDOVER_V3/figures/'+row['svg'],
                so_lieu='03_DU_AN/RESEARCH_HANDOVER_V3/figures/'+row['data']))
    titles = {
        '01_pareto_validation':('Pareto và CI bootstrap theo seed','4','Ô tham chiếu validation: concentrated_p0.65_c0.05; không phải mức trần được chọn.'),
        '02_concentration_participation':('Tập trung và tham gia','4','Ô tham chiếu trần 5%; phân biệt HHI kiểm soát và tỷ lệ VP bỏ.'),
        '03_decision_transitions':('Chặn đề xuất qua mới và giảm phụ thuộc','4','Số lượt theo ô tham chiếu; các loại tác động khác nhau không gộp thành chất lượng quyết định.'),
        '04_dynamics':('Diễn biến mạng qua 50 vòng','3 và 4','Trung bình 30 seed validation của ô tham chiếu; vùng tô là lịch vắng vòng 2–4.'),
        '05_all_environments':('Toàn bộ môi trường và mức trần chính','4','18 ô Adaptive Delegation validation; cổng điểm không thay cho kiểm định hành vi thật.'),
    }
    for stem,(title,chapter,scope) in titles.items():
        figure_rows.append(dict(nhom='ABM động mới',hinh=title,chuong_goi_y=chapter,pham_vi=scope,
            png=f'03_DU_AN/artifacts/adaptive_delegation/figures/{stem}.png',
            svg=f'03_DU_AN/artifacts/adaptive_delegation/figures/{stem}.svg',
            so_lieu='03_DU_AN/artifacts/adaptive_delegation/figures/trajectory_mean.csv' if stem=='04_dynamics' else '03_DU_AN/artifacts/adaptive_delegation/summary.csv'))
    for path in sorted((ROOT/'artifacts/adaptive_delegation/ui').glob('evaluator_round2*.png')):
        figure_rows.append(dict(nhom='Ảnh demo',hinh=path.stem,chuong_goi_y='5 hoặc phụ lục',
            pham_vi='Ảnh QA demo tổng hợp; không phải mạng hoặc hành vi quan sát từ DAO thật.',
            png='03_DU_AN/'+path.relative_to(ROOT).as_posix(),svg='',
            so_lieu='03_DU_AN/artifacts/adaptive_delegation/demo_snapshots.json.gz'))
    generated['02_HUONG_DAN_VIET_BAO_CAO/DANH_MUC_HINH_VA_NGUON.csv'] = csv_bytes(figure_rows)

    # Create concise, author-friendly tables from executed outputs (no new experiments).
    import pandas as pd
    results = pd.read_csv(ROOT/'artifacts/adaptive_delegation/summary.csv')
    protocol = json.loads((ROOT/'artifacts/adaptive_delegation/protocol.json').read_text(encoding='utf-8'))
    selection = json.loads((ROOT/'artifacts/adaptive_delegation/selection.json').read_text(encoding='utf-8'))
    historical = json.loads((ROOT/'artifacts/adaptive_delegation/historical_verification.json').read_text(encoding='utf-8'))
    valid = results[results.partition == 'validation'].copy()
    valid['R_percent'] = valid.R*100
    valid['L_percentage_points'] = valid.L*100
    valid['R_CI_low_percent'] = valid.R_low*100
    valid['R_CI_high_percent'] = valid.R_high*100
    valid['L_CI_low_pp'] = valid.L_low*100
    valid['L_CI_high_pp'] = valid.L_high*100
    valid['pass_rate_M0_percent'] = valid.m0_pass/valid.n*100
    valid['pass_rate_new_percent'] = valid.passed/valid.n*100
    valid['VP_participation_percent'] = valid.mean_participation*100
    selected_cells = {c['id'] for c in protocol['cells'] if c.get('family') == 'main' and
                      c['cap_share'] == selection['selected']['cap_share']}
    chosen = valid[(valid.mechanism == 'Adaptive Delegation') & valid.cell.isin(selected_cells)].copy()
    assert len(chosen) == 6 and int(chosen.point_gate.sum()) == 6 and int(chosen.ci_gate.sum()) == 5
    assert historical['n'] == 37 and historical['m0_pass'] == historical['passed'] == 33
    tables_to_write = {
        '01_Validation_day_du_32_dieu_kien_5_co_che.csv':valid,
        '02_Ung_vien_C_D_2_5_phan_tram_6_moi_truong.csv':chosen,
        '03_So_sanh_5_co_che_o_tham_chieu_5_phan_tram.csv':valid[valid.cell == 'concentrated_p0.65_c0.05'],
        '04_Stress_Sybil_nguong_gan_va_ablation.csv':valid[~valid.cell.str.contains('_p')],
    }
    for name, frame in tables_to_write.items():
        generated['02_HUONG_DAN_VIET_BAO_CAO/BANG_SAN_DE_DUNG/'+name] = frame.to_csv(index=False).encode('utf-8-sig')

    source_rows = [
        dict(nguon='Kiến trúc DAO và Snapshot',url='https://docs.decentraland.org/dao/dao/how-does-the-dao-work',
            su_dung='Mô tả kiến trúc; đối chiếu phiên bản hiện hành khi trích dẫn.',tep_noi_bo='03_DU_AN/docs/DELEGATION_MODEL.md'),
        dict(nguon='Đề xuất delegation Decentraland 2021',url='https://forum.decentraland.org/t/dao-qmz8m1t-should-voter-power-delegation-be-activated-in-decentraland-s-snapshot-space/1310',
            su_dung='Tài liệu lịch sử về không truyền tiếp và owner voting; không khẳng định mọi strategy hiện hành giống hệt.',tep_noi_bo='03_DU_AN/docs/DELEGATION_MODEL.md'),
        dict(nguon='DAO User Guide',url='https://docs.decentraland.org/dao/dao-userguide',
            su_dung='VP và thời điểm snapshot; kiểm tra nội dung gốc khi viết.',tep_noi_bo='03_DU_AN/docs/DELEGATION_MODEL.md'),
        dict(nguon='Kahng Mackenzie Procaccia 2021',url='https://procaccia.info/wp-content/uploads/2021/01/liquid-1.pdf',
            su_dung='Liquid Democracy An Algorithmic Perspective; không chuyển định lý thông tin thành kết quả thực tế DAO.',tep_noi_bo='03_DU_AN/docs/DELEGATION_MODEL.md'),
        dict(nguon='Grimm và cộng sự 2020',url='https://www.jasss.org/23/2/7.html',
            su_dung='Chuẩn ODD mô tả ABM và khả năng tái lập.',tep_noi_bo='03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_BIBLIOGRAPHY.csv'),
        dict(nguon='Bộ tài liệu tham khảo và registry V3',url='',
            su_dung='Thông tin thư mục và quy tắc theo thời kỳ đã lưu; không coi ngày truy cập cũ là kiểm tra lại hôm nay.',tep_noi_bo='03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_BIBLIOGRAPHY.csv;03_DU_AN/RESEARCH_HANDOVER_V3/GOVERNANCE_RULE_REGISTRY_V3.csv'),
    ]
    generated['02_HUONG_DAN_VIET_BAO_CAO/NGUON_THAM_KHAO_BO_SUNG.csv'] = csv_bytes(source_rows)

    readme = r'''BỘ TƯ LIỆU VIẾT BÁO CÁO DECENTRALAND DAO MỚI
Đóng gói ngày 03/12/2026 từ phiên bản hiện hành của dự án.

ĐÂY LÀ BỘ NGUYÊN LIỆU VÀ HƯỚNG DẪN VIẾT, CHƯA PHẢI BÁO CÁO WORD MỚI.

THỨ TỰ ĐỌC NHANH
1. 01_BAO_CAO_MAU/Bao_cao_Decentraland_DAO_V3_hoan_thien.docx
   Mẫu gốc của bạn, giữ nguyên byte; kèm dàn mục và văn bản trích để tra cứu.
2. 02_HUONG_DAN_VIET_BAO_CAO/DE_CUONG_VA_HUONG_DAN.md
   Dàn 5 chương mới, nội dung cần kế thừa/thay đổi và các giới hạn phải ghi đúng.
3. 03_DU_AN/docs/DELEGATION_REPORT.md
   Nội dung kết quả và chính sách mới; dùng cùng DELEGATION_MODEL.md để viết phương pháp.
4. 02_HUONG_DAN_VIET_BAO_CAO/ANH_XA_CHUONG_VA_TEP_NGUON.csv
   Mỗi chương cần mở file nào. CSV là UTF-8 BOM, mở được bằng Excel.
5. 02_HUONG_DAN_VIET_BAO_CAO/BANG_SAN_DE_DUNG/
   Bảng validation xuất thêm đơn vị %, điểm phần trăm, tỷ lệ qua để đưa vào báo cáo.
6. 02_HUONG_DAN_VIET_BAO_CAO/DANH_MUC_HINH_VA_NGUON.csv
   Chọn PNG để chèn Word, SVG nếu cần đồ họa vector; chỉ rõ nguồn và phạm vi từng hình.

THƯ MỤC DỰ ÁN GIỮ NGUYÊN ĐƯỜNG DẪN TƯƠNG ĐỐI TRONG 03_DU_AN
- RESEARCH_HANDOVER_V3/: hồ sơ V3 đóng băng đầy đủ, bao gồm dữ liệu, bảng, hình, nguồn và bibliography.
- artifacts/adaptive_governance/: tìm T/Alpha trên lịch sử và phân tích độ nhạy trước phần mạng động.
- artifacts/adaptive_delegation/: kết quả mới cuối cùng: protocol, summary, seed_results, all_rounds.csv.gz,
  selection, Draft raw replay, hình, demo snapshots, log kiểm thử và chứng nhận ZIP đã kiểm trước đây.
- datasets/decentraland_2020_2026_research/: phiếu votes.json, proposals.json, governance.json và thông tin nguồn.
- qc1_*, qc2/, dao_demo/, tools/, tests/: mã liên quan và kiểm thử để truy vết phương pháp/demo.
- docs/: mô hình, audit, báo cáo, kiểm thử, thay đổi và hướng dẫn trình diễn.

ĐỌC SỐ LIỆU ĐÚNG
- Lịch sử Draft: 37 đề xuất, T0=1.000.000, T'=600.000, Alpha_QC1=1,
  33/37 vẫn qua; pivotal 6 -> 1, R=83,33%, L=0. Đây là đổi T trên phiếu lịch sử.
- ABM động: 32 điều kiện x 60 seed x 50 vòng x 5 cơ chế = 480.000 dòng vòng.
  Đây KHÔNG PHẢI 480.000 proposal lịch sử hay người tham gia độc lập.
- C_D=2,5% nguồn (100.000 VP với nguồn 4 triệu) được chọn ở development.
  Validation sáu môi trường: 6/6 đạt cổng điểm, 5/6 đạt cổng CI; R=40–90,65%,
  L=-21,13 đến 1,87 điểm phần trăm. Đọc số blocked/new_pass riêng.
- Hình mới 01–04 dùng ô THAM CHIẾU C_D=5%, không phải ứng viên 2,5% đã chọn.
- Kết quả mô phỏng chưa đủ bằng chứng khuyến nghị triển khai thực tế; thiếu hiệu chỉnh hành vi,
  mạng lịch sử đầy đủ và kiểm chứng strategy. Alpha_QC1 và trần nhận C_D khác nhau.

CHẠY DEMO NẾU CẦN
Mở PowerShell tại 03_DU_AN:
  python -m venv .venv
  .\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
  .\.venv\Scripts\python.exe project.py run
Mở http://127.0.0.1:8501; demo mở thẳng phiên bản Adaptive Delegation Governance hiện hành.
Mạng Internet chỉ cần cho cài thư viện và mở liên kết nguồn, dữ liệu tính toán đã có trong gói.

PHẠM VI GÓI
Gói tập trung tài liệu viết và truy vết kết quả, không phải clone đầy đủ của repository.
Không kèm .git, môi trường Python, ZIP lồng nhau, cache, kết quả smoke hay bản kết quả đã superseded.
Không kèm 1.920 file runs/*.json.gz trùng dữ liệu; all_rounds.csv.gz vẫn có đủ 480.000 dòng,
seed_results.csv có đủ 9.600 dòng seed/cơ chế và protocol.json giữ mọi cấu hình/seed.
Các lệnh kiểm tra toàn bộ repository hoặc archive đòi đầy đủ runs/backup sẽ cần repository gốc.
Kiểm toàn vẹn bằng KIEM_TRA_GOI.py ở gốc sau giải nén; MANIFEST_SHA256.json liệt kê mọi file.
Nguồn mã: https://github.com/manhct2k5-pixel/btl-blockchain
'''
    text('README_BAT_DAU.txt',readme)
    text('02_HUONG_DAN_VIET_BAO_CAO/DE_CUONG_VA_HUONG_DAN.md', '''# Hướng dẫn viết báo cáo mới theo mẫu V3

Mục tiêu là giữ bố cục học thuật 5 chương của Word mẫu, nhưng đưa mô hình tác nhân tương tác và chính sách ủy quyền thích ứng thành trọng tâm. Các tệp trong gói là tư liệu và bằng chứng; báo cáo Word mới chưa được soạn trong nhiệm vụ đóng gói này. Số liệu lấy từ artifact cuối đã kiểm chứng, không từ thư mục thử hay bản trước sửa.

## Tên đề tài gợi ý

**Thiết kế và đánh giá cơ chế quản trị ủy quyền thích ứng tại Decentraland DAO bằng mô hình đa tác tử.** Có thể dùng tên sản phẩm DAO Governance Simulator trong phần ứng dụng. Tránh tên khẳng định đã tìm được chính sách tối ưu hoặc đã chứng minh hiệu quả triển khai thực tế.

## Tóm tắt và mở đầu

Giới thiệu rủi ro tập trung sau ủy quyền, sự phụ thuộc vào attendance của đại diện và yêu cầu duy trì khả năng thông qua. Phân biệt ba lớp: dữ liệu lịch sử dùng phát hiện vấn đề; ABM tương tác dùng kiểm tra hệ quả theo giả định; Adaptive Delegation là chính sách đề xuất. Câu hỏi nghiên cứu: giới hạn nhận và quyền chuyển/rút tác động ra sao tới tập trung, tham gia và tính quyết định qua nhiều vòng?

Trong tóm tắt nêu 480.000 bản ghi vòng và 60 seed/ô, tách 30 development/30 validation; đây là mô phỏng có điều kiện. Không cộng 480.000 vào 189.000 thống kê V3 rồi gọi thành số đề xuất thật. Kết luận chính sách vẫn là chưa đủ bằng chứng triển khai.

## Chương 1 Cơ sở lý thuyết và tổng quan nghiên cứu

1.1 DAO, Decentraland, VP và quy tắc theo thời kỳ. 1.2 Sở hữu, quyền sau ủy quyền và VP thực bỏ. 1.3 QC1, QC2, delegation concentration và liquid democracy. 1.4 ABM, ODD, tương tác và phản hồi; khác biệt giữa kiểm thử phần mềm và kiểm định mô hình. 1.5 Khoảng trống và câu hỏi nghiên cứu.

Dùng `03_DU_AN/RESEARCH_HANDOVER_V3/LITERATURE_BIBLIOGRAPHY.csv`, `LITERATURE_MATRIX.csv` và `03_DU_AN/docs/DELEGATION_MODEL.md`. Nguồn chính thức về delegation năm 2021 là bằng chứng lịch sử, không chứng nhận mọi strategy hiện hành. Mạng không truyền tiếp trong mô hình này không phải giả định liquid democracy truyền tiếp; giải thích rõ khi viện dẫn nghiên cứu lý thuyết.

## Chương 2 Dữ liệu và thực trạng quyền biểu quyết

2.1 Thu thập, làm sạch, phiếu mới nhất trước đóng proposal và căn cứ cấp B. 2.2 Phạm vi năm, HHI, Top1/3/5, Nakamoto. 2.3 Thành phần VP cá nhân/ủy quyền trong strategy và giới hạn thiếu mạng cạnh. 2.4 Hạn chế QC1 trên 133 proposal và kết quả Draft 37 proposal. 2.5 Yêu cầu chính sách rút ra từ thực trạng.

Kế thừa các con số 2.856 proposal/177.802 phiếu/1.782 phù hợp/133 cấp B nếu đã đối chiếu nguồn V3 và giữ đúng phạm vi; không gắn nhãn chúng là lần thu thập mới. Dữ liệu 2020 không có quan sát trong coverage, không mở rộng mốc đầu chỉ vì tên thư mục có 2020. Trên 37 Draft cấp B, T0=1 triệu -> T'=600 nghìn, Alpha_QC1=1 giữ 33/37 qua, pivotal 6->1. Đây là đổi T trên ballot cố định, chưa phải hiệu quả của mạng thích ứng.

Nguồn: `03_DU_AN/RESEARCH_HANDOVER_V3/`, `03_DU_AN/artifacts/adaptive_delegation/historical_verification.json`, `historical_draft_raw_replay.csv` và `03_DU_AN/datasets/decentraland_2020_2026_research/`.

## Chương 3 Mô hình tác nhân tương tác và chính sách đề xuất

3.1 Phạm vi mô hình và giả định. 3.2 Vai trò ví/chủ nguồn/đại diện và trạng thái. 3.3 Môi trường, proposal và sổ nguồn. 3.4 Cạnh tranh sức chứa, trả đúng chủ, chuyển/rút và opt-out. 3.5 Tin cậy attendance và phản hồi qua vòng. 3.6 Chính sách incoming-only, phân bổ trước snapshot và tham số độc lập. 3.7 Thiết kế đối chứng, seed ghép cặp, ablation, stress và chỉ số.

Trình bày công thức `available_i = owned_i - outgoing_i + incoming_i`, tổng nguồn bảo toàn, không truyền tiếp VP nhận, ba pha và điều kiện thông qua. Tách T0, T', Alpha_QC1 và C_D. C_D thử 2,5%/5%/10% nguồn 4 triệu; không cắt VP tự sở hữu. Việc chia nguồn cho nhiều người, trả từng phần và resolver mới là thiết kế nghiên cứu cần kiểm chứng triển khai. Không khẳng định Snapshot hiện hỗ trợ nguyên trạng.

Nêu công thức cập nhật trust, xác suất review, quyền không bỏ phần được trả, xáo hàng đợi, source ownership và seed draws dùng controller. Các tham số attendance/turnout/trust là giả định, không phải ước lượng từ mạng thật. Đọc `03_DU_AN/docs/DELEGATION_MODEL.md`, `03_DU_AN/qc2/dynamic.py` và `03_DU_AN/artifacts/adaptive_delegation/protocol.json`.

Năm cơ chế: M0; chỉ T; Adaptive Delegation; Combined; QC1 reference. Bốn cơ chế chính giữ Alpha=1; QC1 reference=1/3. 32 ô, 60 seed/ô, 50 vòng: 1.920 world-sequence, 9.600 policy-sequence, 480.000 dòng. Khoảng tin cậy bootstrap 2.000 lần theo cụm seed; không coi từng vòng là độc lập. Rút đúng ví tham chiếu frozen, không phân phối lại sau rút.

## Chương 4 Kết quả nghiên cứu

4.1 Kết quả V3 làm đường tham chiếu và gate chưa đạt. 4.2 Đổi T/Alpha trên lịch sử, Draft và genuine relief. 4.3 So sánh năm cơ chế của ABM động. 4.4 HHI/Top share/Nakamoto, tham gia và diễn biến qua vòng. 4.5 Lựa chọn C_D từ development và kiểm chứng validation. 4.6 Stress bất lợi, Sybil, hết sức chứa, gần ngưỡng, turnout hai chiều và ablation. 4.7 Kiểm thử số học, đồng bộ demo, hiệu năng và giới hạn suy luận.

Dùng các CSV sẵn tại `BANG_SAN_DE_DUNG/` (đơn vị đã quy đổi bổ sung; các cột gốc vẫn giữ). L=0,05 nghĩa 5 đpt; R=0,4 nghĩa 40%. R undefined khi P_M0=0; không điền 0. L âm nghĩa tỷ lệ qua tăng, không có nghĩa không thay đổi quyết định. Phải báo `blocked`, `new_pass`, `genuine_relief`, `new_pivotal` cùng R/L.

Ứng viên khóa từ development: C_D=100.000 VP tức 2,5% nguồn. Trên sáu môi trường validation chính: 6/6 đạt cổng điểm, 5/6 đạt cổng CI, R=40–90,65%, L=-21,13 đến 1,87 đpt. Ở tham gia thấp, mạng tập trung bị chặn 259/1.500, mạng phân tán 272/1.500 lượt; qua mới bù làm L ròng nhỏ. Không chỉ lấy R/L để kết luận an toàn.

**Hình 01–04 mới là ô tham chiếu 5% nguồn, không phải kết quả riêng mức 2,5%.** Dùng bảng 6 môi trường ứng viên để nói về 2,5%; chú thích đúng khi lấy hình tham chiếu. Hình 05 có đủ 18 ô chính. Trích đúng partition validation và không chọn lại tham số từ các ô thuận lợi. Kết quả controller-level và stress Sybil sau sửa mới là bản cuối; `CORRECTION_PROVENANCE.json` mô tả lỗi preference đã sửa.

## Chương 5 Đề xuất chính sách và ứng dụng

5.1 Vấn đề DAO cần giải quyết. 5.2 Quy trình áp trần incoming, bảo toàn quyền sở hữu, trả đúng chủ và quyền lựa chọn trước snapshot. 5.3 Điều kiện nên/chưa nên áp dụng và khả năng lách qua nhiều địa chỉ. 5.4 Pilot không ràng buộc, giám sát và tiêu chí dừng. 5.5 Demo, sản phẩm, giá trị thực tiễn và bước nghiên cứu tiếp.

Dựa vào `03_DU_AN/docs/DELEGATION_REPORT.md`, `DELEGATION_DEMO.md` và ảnh demo QA lần 2. Nêu 2,5% chỉ là ứng viên theo quần thể và hệ số tổng hợp đã khảo sát; chưa có bằng chứng áp dụng chung cho DAO thật. Tách kiểm chứng phần mềm (823 test tại mốc bàn giao) khỏi xác nhận hành vi mô hình. Muốn hiệu quả ngoài đời cần mạng snapshot thật, quyền override chống tính trùng, nhận diện Sybil có căn cứ và pilot có giám sát.

## Kết luận và phụ lục

Kết luận nên trả lời hai vấn đề: mô hình đã có tương tác phụ thuộc/feedback qua vòng và dự án đã có chính sách vận hành cụ thể để đánh giá. Thành công của sản phẩm không đồng nghĩa mọi cấu hình chính sách thắng. Phụ lục có protocol, data dictionary, bảng full validation, test logs, hash, nguồn tham khảo và kịch bản demo.

Các phương trình đưa vào Word nên dùng equation có thể chỉnh sửa; số bảng/hình và mục lục cần cập nhật lại khi soạn báo cáo. Không chép nguyên tên đề tài và kết luận QC1 cũ sang bản mới. Trích nguồn gần số liệu; kiểm tra lại thông tin thư mục gốc trước nộp bài.

## Giới hạn gói và tái lập

`03_DU_AN` giữ cấu trúc đủ chạy demo với requirements-streamlit.txt và truy vết nội dung. Bộ V3 nguyên vẹn có hướng dẫn standalone trong `RESEARCH_HANDOVER_V3/00_README.md`. Không chạy pipeline V3 lên kết quả đóng băng chỉ để đọc báo cáo.

Để chạy nghiên cứu động mới, dùng thư mục đầu ra mới để giữ evidence: `python tools/run_delegation_research.py --seeds 30 --rounds 50 --workers 6 --output artifacts/report_reproduction_new`. Việc này tạo lại 1.920 file world-run đã lược khỏi gói vì trùng với bảng tổng. Công cụ kiểm toàn bộ bàn giao gốc, hash backup hoặc toàn bộ regression legacy cần repository đầy đủ và có thể không chạy trên gói chọn lọc này. Các chứng nhận có sẵn ghi lại phạm vi đã kiểm ở mốc bàn giao, không phải lần chạy mới sau giải nén.
''')

    verifier = '''"""Verify every archive payload file after extraction using only Python stdlib."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/'MANIFEST_SHA256.json').read_text(encoding='utf-8'))
bad=[]
for item in manifest['files']:
 p=root/item['path']
 if not p.is_file():bad.append(item['path']+' MISSING');continue
 with p.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
 if digest!=item['sha256']:bad.append(item['path']+' HASH MISMATCH')
print('Files checked:',len(manifest['files']))
print('PASS' if not bad else '\\n'.join(bad))
raise SystemExit(bool(bad))
'''
    text('KIEM_TRA_GOI.py',verifier)
    # A short inventory is useful to another person/assistant drafting the report.
    inventory=[]
    for name,path in sorted(sources.items()):
        inventory.append(dict(tep_trong_zip=name,nguon_goc=path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path),
                              kich_thuoc_byte=path.stat().st_size))
    generated['02_HUONG_DAN_VIET_BAO_CAO/DANH_MUC_TEP_NGUON.csv']=csv_bytes(inventory)

    entries=[]
    # One top-level folder makes extraction tidy.
    prefix='Tu_lieu_bao_cao_Decentraland_DAO_moi/'
    with ZipFile(output,'w',ZIP_DEFLATED,compresslevel=6) as archive:
        for name,path in sorted(sources.items()):
            data=path.read_bytes(); archive.writestr(prefix+name,data)
            entries.append(dict(path=name,size=len(data),sha256=sha(data),
                original_source=path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)))
        for name,data in sorted(generated.items()):
            archive.writestr(prefix+name,data)
            entries.append(dict(path=name,size=len(data),sha256=sha(data),original_source='Generated packaging guide or derived table'))
        manifest=dict(created_date='2026-12-03',purpose='Evidence bundle to write a new report using the user DOCX as structural reference',
            repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            excluded=['nested ZIPs','1920 redundant per-world runs; retained complete 480000-row table',
                'superseded controller-preference outputs','smoke outputs','virtualenvs','git history','caches'],
            files=entries)
        archive.writestr(prefix+'MANIFEST_SHA256.json',json.dumps(manifest,ensure_ascii=False,indent=2).encode('utf-8'))
    with ZipFile(output) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist())==len(set(archive.namelist()))
        for entry in entries:
            data=archive.read(prefix+entry['path'])
            assert sha(data)==entry['sha256'],entry['path']
        # Preserve the original Word and the complete frozen V3 package exactly.
        assert archive.read(prefix+'01_BAO_CAO_MAU/'+reference.name)==reference.read_bytes()
        v3_manifest=json.loads((ROOT/'RESEARCH_HANDOVER_V3/MANIFEST_V3.json').read_text(encoding='utf-8-sig'))
        v3_files=v3_manifest.get('files',v3_manifest)
        for name,digest in v3_files.items():
            if not isinstance(digest,str) or len(digest)!=64:
                continue
            assert sha(archive.read(prefix+'03_DU_AN/RESEARCH_HANDOVER_V3/'+name))==digest,name
        for row in mapping:
            for name in row['tep'].split(';'):
                assert any(e['path'].startswith(name) for e in entries),name
        for row in figure_rows:
            for field in ('png','svg','so_lieu'):
                if row[field]:assert prefix+row[field] in archive.namelist(),row[field]
    result=dict(zip=str(output),bytes=output.stat().st_size,sha256=sha(output.read_bytes()),
        payload_files=len(entries),original_word_identical=True,frozen_v3_manifest_verified=True,
        figure_and_chapter_links_verified=True,crc_and_all_hashes='PASS',
        validation_rows=len(valid),selected_cap_environments=len(chosen),new_rounds_retained=480000)
    output.with_suffix('.verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=True))
    return output


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--reference',type=Path,default=Path('E:/Downloads/Bao_cao_Decentraland_DAO_V3_hoan_thien.docx'))
    parser.add_argument('--output',type=Path,default=ROOT/'artifacts/report_materials_20261203/Tu_lieu_bao_cao_Decentraland_DAO_moi.zip')
    args=parser.parse_args();build(args.reference.resolve(),args.output.resolve())
