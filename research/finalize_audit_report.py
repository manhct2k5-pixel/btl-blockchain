from pathlib import Path
import json, hashlib
import pandas as pd

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'Decentraland/dao-delegation-replication-main/dao-delegation-replication-main'
OUT=ROOT/'audit_dao'
report=ROOT/'BAO_CAO_KIEM_TRA_DU_LIEU_DAO.md'
profiles=pd.read_csv(OUT/'profiles.csv')
roles={
 'votes.csv':'Phiếu gốc; 1 dòng/ví–Snapshot trong file',
 'proposals.csv':'Metadata/tổng công bố của đề xuất',
 'MANA-USD.csv':'Chuỗi giá ngày; 1.826 Close hợp lệ',
 'votes_clean.csv':'Phiếu đã ghép, loại active; nhánh clean',
 'votes_binary.csv':'Mẫu nhị phân cũ; có lỗi lựa chọn N/A',
 'votes_binary_candidate.csv':'Ứng viên theo nhãn, còn active',
 'votes_binary_completed_candidate.csv':'Ứng viên đã kết thúc, đầu vào finalize',
 'votes_binary_final.csv':'Bản sắp xếp cuối; chưa xác nhận coverage/rule',
 'votes_joined_validated.csv':'Phiếu ghép được; validated chỉ là ghép khóa',
 'votes_unmatched.csv':'Phiếu không ghép, nhánh export',
 'unmatched_votes.csv':'Cùng 631 phiếu không ghép, nhánh clean',
 'duplicate_votes.csv':'File chẩn đoán trùng phiếu; rỗng',
 'duplicate_proposals.csv':'File chẩn đoán trùng đề xuất; rỗng',
 'invalid_identity.csv':'File chẩn đoán định danh/thời gian; rỗng',
 'invalid_vp.csv':'File chẩn đoán VP; rỗng',
 'cleaning_report.csv':'11 phép đếm pipeline clean',
 'data_validation_summary.csv':'5 phép đếm mẫu final',
 'concentration_analysis.csv':'Tổng hợp tập trung từ mẫu clean',
 'simulation_results.csv':'Đầu ra script cũ từ mẫu binary cũ; không chạy lại',
}
lines=['| File dưới S | Định dạng | Byte | Bản ghi | Cột | Vai trò / điều kiện |','|---|---|---:|---:|---:|---|']
for d in profiles.to_dict('records'):
    lines.append(f'| `{d["file"]}` | CSV | {d["bytes"]:,} | {d["rows"]:,} | {d["columns"]} | {roles[Path(d["file"]).name]} |')
inventory=pd.read_csv(OUT/'inventory.csv')
others=['| File dưới S, trừ ZIP ghi từ workspace | Byte | Vai trò |','|---|---:|---|']
for d in inventory.to_dict('records'):
    path=ROOT/d['file']
    if path.suffix.lower()=='.csv': continue
    try: label=path.relative_to(SRC).as_posix()
    except ValueError:label=d['file']
    if path.suffix=='.zip':role='Bản lưu gói gốc; 19 thành viên đã đối chiếu'
    elif path.suffix in ['.md']:role='Tài liệu nguồn và codebook đã đọc'
    elif path.suffix=='.py':role='Mã xử lý/kiểm tra có sẵn, đã đọc; không chạy'
    elif path.suffix=='.do':role='Pipeline Stata có sẵn, đã đọc; không chạy'
    elif path.suffix in ['.rtf','.doc','.txt']:role='Bảng kết quả bài gốc, không phải dữ liệu ví mới'
    else:role='Cấu hình/giấy phép'
    others.append(f'| `{label}` | {d["bytes"]:,} | {role} |')
text=report.read_text(encoding='utf-8')
text=text.replace('<!-- CSV_INVENTORY -->','\n'.join(lines)).replace('<!-- OTHER_INVENTORY -->','\n'.join(others))
report.write_text(text,encoding='utf-8')
profile=OUT/'profiles.md'
pt=profile.read_text(encoding='utf-8')
note='\n**Chú ý chính sách thiếu:** pandas mặc định đọc literal `N/A` thành null. Hai ô Choice bị đếm thiếu trong raw thực tế là nhãn `N/A` tại bản ghi 9784 và 9807, không phải ô trống. Nhãn phải được bảo toàn khi chuẩn hóa sau này. Kiểm tra đọc lại bằng `keep_default_na=False` được ghi trong báo cáo.\n'
if note not in pt: profile.write_text(pt+note,encoding='utf-8')
checks=[]
for d in inventory.to_dict('records'):
    checks.append({'file':d['file'],'unchanged':hashlib.sha256((ROOT/d['file']).read_bytes()).hexdigest()==d['sha256']})
assert all(d['unchanged'] for d in checks), 'Source changed'
assert '<!--' not in text
assert all(f'## {i}.' in text for i in range(1,9))
(OUT/'verification.json').write_text(json.dumps({'source_hashes_unchanged':checks,'csv_count':len(profiles),'report_bytes':report.stat().st_size,'sections':8},indent=2),encoding='utf-8')
print(json.dumps({'source_files':len(checks),'all_unchanged':True,'csv_count':len(profiles),'report_bytes':report.stat().st_size}))
