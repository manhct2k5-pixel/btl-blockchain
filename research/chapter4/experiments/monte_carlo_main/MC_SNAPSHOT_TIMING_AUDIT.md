# KIỂM TOÁN THỨ TỰ SỰ KIỆN TẠI SNAPSHOT VÀ BẢN SỬA ĐỔI THỜI GIAN (SNAPSHOT TIMING AUDIT)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Tài liệu kỹ thuật:** Rà soát và hoàn thiện quan hệ nhân quả - thời gian cho Thí nghiệm Monte Carlo Cấp A (Mục 4.3)

---

## 1. BỐI CẢNH VÀ PHÁT HIỆN TRONG HỒ SƠ PILOT

Trong quá trình rà soát đối chiếu hồ sơ pilot Monte Carlo (`chapter4/experiments/monte_carlo_pilot/WORLDS.json`), hai vấn đề tiềm ẩn về thứ tự sự kiện tại thời điểm snapshot đã được phát hiện:

1. **17 thế giới thuộc họ tấn công SPLIT** có thời điểm phân bổ quyền biểu quyết vào các ví alias (`allocation_at`) đúng bằng thời điểm snapshot (`snapshot_time = 1700000000` hay $g$).
2. **80 sự kiện khóa CREATE** trong 20 thế giới Vote-Escrow có nhãn thời gian thực hiện (`time`) đúng bằng thời điểm snapshot ($g$).

### Phân tích rủi ro lý thuyết và thực tiễn:
Trong hệ thống quản trị phi tập trung (như Decentraland DAO sử dụng Snapshot.org kết hợp dữ liệu on-chain Ethereum / Polygon):
- Thời điểm snapshot chốt lại trạng thái số dư token hoặc vị thế khóa tại một khối (block) hoặc mốc thời gian cố định.
- Nếu một giao dịch phân tách ví (SPLIT) hoặc giao dịch khóa tài sản (CREATE lock) có nhãn thời gian trùng khớp chính xác với snapshot ($t_{\text{action}} = t_{\text{snap}}$), việc xác định giao dịch đó có hiệu lực trước hay sau khi snapshot được đọc phụ thuộc vào trật tự giao dịch nội khối (intra-block transaction ordering).
- Nếu không có quy tắc minh định, điều này tạo ra sự mập mờ về nhân quả: Liệu quyền biểu quyết đã tồn tại trước khi hệ thống ghi nhận, hay hệ thống ghi nhận một trạng thái chưa hoàn tất?

---

## 2. PHÂN ĐỊNH NĂM MỐC THỜI GIAN TRONG MÔ HÌNH HÓA

Để đảm bảo tính nghiêm cẩn khoa học, mô hình phân biệt rõ ràng 5 mốc thời gian và quan hệ thứ tự:

| Mốc thời gian | Tên trường dữ liệu | Bản chất nghiệp vụ trong quản trị DAO |
|---|---|---|
| **1. Thời điểm công bố** | `published_at` | Thời điểm kế hoạch tấn công hoặc lời mời hối lộ được công khai hoặc chuẩn bị. |
| **2. Thời điểm quyết định** | `decision_at` | Thời điểm tác tử attacker hoàn tất đánh giá hữu dụng và quyết định thực thi. |
| **3. Thời điểm hiệu lực** | `action_completed_at` / `allocation_at` / `event.time` | Thời điểm giao dịch blockchain được khai thác và trạng thái tài sản được ghi nhận trên sổ cái. |
| **4. Thời điểm chốt quyền** | `snapshot_time` | Mốc thời gian quy định trong đề xuất mà hệ thống quản trị đọc số dư để cấp quyền biểu quyết (VP). |
| **5. Thời điểm bỏ phiếu / đánh giá** | `start`, `end`, `final_evaluation` | Cửa sổ thời gian cử tri nộp phiếu và thời điểm DAO chốt kết quả chung cuộc. |

### Nguyên tắc thứ tự nghiêm ngặt (Strict Precedence):
Để một hành động chuẩn bị quyền biểu quyết (như chia nhỏ ví hay khóa token) có hiệu lực tại snapshot, thời điểm có hiệu lực của nó **phải xảy ra nghiêm ngặt trước thời điểm snapshot**:

$$t_{\text{published}} < t_{\text{decision}} \le t_{\text{action\_effective}} < t_{\text{snapshot\_time}} \le t_{\text{created}} < t_{\text{start}} < t_{\text{end}}$$

---

## 3. THIẾT KẾ BẢN SỬA ĐỔI V2 (`LEVEL_A_WORLD_GENERATOR_V2`)

Trong đợt Monte Carlo chính thức, toàn bộ các thế giới được sinh bởi phiên bản generator mới `LEVEL_A_WORLD_GENERATOR_V2`, giải quyết triệt để vấn đề thời gian mà không ghi đè dữ liệu pilot cũ:

### 3.1. Đối với họ tấn công SPLIT
- **Cấu hình cũ (Pilot V1):**
  - `snapshot_time` = $g$ (1700000000)
  - `published_at` = $g - 2$
  - `decision_at` = $g - 1$
  - `allocation_at` = $g$  *(trùng mốc snapshot)*
- **Cấu hình chuẩn hóa (Main V2):**
  - `snapshot_time` = $g$ (1700000000)
  - `published_at` = $g - 3$
  - `decision_at` = $g - 2$
  - `allocation_at` = $g - 1$  *(nghiêm ngặt sớm hơn snapshot 1 giây/khối)*
- **Chứng minh tính hợp lệ:**
  - $g - 3 < g - 2 \le g - 1 < g$: Quan hệ thời gian hoàn toàn đơn điệu tăng nghiêm ngặt.
  - Tại thời điểm $g - 1$, giao dịch chuyển VP từ ví nguồn sang các ví alias đã hoàn tất, quyền biểu quyết của các ví alias được xác lập trước khi hợp đồng snapshot đọc trạng thái tại $g$.
  - Bảo toàn bảo chứng: $\sum_{w \in \text{split}} VP_w = VP_{\text{source}}$, không tạo mới VP nguồn.

### 3.2. Đối với nhóm thế giới Vote-Escrow (VE)
- **Cấu hình cũ (Pilot V1):**
  - `snapshot_time` = $g$
  - Sự kiện `CREATE` có `time` = $g$  *(trùng mốc snapshot)*
- **Cấu hình chuẩn hóa (Main V2):**
  - Khởi tạo sổ cái Escrow: `genesis` = $g - 86400$ (trước snapshot 1 ngày).
  - Sự kiện khóa `CREATE`: Đặt tại `time = g - 10`, khớp với thời điểm xác nhận quyền của cử tri (`rights_at = g - 10`).
  - Tại thời điểm $t = g - 10$, vị thế khóa MANA đã được tạo lập thành công on-chain.
  - Khi snapshot diễn ra tại $t = g$, hợp đồng `EscrowLedger.freeze()` đọc trạng thái tại $t = g$. Vì $g - 10 < g$, vị thế khóa đã tồn tại với thời gian khóa còn lại tính đúng bằng:
    $$\text{remaining} = \text{end} - g$$
  - Sự kiện `EXTEND` tương lai (nếu có rút trúng): Đặt tại `time = g + 1 > g`.
    Theo mã nguồn `chapter4/mechanisms/vote_escrow_capping/escrow.py`:
    ```python
    def state_at(self, wallet, t):
      return next(s for time, s in reversed(self._history[wallet]) if time <= t)
```
    Hàm truy vấn lịch sử chỉ xét các sự kiện có `time <= t`. Do sự kiện gia hạn có `time = g + 1 > g`, nó hoàn toàn bị loại trừ khỏi phép tính quyền biểu quyết tại snapshot $g$. Điều này chứng minh bằng mã nguồn rằng: **Gia hạn sau snapshot tuyệt đối không làm tăng quyền biểu quyết đã chốt.**

---

## 4. NHẬT KÝ THAY ĐỔI SO VỚI BẢN PILOT (AUDIT DIFF LOG)

| Thành phần | Phiên bản Pilot V1 | Phiên bản Main V2 | Lý giải chuẩn hóa |
|---|---|---|---|
| Mã định danh generator | `LEVEL_A_WORLD_GENERATOR_V1` | `LEVEL_A_WORLD_GENERATOR_V2` | Nâng cấp phiên bản định danh độc lập |
| SPLIT: `published_at` | $g - 2$ | $g - 3$ | Đẩy sớm thời điểm công bố |
| SPLIT: `decision_at` | $g - 1$ | $g - 2$ | Đẩy sớm thời điểm quyết định |
| SPLIT: `allocation_at` | $g$ | $g - 1$ | Bảo đảm phân bổ hoàn tất trước snapshot ($g - 1 < g$) |
| VE: `CREATE` lock time | $g$ | $g - 10$ | Bảo đảm vị thế khóa tồn tại trước snapshot ($g - 10 < g$) |
| VE: Genesis sổ cái | $g$ | $g - 86400$ | Thiết lập dòng thời gian hợp lệ cho lịch sử giao dịch |
| VE: Future extension | $g + 1$ | $g + 1$ | Giữ nguyên sau snapshot; xác nhận không rò rỉ quyền vào snapshot |

Toàn bộ các thay đổi trên được cô lập trong thư mục `chapter4/experiments/monte_carlo_main/`, không làm biến đổi bất kỳ byte nào của bộ dữ liệu `chapter4/experiments/monte_carlo_pilot/`.
