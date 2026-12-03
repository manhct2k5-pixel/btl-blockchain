"""Assemble the verified persistent delegation application without replacing old ZIPs."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.package_btl_demo import build
from tools.verify_delegation_delivery import preservation


def main():
    out=ROOT/'artifacts/adaptive_delegation'
    verification=json.loads((out/'verification.json').read_text(encoding='utf-8'))
    assert verification['status']=='PASS'
    suites=ET.parse(out/'tests.xml').getroot().findall('testsuite')
    root_count=sum(int(s.attrib['tests']) for s in suites)
    assert all(int(s.attrib['failures'])==int(s.attrib['errors'])==int(s.attrib['skipped'])==0 for s in suites)
    legacy=json.loads((out/'legacy_checks/results.json').read_text(encoding='utf-8'))
    assert all(s['returncode']==0 for s in legacy['scopes'])
    perf=verification['performance'];preserved=verification['preservation']
    report=f'''# Báo cáo kiểm thử bản ủy quyền thích ứng

Ngày 02/12/2026. **{root_count+legacy['total_passed']} kiểm thử đạt**: {root_count} ở `tests/` và {legacy['total_passed']} ở 16 phạm vi kế thừa chạy bằng tiến trình riêng. Không cộng các lượt chạy lại thành số test mới. Không có failure/error/skip trong bộ hiện hành. Một assertion đóng băng UI-V2 cũ được deselect theo quy ước đã có trước nhiệm vụ; lý do nằm trong `legacy_checks/results.json`. Tính bảo toàn được kiểm tra bằng hash trước nhiệm vụ riêng, không dựa vào assertion đã loại.

## Kiểm thử tương tác và số học

| Yêu cầu | Bằng chứng |
|---|---|
| Bảo toàn nguồn và không tính trùng | 5 seed × 4 trần × 18 pha; tổng sở hữu = tổng đang kiểm soát, VP bỏ không vượt nguồn |
| Không vượt sở hữu/trần | Kiểm mọi pha, nguồn nguyên và trần 1 VP đến không trần |
| Trả đúng chủ | Ví dụ tính tay cho pro_rata/latest_first/largest_first và phần dư nguyên |
| Không ép tham gia | Chủ từ chối tự bỏ, chọn nghỉ, hết đại diện thay thế được kiểm riêng |
| Đại diện vắng và giữ trạng thái | Trust giảm sau quan sát, rút/chuyển ở vòng tiếp; feedback tắt vẫn giữ mạng đã phân bổ |
| Chu kỳ và dữ liệu lỗi | Từ chối vòng lặp, cạnh trùng, self-edge, ví không tồn tại, nguồn/trần vượt, số lẻ VP |
| Gần/dư ngưỡng | Oracle T=111/100 trên nguồn 110, cùng stress 2 triệu/400 nghìn trong pipeline |
| Tái tập trung | Kiểm chuỗi 30 vòng có tăng Top1 và đổi mạng, không chỉ trạng thái cuối |
| Sybil | Bảo toàn nguồn, cùng controller preference/attendance qua 5 seed hồi quy × 15 vòng; chạy lại 120 world-sequence bị ảnh hưởng |
| Phản ứng chính sách hai chiều | s âm/dương làm xác suất tham gia thay đổi đúng chiều, có chặn [0,1] |
| R L HHI Nakamoto | Tính tay HHI=0,375, Nakamoto phải hơn 50%, R null khi mẫu số 0; số chặn/qua mới tách riêng |
| Baseline và seed | No-op 5 cơ chế trùng hoàn toàn; cùng ví tham chiếu, rút ballot không tái phân bổ |
| Streamlit | Khởi tạo, pha/vòng, Apply giữ mạng, đầu vào lỗi giữ kết quả, chạy/dừng/reset, JSON và replay giới hạn |
| Đồng bộ đồ thị | Mọi trace cạnh và node metadata khớp snapshot thật |
| Tổng hợp chính sách | Đọc đủ mọi ô validation, cổng CI/điểm, không chọn ô thuận lợi để thay quy tắc development |

## Kiểm chứng kết quả nghiên cứu

Đủ 1.920 world-sequence, 9.600 policy-sequence và 480.000 bản ghi vòng. Kiểm toàn bộ dòng về nguồn/VP tham gia; kiểm R không xác định và hạch toán `pass_M0−pass_new = blocked−new_pass`. Tái chạy chính xác bốn world đã lưu, bao gồm mạng tham gia thấp, phân tán/cao, gần ngưỡng và Sybil5. 31 snapshot của preset đều bảo toàn và khớp lượng VP bỏ.

Nguồn mã khớp protocol cuối; không thiếu hoặc thừa seed. Kiểm toán {preserved['protected_files_verified']:,} tệp dữ liệu/kết quả bảo vệ so với snapshot trước nhiệm vụ: không thay đổi. Xem `verification.json`, `preservation.json`, `CORRECTION_PROVENANCE.json` và XML/log để đối chiếu.

## Hiệu năng và giao diện

Benchmark {perf['agents']:,} tác nhân × {perf['rounds']} vòng mất {perf['seconds']:.2f} giây trên máy hiện tại, `record=False` để đánh giá backend, vẫn bảo toàn nguồn. Không suy diễn đây là tốc độ vẽ 1.104 node trên trình duyệt. Demo giới hạn quần thể dễ quan sát, tự dừng continuous ở 100 vòng và chỉ giữ 61 snapshot replay gọn; export/mô hình giữ đầy đủ lịch sử.

Đã QA trình duyệt ở desktop 1440, tablet 768 và mobile 375 pixel, kiểm thao tác nhiều vòng, đổi trần, đồ thị và bảng. Đánh giá bằng agent riêng cùng nhà cung cấp do môi trường không có model khác nhà cung cấp; PASS sau lần chỉnh thứ hai. Ảnh nằm ở `ui/`, biên bản ở `visual_qa.md`. Continuous thực tế đã tăng đến vòng 14 và dừng theo điều khiển, không dùng vòng lặp chặn UI.

Môi trường Python sạch được tạo ngoài repository và cài `requirements-streamlit.txt`; `pip check` không phát hiện phụ thuộc hỏng. Kết quả AppTest bảy màn hình và CLI health của ZIP giải nén được lưu riêng ở `artifacts/adaptive_delegation/package_verification.json` sau kiểm tra gói. Phạm vi offline là luồng tính toán AppTest chặn kết nối ngoài loopback; không tuyên bố firewall toàn máy hoặc đã thử hệ điều hành khác.
'''
    (ROOT/'docs/DELEGATION_TEST_REPORT.md').write_text(report,encoding='utf-8')
    preservation(out)
    archive=build(out/'DAO_Governance_Simulator.zip')
    delivery=dict(date='2026-12-02',root_tests=root_count,legacy_tests=legacy['total_passed'],
        total_tests=root_count+legacy['total_passed'],historical_contract_deselected=legacy['deselected'],
        protected_files=preserved['protected_files_verified'],round_rows=480000,
        archive=str(archive.relative_to(ROOT)),bytes=archive.stat().st_size,
        sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),real_policy_status='insufficient_evidence',
        source_lock=verification['source_lock'],package_verification='see package_verification.json',
        correction_provenance='CORRECTION_PROVENANCE.json')
    (out/'delivery_manifest.json').write_text(json.dumps(delivery,indent=2),encoding='utf-8')
    print(json.dumps(delivery))


if __name__=='__main__':main()
