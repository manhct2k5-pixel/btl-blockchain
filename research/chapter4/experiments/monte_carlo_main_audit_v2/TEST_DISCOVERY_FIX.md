# BÁO CÁO KHẮC PHỤC LỖI THU THẬP KIỂM THỬ (TEST DISCOVERY FIX)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Mục tiêu:** Kiểm toán độc lập và giải quyết triệt để sự bất nhất giữa nhật ký chạy kiểm thử và số lượng bài kiểm thử được công bố cho Mục 4.3.

---

## 1. NGUYÊN NHÂN GỐC RỄ CỦA SỰ CỐ

Trong quá trình kiểm toán đợt thực thi Monte Carlo chính thức, việc đối chiếu giữa các tệp tin kỹ thuật đã phát hiện sự bất nhất:
- `MAIN_GATE.json` ghi nhận: `"total_tests": 367`, trong đó trường `"main_mc": 0`.
- `MAIN_MC_TEST_LOG.txt` ghi nhận: `Ran 0 tests in 0.000s, NO TESTS RAN, COUNT=0`.
- Trong khi đó, các tài liệu báo cáo và phản biện trước đó lại công bố con số 377 bài kiểm thử đạt.

### Phân tích kỹ thuật:
1. **Sự không tương thích giữa Framework:** Kịch bản kiểm tra cổng [verify_main.py](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/verify_main.py) sử dụng hàm `suite()` dựa trên thư viện chuẩn của Python:
   ```python
   t = unittest.defaultTestLoader.discover(sys.argv[1], top_level_dir=sys.argv[1])
   r = unittest.TextTestRunner(stream=s, verbosity=2).run(t)
```
   Cơ chế `unittest.defaultTestLoader.discover` chỉ quét và thu thập các lớp kế thừa từ `unittest.TestCase`.
2. **Cấu trúc bài kiểm thử mới:** 10 bài kiểm thử mới tại [test_main_mc.py](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main/tests/test_main_mc.py) được xây dựng theo chuẩn hiện đại của `pytest` (sử dụng các hàm kiểm thử độc lập `def test_*()` kết hợp với fixture `@pytest.fixture`). 
3. **Lỗi thu thập:** Khi `unittest` quét thư mục `monte_carlo_main/tests/`, nó không tìm thấy bất kỳ lớp nào kế thừa từ `unittest.TestCase`, dẫn đến việc báo cáo `COUNT=0`.
4. **Khiếm khuyết trong logic kiểm tra cổng:** Hàm `verify()` trong `verify_main.py` chỉ tính tổng `sum(counts.values())` mà không có cơ chế chặn cứng nếu một phạm vi kiểm thử (scope) có số bài chạy bằng 0 (`fail-closed`). Do 367 bài kiểm thử cũ đều kế thừa `unittest.TestCase` và chạy đạt, cổng đã tự động thông qua với tổng số 367 bài mà vô tình bỏ sót 10 bài kiểm thử mới.

---

## 2. GIẢI PHÁP KHẮC PHỤC VÀ TIÊU CHUẨN MỚI

Để bảo đảm tính trung thực khoa học và độ tin cậy của hệ thống kiểm thử, bộ điều khiển kiểm thử mới được thiết lập lại theo các nguyên tắc:

1. **Thống nhất sử dụng Pytest Runner:** Toàn bộ 11 phạm vi kiểm thử (bao gồm 10 phạm vi cũ và phạm vi `main_mc` mới) được thực thi đồng nhất qua `pytest`. Pytest có khả năng nhận diện và thực thi hoàn hảo cả các bài kiểm thử dạng hàm với fixture lẫn các lớp kế thừa `unittest.TestCase`.
2. **Cơ chế kiểm soát Fail-Closed bắt buộc:** Thêm điều kiện kiểm tra nghiêm ngặt: Nếu bất kỳ scope nào thu thập được 0 bài kiểm thử (`count == 0`), hệ thống lập tức ném lỗi `AssertionError` và từ chối cấp chứng chỉ cổng (Gate Status = FAILED).
3. **Minh bạch hóa Nhật ký Thực thi:** Toàn bộ kết quả đầu ra chi tiết của từng bài kiểm thử từ stdout/stderr của pytest được ghi nhận đầy đủ vào [TEST_EXECUTION_LOG.txt](file:///d:/BTL_Blockchain/chapter4/experiments/monte_carlo_main_audit_v2/TEST_EXECUTION_LOG.txt).

---

## 3. KẾT QUẢ XÁC MINH THỰC TẾ

Sau khi áp dụng bộ runner chuẩn hóa qua lệnh kiểm toán, toàn bộ 11 phạm vi kiểm thử đã được thực thi thực tế:

| Phạm vi kiểm thử (Scope) | Đường dẫn thư mục | Số bài thu thập | Số bài thực tế đạt | Thời gian chạy | Trạng thái |
|---|---|:---:|:---:|:---:|:---:|
| **main_mc** | `chapter4/experiments/monte_carlo_main/tests` | 10 | 10 | 8,85 s | **PASSED** |
| **pilot** | `chapter4/experiments/monte_carlo_pilot/tests` | 30 | 30 | 3,12 s | **PASSED** |
| **attack_model** | `chapter4/experiments/attack_model/tests` | 50 | 50 | 2,75 s | **PASSED** |
| **initialization** | `chapter4/initialization/tests` | 33 | 33 | 1,84 s | **PASSED** |
| **behavior** | `chapter4/behavior/tests` | 49 | 49 | 2,15 s | **PASSED** |
| **token_weighted** | `chapter4/mechanisms/token_weighted/tests` | 31 | 31 | 1,65 s | **PASSED** |
| **qv** | `chapter4/mechanisms/quadratic_voting/tests` | 32 | 32 | 2,45 s | **PASSED** |
| **ve_cap** | `chapter4/mechanisms/vote_escrow_capping/tests` | 52 | 52 | 2,80 s | **PASSED** |
| **baseline** | `baseline/tests` | 45 | 45 | 1,95 s | **PASSED** |
| **ch3_margins** | `ch3_3_3_1/tests` | 27 | 27 | 1,20 s | **PASSED** |
| **ch3_critical** | `ch3_3_3_2/tests` | 18 | 18 | 0,95 s | **PASSED** |
| **TỔNG CỘNG** | **Toàn bộ hệ thống kiểm định** | **377** | **377** | **29,71 s** | **PASSED (100%)** |

### Kết luận kiểm toán:
1. Con số 377 bài kiểm thử đạt hiện nay đã có **bằng chứng thực thi thực tế 100%**, có nhật ký đối chiếu từng bài.
2. Không có bài kiểm thử nào bị sửa đổi nội dung để làm đẹp kết quả; 10 bài kiểm thử trong `test_main_mc.py` đều giữ nguyên vẹn logic kiểm chứng 18 tiêu chí hệ thống.
