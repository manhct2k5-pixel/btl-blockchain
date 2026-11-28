# ĐỐI CHIẾU CÔNG THỨC TOÁN HỌC VÀ MÃ NGUỒN CỦA QUADRATIC VOTING (QV FORMULA AUDIT)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Rà soát sự sai lệch giữa ký hiệu công thức trong tài liệu thiết kế và thuật toán số học thực thi trong mã nguồn của cơ chế Quadratic Voting.

---

## 1. PHÁT HIỆN SAI LỆCH KÝ HIỆU TRONG TÀI LIỆU

Trong tài liệu thiết kế thí nghiệm [MC_MAIN_DESIGN.md](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/MC_MAIN_DESIGN.md) (Mục 2.1), cơ chế Quadratic Voting được mô tả bằng biểu thức:

$$\text{Weight}(VP) = \lfloor\sqrt{VP}\rfloor$$

Ký hiệu $\lfloor \cdot \rfloor$ (hàm sàn / floor) biểu thị phép làm tròn xuống số nguyên gần nhất. 

Tuy nhiên, kết quả kiểm toán mã nguồn và dữ liệu thực nghiệm trong [MC_MAIN_RESULTS.csv](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv) cho thấy mô hình **không hề thực hiện phép làm tròn xuống số nguyên**, mà sử dụng phép khai căn bậc hai thực độ chính xác cao.

---

## 2. ĐỐI CHIẾU MÃ NGUỒN THỰC THI THỰC TẾ

### 2.1. Mã nguồn tại `chapter4/mechanisms/quadratic_voting/qv_mechanism.py`
Trong class `WalletSqrt`, hàm tính trọng số biểu quyết gọi trực tiếp hàm `root_display`:

```python
VARIANT = 'WALLET_SQRT_SINGLE_CHOICE_V1'
UNIT = 'SQRT_CREDIT_POINT'


@lru_cache(maxsize=100000)
def root_display(x):
  valid_vp(x)
  with localcontext() as ctx:
    ctx.prec = 100
    return x.sqrt()


class WalletSqrt:
  policy_id = VARIANT
  weight_unit = UNIT

  def weight(self, ballot, context=None):
    return root_display(ballot.vp)
```

- Phép tính `x.sqrt()` được thực hiện trong ngữ cảnh `Decimal` với độ chính xác cao `prec = 100` chữ số thập phân.
- Hàm trả về giá trị thập phân thực (ví dụ $\sqrt{10.000} = 100$, nhưng $\sqrt{10.001} \approx 100.004999875...$).
- Hoàn toàn không có lệnh `math.floor()`, `int()`, hay hàm làm tròn nào được áp dụng lên kết quả trọng số.

### 2.2. Đánh giá đa số tại `radical_sign`
Trong khâu xác định kết quả thắng thua của đề xuất (`StrictBinaryScoreMajority`), cơ chế sử dụng hàm `radical_sign`:
- So sánh tổng các căn thức dựa trên bao đóng khoảng hữu tỉ chính xác (`root_interval`) với độ chính xác lên tới 320 chữ số thập phân.
- Đảm bảo việc phân định đa số dựa trên tổng trọng số căn bậc hai liên tục thực tế, không có hiện tượng mất mát độ chính xác do số học dấu phẩy động hoặc làm tròn nguyên.

### 2.3. Bằng chứng từ tệp kết quả `MC_MAIN_RESULTS.csv`
Trong cột `attack_options_json` của kết quả chạy Quadratic Voting, các giá trị trọng số được ghi nhận:
```json
["316.227766016837933199889354443271853371955...", "0"]
```
Giá trị này thể hiện rõ ràng các chữ số thập phân mở rộng, chứng minh không có phép làm tròn xuống số nguyên `316`.

---

## 3. Ý NGHĨA SỐ HỌC VÀ KINH TẾ GIỮA CĂN BẬC HAI THỰC VÀ CĂN BẬC HAI LÀM TRÒN

Bảng so sánh giữa hai cách tiếp cận:

| Số dư quyền biểu quyết ($VP$) | Căn bậc hai thực tế trong mã ($x^{1/2}$) | Căn bậc hai làm tròn theo tài liệu ($\lfloor\sqrt{VP}\rfloor$) | Sai lệch số học | Tác động hành vi |
|---|---|---|---|---|
| $VP = 2$ | $1,41421356...$ | $1$ | $-0,4142$ | Làm tròn nguyên triệt tiêu 29% quyền lực của cử tri nhỏ |
| $VP = 10$ | $3,16227766...$ | $3$ | $-0,1623$ | Tạo ra các "bậc thang quyền lực" giả tạo |
| $VP = 25.000$ | $158,113883...$ | $158$ | $-0,1139$ | Sai lệch biên nhỏ ở quy mô trung bình |
| $VP = 100.000$ | $316,227766...$ | $316$ | $-0,2278$ | Tương tự |

### Đánh giá học thuật:
1. **Tính ưu việt của mã nguồn hiện tại:** Việc sử dụng căn bậc hai thực độ chính xác cao $x^{1/2}$ là cách triển khai chuẩn tắc và tiến bộ trong kinh tế học số lượng. Nó bảo đảm tính đơn điệu nghiêm ngặt: bất kỳ sự gia tăng nào về $VP$ (dù là 1 đơn vị) đều làm tăng quyền biểu quyết tương ứng, tránh được hiện tượng cử tri nắm giữ từ $2$ đến $3$ token đều có quyền biểu quyết ngang nhau nếu bị làm tròn xuống $1$.
2. **Khắc phục sai lệch:** Sai lệch hoàn toàn thuộc về tài liệu mô tả thiết kế (`MC_MAIN_DESIGN.md` và `CH4_4_3_REPORT_DRAFT.md`), nơi tác giả đã vô tình sử dụng ký hiệu $\lfloor\sqrt{VP}\rfloor$ theo thói quen của một số bài báo lý thuyết rời rạc.

---

## 4. KẾT LUẬN VÀ BIỆN PHÁP HIỆU CHỈNH

1. **Giữ nguyên mã nguồn:** Thuật toán tính toán trong `qv_mechanism.py` và `attack_core.py` là hoàn toàn chính xác, khoa học và đạt chuẩn cao nhất về số học chính xác. Không sửa đổi mã nguồn thành làm tròn nguyên.
2. **Hiệu chỉnh tài liệu:** Sửa đổi toàn bộ các đoạn văn bản trong `MC_MAIN_DESIGN.md` và `CH4_4_3_REPORT_DRAFT.md` thành:
   $$\text{Weight}(VP) = VP^{1/2} \quad (\text{độ chính xác số học cao, không làm tròn nguyên})$$
3. **Bổ sung kiểm thử hồi quy:** Viết bài kiểm thử tự động xác nhận mã nguồn đang chạy căn bậc hai thực trên các số không phải số chính phương.
