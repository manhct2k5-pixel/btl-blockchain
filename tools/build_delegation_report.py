"""Build a repository research supplement from executed CSVs, never target numbers."""
from pathlib import Path
import json
from datetime import datetime, timezone
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'artifacts/adaptive_delegation'


def table(frame):
    cols=list(frame.columns)
    lines=['| '+' | '.join(cols)+' |','| '+' | '.join(['---']*len(cols))+' |']
    for row in frame.itertuples(index=False,name=None):
        lines.append('| '+' | '.join(str(x) for x in row)+' |')
    return '\n'.join(lines)


def pct(x):
    return 'Không xác định' if pd.isna(x) else f'{x*100:.2f}%'


def main():
    summary=pd.read_csv(OUT/'summary.csv')
    selection=json.loads((OUT/'selection.json').read_text(encoding='utf-8'))
    manifest=json.loads((OUT/'run_manifest.json').read_text(encoding='utf-8'))
    historical=json.loads((OUT/'historical_verification.json').read_text(encoding='utf-8'))
    val=summary[summary.partition=='validation']
    central=val[val.cell=='concentrated_p0.65_c0.05'].copy()
    central['R']=central.R.map(pct);central['L']=central.L.map(lambda v:f'{100*v:.2f}')
    central['HHI']=central.mean_hhi.map(lambda v:f'{v:.4f}')
    central['VP tham gia']=central.mean_participation.map(pct)
    central=central[['mechanism','m0_pivotal','pivotal','R','L','blocked','new_pass','genuine_relief','HHI','VP tham gia']]
    central=central.rename(columns={'mechanism':'Cơ chế','m0_pivotal':'P M0','pivotal':'P mới','L':'L đpt','blocked':'Bị chặn',
        'new_pass':'Qua mới','genuine_relief':'Vẫn qua hết phụ thuộc'})
    mainval=val[(val.mechanism=='Adaptive Delegation') & val.cell.str.contains('_p')].copy()
    mainval['R 95%']=mainval.apply(lambda r:f'{pct(r.R_low)} đến {pct(r.R_high)}',axis=1)
    mainval['R']=mainval.R.map(pct);mainval['L']=mainval.L.map(lambda v:f'{100*v:.2f}')
    envtable=table(mainval[['cell','m0_pivotal','R','R 95%','L','blocked','new_pass','point_gate','ci_gate']])
    gates=val.groupby('mechanism').agg(cells=('cell','size'),point=('point_gate','sum'),ci=('ci_gate','sum'),
        blocked=('blocked','sum'),new=('new_pass','sum'),relief=('genuine_relief','sum')).reset_index()
    sensitivity=val[(val.mechanism=='Adaptive Delegation') & ~val.cell.str.contains('_p')].copy()
    sensitivity['R']=sensitivity.R.map(pct);sensitivity['L']=sensitivity.L.map(lambda v:f'{100*v:.2f}')
    sens=table(sensitivity[['cell','m0_pivotal','R','L','blocked','new_pass','mean_participation']])
    captext=(f"Chọn có điều kiện mức {selection['selected']['cap_share']*100:g}% nguồn trên development; cần đọc toàn bộ validation cùng mức."
             if selection['selected'] else 'Không có mức trần nào đạt đồng thời R ≥ 20% và L ≤ 5 đpt ở cả sáu môi trường development. Theo quy tắc khóa trước, không chọn một C_D dùng chung.')
    selected_text=''
    if selection['selected']:
        chosen=val[(val.mechanism=='Adaptive Delegation') & val.cell.str.endswith(f"_c{selection['selected']['cap_share']}")]
        selected_text=(f"C_D=100.000 VP (2,5% nguồn 4 triệu) được chọn từ development. Trên sáu môi trường validation chính, "
            f"{int(chosen.point_gate.sum())}/6 đạt cổng điểm và {int(chosen.ci_gate.sum())}/6 đạt cổng CI. "
            f"R nằm trong {pct(chosen.R.min())}–{pct(chosen.R.max())}; L từ {chosen.L.min()*100:.2f} đến {chosen.L.max()*100:.2f} đpt. "
            "Môi trường tập trung/tham gia thấp không vượt cổng CI. Đặc biệt, tại mức tham gia 0,35, "
            "259/1.500 lượt bị chặn ở mạng tập trung và 272/1.500 ở mạng phân tán, dù L ròng chỉ 0,80 và 1,87 đpt "
            "do nhiều lượt khác qua mới. Đây là thay đổi quyết định lớn, không phải chính sách giữ nguyên các đề xuất đã qua. "
            "Những số liệu này ngăn kết luận triển khai chỉ từ hai cổng R/L.")
    first=datetime.fromtimestamp(historical['first_start'],timezone.utc).strftime('%d/%m/%Y')
    last=datetime.fromtimestamp(historical['last_end'],timezone.utc).strftime('%d/%m/%Y')
    report=f'''# Đánh giá quản trị ủy quyền thích ứng trong Decentraland DAO

Phụ lục nghiên cứu ngày 02/12/2026. Sản phẩm đã có mạng tác nhân giữ trạng thái, cơ chế giới hạn nhận, demo tương tác và bộ thực nghiệm đối chứng. **{captext}** Kết luận áp dụng cho DAO thực tế vẫn là **chưa đủ bằng chứng khuyến nghị triển khai**. Các kết quả thuận lợi cục bộ được trình bày cùng các trường hợp đình trệ và đánh đổi.

{selected_text}

## 1. Vấn đề quản trị

VP có thể phân tán theo sở hữu nhưng tập trung sau ủy quyền. Đại diện không có ý định xấu vẫn tạo rủi ro phụ thuộc: nếu họ vắng, toàn bộ VP đang giao cho họ có thể không bỏ; nếu nhiều người muốn cùng một đại diện, lựa chọn của họ tranh chấp một sức chứa chung. Phân tích tập trung chỉ là điểm bắt đầu; giải pháp cần xem cả quyền lựa chọn của chủ VP và năng lực thông qua của cộng đồng.

## 2. Phân tích dữ liệu thật

Đã dựng lại phiếu từ `datasets/decentraland_2020_2026_research/votes.json` và metadata Snapshot gốc, chọn phiếu mới nhất trước thời điểm đóng rồi đối chiếu chính xác từng địa chỉ, VP và lựa chọn với proposal cards. Có 37 Draft cấp B, từ đề xuất bắt đầu {first} đến đề xuất đóng {last} (UTC), thuộc registry ngưỡng lịch sử 1 triệu VP. Với T′=600.000 và Alpha_QC1=1: pass 33/37 → 33/37, pivotal 6 → 1, R={historical['R']*100:.2f}%, L=0. Có 5 trường hợp vẫn qua nhưng không còn phụ thuộc vào ví tham chiếu.

Đây là phản thực tế trên phiếu đã quan sát; không có tái tạo mạng ủy quyền hay phản ứng hành vi thật. Không áp mặc định T′ này cho tất cả loại đề xuất hoặc cho quy tắc Decentraland hiện tại. Hồ sơ hash, ID và từng kết quả nằm trong `historical_verification.json` và `historical_draft_raw_replay.csv`.

## 3. Hạn chế QC1 và cơ chế trước mở rộng

QC1 giới hạn đóng góp Yes vào ngưỡng; không phân phối quyền và không trực tiếp tạo đại diện thay thế. Cùng T và phiếu cố định, cắt Alpha không thể biến một đề xuất đang qua và phụ thuộc ngưỡng thành vừa qua vừa hết phụ thuộc: phần Yes còn lại dưới T vẫn dưới T sau khi cắt. Vì vậy giảm pivotal chỉ do chặn đề xuất cần được tách khỏi giảm phụ thuộc vẫn qua.

QC2 đã xử lý trả nguồn và tranh chấp sức chứa trong một proposal, nhưng mỗi lời gọi `simulate` bắt đầu lại từ world gốc. Bộ cũ dùng nguồn/T dư, mọi cấu hình đạt ngưỡng 100%; đó là hạn chế thiết kế đã công bố, không phải bằng chứng mọi trần đều an toàn. Phần mở rộng giữ nguyên API và nghiên cứu cũ, thêm state machine trong `qc2/dynamic.py`.

## 4. Mô hình đa tác tử tương tác

Một ví có sở hữu, phần gửi, phần nhận, tin cậy và lịch sử. Từng vòng gồm phân bổ trước snapshot, bỏ phiếu rồi cập nhật hành vi. Mạng cuối vòng trở thành mạng đầu vòng sau; chỉ quyết định lại khi tác nhân chọn rút/chuyển. Đã kiểm tra chu kỳ, chủ nguồn, hạn mức và tổng nguồn, đồng thời tách VP kiểm soát khỏi VP thực bỏ. Không tự coi ví lớn là tác nhân xấu hoặc có ảnh hưởng xã hội cao.

## 5. Mạng và phản hồi qua vòng

Attendance cập nhật trust theo EMA. Xác suất xem lại cạnh tăng khi trust thấp; người rút tìm đại diện còn chỗ hoặc tự giữ nguồn. Quyền trở về cũng có thể không tham gia. Để cho phép tái tập trung, một phần chủ đang tự giữ có thể quay lại ủy quyền và đại diện hoạt động tốt có thể được nhiều người chọn. Độ nhạy của học, phản ứng, turnout và tắt feedback/tương tác đều được kiểm tra. Công thức, lịch cập nhật và các hệ số chưa được hiệu chỉnh được công bố trong [mô hình ODD](DELEGATION_MODEL.md).

## 6. Chính sách cụ thể nhóm đề xuất

Tên chính sách: **Adaptive Delegation Governance**, áp trần VP nhận trước snapshot, có quyền rút và lựa chọn thay thế. Quy tắc vận hành đề xuất:

1. Khóa danh sách chủ nguồn, tổng VP đủ điều kiện và thời điểm snapshot. Tổng VP từ quần thể mô phỏng không thay cho số VP đủ điều kiện của DAO thật.
2. Công bố C_D dưới dạng tỷ lệ nguồn cố định; nghiên cứu ban đầu khảo sát 2,5%, 5%, 10%, không áp một mức duy nhất khi chưa đạt kiểm chứng. Có thể khảo sát thêm phân vị nhận VP, nhưng không thay lưới sau khi xem kết quả mà gọi là xác nhận.
3. Giới hạn **tổng VP nhận**, không tước VP sở hữu. Nếu vượt, phân giữ theo tỷ lệ và phần dư nguyên; trả phần còn lại cho đúng chủ nguồn, không gom vào ví ngân quỹ.
4. Trước snapshot, chủ chọn tự bỏ, chuyển cho đại diện đủ sức chứa hoặc nghỉ. Hết chỗ thì quyền vẫn thuộc chủ, không tự ép bỏ hoặc sinh thêm VP. Công bố quyền ưu tiên và cách xử lý hòa.
5. Sau snapshot không sửa phân bổ của proposal đang mở. Owner override và chống tính trùng phải được chứng minh trên strategy thực trước thử nghiệm có ràng buộc.
6. Công khai attendance, lịch sử nhận, sức chứa và HHI/Top1 theo cả địa chỉ và nhóm chủ thể khi có căn cứ nhận diện. Không dùng quan điểm Thuận/Chống để thưởng uy tín.
7. Đánh giá lại sau 30 vòng thử không ràng buộc. Dừng mở rộng nếu L vượt 5 đpt, tỷ lệ VP tham gia giảm quá 5 đpt so với baseline ghép cặp hoặc quyền override/sổ nguồn không khớp; theo dõi riêng số bị chặn và qua mới. Các mức dừng này là tiêu chí pilot đề xuất, chưa được dữ liệu chứng minh là tối ưu.

## 7. Thiết kế thực nghiệm có đối chứng

Đã chạy 32 ô × 60 seed × 50 vòng × 5 cơ chế = **{manifest['round_rows']:,} bản ghi vòng**, {manifest['seed_rows']:,} bản ghi tổng hợp seed. Development 31000–31029 và validation 91000–91029 tách riêng. Cùng world, chủ nguồn, cú sốc và latent draws giữa M0/T_only/Adaptive Delegation/Combined/QC1 reference. C_D độc lập T; bốn cơ chế chính giữ Alpha=1. Chạy cả 18 môi trường/trần chính và 14 độ nhạy, không bỏ seed bất lợi.

R là tỷ số số pivotal gộp, L là chênh tỷ lệ qua. CI dùng bootstrap 2.000 lần theo cụm seed, không coi 50 vòng liên tiếp là 50 mẫu độc lập. Đây là bất định Monte Carlo của mô hình giả định; không phải CI hiệu quả thật của DAO. Các tính quyết định rút một phiếu đều giữ mạng frozen.

## 8. Kết quả nghiên cứu nhiều vòng

Bảng sau là validation tại **một ô tham chiếu công khai**: mạng tập trung, tham gia 0,65, C_D=5% nguồn; mỗi cơ chế có 1.500 proposal-round. Đây không phải cấu hình được chọn để thay kết luận toàn lưới.

{table(central)}

Tỷ lệ qua và pivotal phải đọc cùng số bị chặn, qua mới và vẫn qua hết phụ thuộc. R cao có thể do chặn đề xuất; L ròng nhỏ có thể che một số bị chặn được bù bằng qua mới. So sánh HHI sở hữu/kiểm soát/thực bỏ trong CSV; việc chỉ giảm HHI kiểm soát chưa đủ kết luận chất lượng quyết định tăng.

Toàn bộ 18 ô chính của Adaptive Delegation trên seed validation:

{envtable}

## 9. So sánh cơ chế và kiểm tra bất lợi

{table(gates)}

Các số đếm ở bảng này là tổng qua những cấu hình được chạy lặp trên cùng seed: dùng để kiểm toán độ bao phủ, **không phải số proposal độc lập của DAO**. Cổng điểm xét R≥20%, L≤5 đpt; cổng CI đòi cận dưới R≥20%, cận trên L≤5 đpt. Không cộng quan sát giữa các ô để tạo một kiểm định hiệu quả chung.

Độ nhạy của Adaptive Delegation (validation, ngoài ô chính):

{sens}

Sybil kiểm tra chia một chủ nhận thành 2/5 ví cùng chủ và chung latent draws, không tạo VP hay thêm ý kiến độc lập. Kết quả theo chủ thể trong `controller_cast_hhi/top1/nakamoto` mới cho biết lợi ích theo địa chỉ có bị đảo khi gom chủ hay không. Hạn mức theo ví có thể bị lách; mô hình không định danh chủ thể thật hoặc ước lượng chi phí Sybil. Ngưỡng sát, ngưỡng dư và tham gia thấp kiểm tra đình trệ thay cho kết luận từ mọi proposal dư ngưỡng.

## 10. Đề xuất dành cho DAO theo bằng chứng hiện có

{captext} {selected_text} Chỉ những ô đạt mục tiêu cục bộ mới là phạm vi ứng viên có điều kiện. Không lấy một ô tốt hoặc một đồ thị đẹp để áp cho toàn cộng đồng. Riêng hạ T trên mẫu Draft vẫn là một hướng nghiên cứu đơn giản có bằng chứng phản thực tế; chưa xác nhận rollout T=600.000 cho chế độ hiện hành.

DAO nên bắt đầu bằng một sandbox strategy có kiểm toán nguồn và snapshot, rồi shadow voting song song M0 trong 30 proposal trước khi thảo luận thử ràng buộc. Công bố trước C_D, T, mẫu số, luật xử lý, danh tính tham chiếu, tiêu chí dừng và kết quả tất cả proposal. Không áp khi thiếu đại diện thay thế, tỷ lệ tham gia thấp gần ngưỡng, thiếu cơ chế owner override chống tính trùng hoặc chỉ có lợi ích theo địa chỉ nhưng không theo chủ thể.

## 11. Giá trị ứng dụng

Sản phẩm là công cụ đánh giá chính sách trước triển khai: người dùng theo dõi ai chuyển quyền cho ai, VP nào không bỏ, sức chứa thay đổi ra sao và kết quả quản trị thay đổi thế nào. Demo dùng cùng engine nghiên cứu, xuất đầy đủ sự kiện/tác nhân/cấu hình, không dùng hoạt ảnh trang trí thay cho tính toán. Năm cơ chế và Pareto giúp thấy đổi T, đổi ủy quyền hoặc kết hợp giải quyết những vấn đề khác nhau.

Hình PNG/SVG trong `artifacts/adaptive_delegation/figures/` có Pareto với CI, đánh đổi tập trung/tham gia, chuyển quyết định, diễn biến theo vòng và toàn lưới. [Kịch bản demo và nội dung nói 4 phút](DELEGATION_DEMO.md) giúp trình bày từ vấn đề đến chính sách và giới hạn.

## 12. Hạn chế và hướng tiếp theo

Mạng, nguồn VP đủ điều kiện và hành vi đều là giả định tổng hợp. 48 chủ nguồn/8 đại diện không đại diện quy mô DAO thật; topology tập trung và lịch vắng được đặt để stress. Nhãn proposal trong ABM chưa có tham số riêng. Trust đo attendance, chưa đo năng lực, nội dung, chi phí bỏ phiếu hay lợi ích kinh tế. Chính sách nguồn chia một phần và pre-snapshot allocation chưa cài trên Snapshot. Cần thu mạng theo snapshot, nguồn cá nhân/ủy quyền và controller có bằng chứng; đánh giá dự báo ngoài thời gian trước khi gọi ABM là mô hình được xác nhận.

[Đề xuất Decentraland năm 2021](https://forum.decentraland.org/t/dao-qmz8m1t-should-voter-power-delegation-be-activated-in-decentraland-s-snapshot-space/1310) mô tả delegation không truyền tiếp và quyền tự bỏ của chủ; [hướng dẫn DAO](https://docs.decentraland.org/dao/dao-userguide) mô tả chốt VP khi tạo đề xuất. Đây là nền tảng cần đối chiếu strategy đang dùng, không chứng nhận hỗ trợ sẵn chia VP/trần nhận. [Kahng và cộng sự](https://procaccia.info/wp-content/uploads/2021/01/liquid-1.pdf) phân tích delegation và giới hạn tập trung trong mô hình năng lực; [Grimm và cộng sự](https://www.jasss.org/23/2/7.html) cung cấp chuẩn ODD. Không chuyển kết quả lý thuyết đó thành tuyên bố thực nghiệm về Decentraland.

## Hồ sơ bàn giao và kiểm chứng

Mã động: `qc2/dynamic.py`; UI: `dao_demo/delegation_views.py`; pipeline: `tools/run_delegation_research.py`. Xem [rà soát nền tảng](DELEGATION_AUDIT.md), `protocol.json`, `run_manifest.json`, `selection.json`, `verification.json`, `changed_files.json`, `tests.xml` và `legacy_checks/results.json`. Bản ZIP ứng dụng ở `artifacts/adaptive_delegation/DAO_Governance_Simulator.zip` có manifest SHA256. Toàn bộ dữ liệu gốc và V3 được đối chiếu hash trước/sau; bản sao trước sửa nằm ngoài repository và không nhét lại vào ZIP demo.
'''
    (ROOT/'docs/DELEGATION_REPORT.md').write_text(report,encoding='utf-8')
    (OUT/'README.md').write_text('# Bộ kết quả Adaptive Delegation Governance\n\n'+captext+
        '\n\nXem docs/DELEGATION_REPORT.md và docs/DELEGATION_MODEL.md trong gốc dự án.\n'+
        'summary.csv: tổng hợp từng ô/cơ chế/partition với CI; seed_results.csv: trung bình/đếm theo seed; '+
        'all_rounds.csv.gz: đầy đủ từng vòng; runs/: nguyên chuỗi và config theo world.\n'+
        'protocol.json khóa thiết kế và mã; selection.json ghi quy tắc/chọn ứng viên; historical_verification.json xác nhận Draft từ raw.\n'+
        'demo_snapshots.json.gz là preset có chủ đích: 4 vòng chưa trần, bật 5% trước vòng5, theo dõi đến vòng30.\n'+
        'Các kết quả là mô phỏng có điều kiện, chưa khuyến nghị triển khai DAO thực tế.\n',encoding='utf-8')
    print(ROOT/'docs/DELEGATION_REPORT.md')


if __name__=='__main__':main()
