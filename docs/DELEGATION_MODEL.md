# Mô hình ủy quyền thích ứng và giao thức thực nghiệm

Ngày 02/12/2026. Mục tiêu là đánh giá chính sách giới hạn **VP nhận ủy quyền** trước triển khai. `qc2/dynamic.py` mở rộng QC2 hiện có; `qc2/simulator.py`, cơ chế QC1 và dữ liệu V3 được giữ nguyên. Kết quả lịch sử chẩn đoán vấn đề; ABM tổng hợp kiểm tra hệ quả theo giả định; chính sách là phương án cần DAO cân nhắc và kiểm chứng.

## 1. Mục đích và mẫu hình cần quan sát

Theo cấu trúc ODD, mô hình cần tạo được cạnh tranh sức chứa, ảnh hưởng của đại diện vắng mặt, mất tham gia khi trả VP, chuyển quan hệ qua vòng và tái tập trung. Mục tiêu nghiên cứu công khai là R ≥ 20%, L ≤ 5 điểm phần trăm; không coi mọi cấu hình đạt mục tiêu là bằng chứng thực nghiệm cho DAO.

## 2. Thực thể và trạng thái

Ví có VP sở hữu nguyên không âm, chủ thể giả định, xác suất tham gia, xu hướng Thuận, danh sách đại diện, mức tin cậy theo đại diện và lịch sử bỏ phiếu. Vai trò chủ nguồn và đại diện có thể đồng thời tồn tại: đại diện có VP tự sở hữu; mạng nhập vào có thể có một đại diện ủy quyền VP tự sở hữu cho đại diện khác. VP nhận từ người khác **không truyền tiếp**.

Mỗi cạnh lưu chủ nguồn, người nhận, lượng VP nguyên, thời điểm và mã cạnh. Ví có thể chia nguồn cho nhiều đại diện trong **thiết kế chính sách giả định**. Với ví i:

`available_i = owned_i − outgoing_i + incoming_i`.

Luôn có `outgoing_i ≤ owned_i`, `incoming_i ≤ C_D` khi áp trần, và `Σ available_i = Σ owned_i`. Số VP thực bỏ còn phụ thuộc người điều khiển có tham gia và chủ nguồn có chọn không bỏ phần được trả hay không. Tổng nguồn không giảm khi VP vắng khỏi cuộc bỏ phiếu.

Đề xuất có loại luân phiên Draft/Governance/POI, mức quan tâm U[0,8; 1,2], T và kết quả. Ba nhãn loại trong ABM chỉ tạo bối cảnh, chưa được hiệu chỉnh đặc tính riêng theo loại. Các ngưỡng từng thời kỳ của dữ liệu thật chỉ dùng trong phản thực tế lịch sử riêng.

## 3. Lịch xử lý và chốt quyền

Mỗi vòng có ba pha, tương ứng nút Một bước trong demo:

1. **Phân bổ**: xem lại quan hệ theo lịch sử đã quan sát; rút/chuyển cạnh; thực thi trần; trả phần vượt đúng chủ; xử lý lựa chọn của chủ; kiểm tra sổ nguồn rồi chốt mạng.
2. **Bỏ phiếu**: áp cùng cú sốc quan tâm và latent draws giữa các cơ chế; xác định tham gia, Thuận/Chống và trọng số; tính kết quả và rút riêng phiếu của ví tham chiếu.
3. **Phản hồi**: lưu lịch sử, cập nhật tin cậy và xác suất tham gia. Mạng vẫn giữ trạng thái chốt; việc thay đổi quan hệ xảy ra ở pha phân bổ vòng sau.

`run_round()` hoàn thành vòng hiện tại dù đang đứng giữa các pha. `set_policy()` chỉ nhận chính sách ở ranh giới trước pha phân bổ. Không sửa mạng sau snapshot để làm thay đổi kết quả của vòng đã chốt. Engine nằm trong session của người dùng, không đặt trong cache dùng chung.

## 4. Các quy luật tương tác

**Tin cậy** khởi đầu 0,5: `trust ← trust + λ × (attendance − trust)`, λ mặc định 0,3. Attendance bằng 1 nếu đại diện tham gia, không phụ thuộc bỏ Thuận hay Chống và không phải đánh giá đúng/sai nội dung. Uy tín công khai của đại diện dùng cùng cập nhật attendance. Chưa có dữ liệu định danh hành vi nên đây là giả định, không phải hệ số ước lượng.

Ở vòng kế, xác suất một cạnh được xem xét rút là `ρ × (1 − trust)` với ρ mặc định 0,4. Một phần chủ nguồn đang tự giữ VP quay lại mạng với xác suất `0,1 × ρ`; điều này cho phép tập trung tăng lại. Không đặt ảnh hưởng xã hội tỷ lệ với quy mô ví.

Đại diện thay thế được chọn bằng cuộc đua hàm mũ có trọng số `max(0,05; trust_cá_nhân + uy_tín_công_khai)`. Hàng đợi chủ nguồn được xáo bằng khóa ngẫu nhiên theo seed/vòng/chủ. Mỗi lần nhận giảm sức chứa còn lại, nên lựa chọn trước ảnh hưởng trực tiếp khả năng của người đến sau. Nếu một đại diện chỉ còn ít chỗ, nhận một phần rồi thử người khác; không đệ quy truyền VP đã nhận.

**Trả theo tỷ lệ** tái sử dụng `qc2.mechanism.apply_cap`. Phần lẻ dưới một VP được phân bằng phương pháp phần dư lớn nhất, hòa theo mã cạnh; lượng trả được tính lại từ từng cạnh gốc, bảo toàn đúng chủ. Các phương án trả người đến sau trước và khoản lớn trước cũng được hỗ trợ và có kiểm thử. Trong nghiên cứu chính dùng trả theo tỷ lệ.

Với phần trả, mặc định một chủ nguồn chọn tự bỏ/chuyển đại diện/nghỉ với xác suất 0,4/0,3/0,3. Chọn tự bỏ vẫn phải qua phép thử tham gia. Chuyển nhưng hết chỗ thì phần còn lại không bỏ ở vòng đó. Chọn nghỉ chỉ khóa phần được trả trong vòng này; các vòng sau vẫn có quyền lựa chọn. Không ép tất cả VP quay lại cuộc bỏ phiếu.

Phản ứng tham gia chính sách tùy chọn:

`p ← clip(p + s × (returned_i / max(owned_i,1)) × (1−p) × 0,1; 0;1)`.

s = −0,5/0/+0,5 dùng để kiểm tra cả chiều bất lợi và thuận lợi. Đây là mô hình điều chỉnh cục bộ, không mô tả đủ phản ứng cộng đồng chưa nhận VP trả. Sở thích Thuận có thành phần ổn định theo ví; mẫu bỏ phiếu theo vòng độc lập với quy mô VP. Không bổ sung lan truyền quan điểm khi chưa có căn cứ.

## 5. Khởi tạo và đầu vào

Tái sử dụng `qc2.simulator.generate_world`, `allocate`, `Agent`, `World` và `Delegation`. Lưu ý `Agent.own_vp` của QC2 cũ là phần chưa nằm trong cạnh; engine động khôi phục sở hữu bằng cộng phần gửi gốc cho đúng chủ, rồi không cộng lại VP đó khi bỏ phiếu.

Nghiên cứu: 48 chủ nguồn và 8 đại diện, 4 triệu VP, 70% nguồn nằm ở cạnh lúc đầu, T₀ mặc định 1 triệu, xác suất Thuận chung 0,72. Các giá trị là thiết kế tổng hợp, **không phải ước lượng mạng Decentraland**. Demo dùng 24+8 ví để dễ quan sát. Mạng tập trung dồn phần lớn cạnh về đại diện đầu; mạng phân tán gán luân phiên. Phân phối sở hữu không đổi khi đổi topology, T hoặc trần.

## 6. Cơ chế và tham số độc lập

| Cơ chế | T | Trần nhận | Alpha_QC1 |
|---|---:|---:|---:|
| M0 | T₀ | Không | 1 |
| T_only | 0,6 T₀ | Không | 1 |
| Adaptive Delegation | T₀ | C_D | 1 |
| Combined | 0,6 T₀ | C_D | 1 |
| QC1 reference | T₀ | Không | 1/3 |

C_D là 2,5% / 5% / 10% **tổng nguồn đã khóa**, tương ứng 100.000 / 200.000 / 400.000 VP. C_D không phụ thuộc T, không áp lên VP sở hữu. Đây là lưới độ nhạy theo nguồn xác định, không khẳng định mức tối ưu hay đã được DAO chấp thuận. Khảo sát độc lập ba giá trị tránh dùng ký hiệu 100% = tắt của QC2 cũ trong API mới.

Thông qua khi tổng Thuận > tổng Chống và `Σ min(VP_Thuận_i, Alpha_QC1 × T) ≥ T`. Alpha=1 cho kết quả giống không cắt khi xét điều kiện ngưỡng, nhưng không phải giới hạn nhận ủy quyền.

## 7. Thiết kế thực nghiệm khóa trước chạy

Tệp máy đọc `artifacts/adaptive_delegation/protocol.json` được ghi trước chạy, chứa hash mã, toàn bộ seed và cấu hình. Lệnh tái chạy từ gốc dự án:

```powershell
python tools/run_delegation_research.py --seeds 30 --rounds 50 --workers 6
```

Có 18 ô chính = 2 topology × 3 mức tham gia (0,35/0,65/0,9) × 3 trần. Thêm 14 ô độ nhạy quanh cấu hình tập trung/0,65/trần 5%: học thấp/cao, phản ứng 0/cao, tắt feedback, tắt tương tác, phản ứng trả thận trọng/tích cực, tham gia giảm/tăng, Sybil k=2/5, ngưỡng sát/dư. Đại diện đầu bị buộc vắng ở vòng 2–4 trong tất cả các cơ chế của cùng world. Sốc có chủ đích để đánh giá sức chịu đựng, không phải tần suất ước lượng từ DAO.

Mỗi ô có 30 seed phát triển 31000–31029 và 30 seed kiểm chứng 91000–91029, 50 vòng liên tiếp × 5 cơ chế. Tổng 1.920 world-sequence, 9.600 policy-sequence, 480.000 bản ghi từng vòng. Không loại seed theo kết quả. Tất cả cơ chế trong một world dùng cùng quần thể, snapshot khởi đầu, cú sốc và SHA256 latent draw theo `(seed, round, controller, purpose)`. Đổi T đơn thuần không đổi mạng khi phản ứng tham gia=0. Các ablation thay cùng một quy luật cho cả năm cơ chế, tránh baseline bị bất lợi riêng.

**Quy tắc chọn khóa trước**: chỉ xét Adaptive Delegation ở development; một mức trần phải đạt R ≥ 20%, L ≤ 5 đpt ở cả sáu môi trường chính. Xếp theo worst R lớn hơn, worst L nhỏ hơn, rồi ưu tiên trần lỏng hơn. Nếu không mức nào đạt thì không chọn. Bộ validation chỉ đánh giá, không chọn lại dựa trên kết quả đẹp. Kiểm chứng ở đây là seed độc lập của mô hình tổng hợp, không phải kiểm định hành vi thực tế.

## 8. Chỉ số và suy luận

Ví tham chiếu là ví kiểm soát VP lớn nhất ở **mạng ban đầu trước chính sách**, chỉ dùng khi ≥10% tổng nguồn. Giữ cùng danh tính giữa mọi cơ chế/vòng trong một world; không đổi theo người đang có lợi thế. Đây là định nghĩa động công khai; lịch sử vẫn dùng ví lớn nhất ≥10% VP tham gia của đề xuất. Không gộp hai mẫu số này để suy luận chung. Khi rút phiếu, bỏ đúng ballot đã chốt, không chuyển VP cho người khác.

HHI, Top1/3/5 và Nakamoto được đo riêng cho sở hữu, VP đang kiểm soát, VP nhận và VP đã bỏ. Nakamoto là số ví ít nhất có **hơn 50%** VP trong mẫu số đang xét; tập rỗng giữ null. Sybil xuất thêm tập trung theo chủ thể, với chung latent draws cho các ví cùng chủ. Giới hạn theo địa chỉ không giới hạn tổng quyền của chủ thể.

`R = 1 − Σ P_new / Σ P_M0`, không lấy trung bình các tỷ số seed; P_M0=0 thì R=null và báo chênh lệch số đếm. `L = (pass_M0 − pass_new)/n` có đơn vị tỷ lệ; nhân 100 khi hiển thị đpt. Luôn xuất bị chặn, qua mới, vẫn qua nhưng hết phụ thuộc, phụ thuộc mới. L âm không xóa tác động lên chuẩn thông qua.

Độ bất định là bootstrap 2.000 lần theo **cụm seed ghép cặp**, giữ nguyên chuỗi 50 vòng. Khoảng 95% mô tả bất định Monte Carlo có điều kiện; không khắc phục sai mô hình hoặc thiếu dữ liệu. Với phân tích động, `network_change_vp` là nửa chuẩn L1 của ma trận cạnh giữa hai lần phân bổ; `reconcentration_delta` là Top1 kiểm soát vòng này trừ vòng trước. Không diễn giải chuẩn L1 này là duy nhất lượng VP được chuyển thực (đã có `redelegated_vp` riêng).

## 9. Khả năng triển khai và nguồn

[Tài liệu Decentraland về kiến trúc DAO](https://docs.decentraland.org/dao/dao/how-does-the-dao-work) mô tả lớp biểu quyết Snapshot. [Đề xuất ủy quyền năm 2021](https://forum.decentraland.org/t/dao-qmz8m1t-should-voter-power-delegation-be-activated-in-decentraland-s-snapshot-space/1310) nêu ủy quyền không truyền tiếp và chủ nguồn vẫn có thể tự bỏ phiếu. Đây là căn cứ thiết kế, không xác nhận mọi strategy năm 2026 có cùng cài đặt. [Hướng dẫn người dùng](https://docs.decentraland.org/dao/dao-userguide) mô tả VP được chốt khi đề xuất tạo.

Mô hình này chốt một phân bổ độc quyền trước proposal, chưa cài đặt cơ chế owner override trong lúc voting của Snapshot. Chia một phần VP, danh sách thay thế và áp trần nhận cần strategy/resolver mới; không thể giả định chỉ đổi một tham số trong UI Decentraland là triển khai được.

[Kahng, Mackenzie và Procaccia, 2021](https://procaccia.info/wp-content/uploads/2021/01/liquid-1.pdf) nghiên cứu đánh đổi của các cơ chế delegation và GreedyCap trong mô hình năng lực thông tin; không dùng định lý đó để chứng minh các hệ số hành vi của DAO này. [Grimm và cộng sự, 2020](https://www.jasss.org/23/2/7.html) cung cấp chuẩn ODD cho mô tả và khả năng tái lập ABM. Các nguồn được tra cứu ngày 02/12/2026.
