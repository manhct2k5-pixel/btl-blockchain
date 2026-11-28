# BỘ HỒ SƠ KIỂM TOÁN VÀ HIỆU CHỈNH MONTE CARLO CẤP A (MỤC 4.3 V2)

**Đề tài:** Mô phỏng dựa trên tác tử về thao túng biểu quyết và cơ chế phòng thủ trong quản trị phi tập trung: Trường hợp Decentraland DAO  
**Thư mục kiểm toán:** `chapter4/experiments/monte_carlo_main_audit_v2/`

---

## 1. MỤC TIÊU VÀ BỐI CẢNH KIỂM TOÁN

Đợt kiểm toán độc lập được thực hiện nhằm xử lý ba vấn đề phương pháp luận và kỹ thuật trong đợt Monte Carlo Cấp A chính thức của Mục 4.3:
1. **Khắc phục lỗi thu thập kiểm thử:** Sửa lỗi runner trong `verify_main.py` để thực sự thực thi 10 bài kiểm thử của `test_main_mc.py`, nâng tổng số bài kiểm thử thực tế đạt lên 377 bài (và 380 bài bao gồm bài kiểm thử kiểm toán mới).
2. **Làm rõ điều kiện thông tin của kịch bản SPLIT:** Phân định rõ kịch bản phân tách ví trước snapshot ($g - 1 < g < g + 10$) là kịch bản có điều kiện thuộc **Tình huống A: Tác tử là người khởi tạo đề xuất có thông tin nội bộ (Informed Proposer Sybil)**. Bóc tách phân tích đóng góp cho thấy sự chênh lệch phòng thủ giữa QV/Capping và TW phụ thuộc 100% vào họ SPLIT.
3. **Thống nhất công thức số học của Quadratic Voting:** Xác nhận mã nguồn thực thi căn bậc hai thực $VP^{1/2}$ độ chính xác cao 100 chữ số thập phân, không làm tròn xuống số nguyên. Đính chính ký hiệu $\lfloor\sqrt{VP}\rfloor$ trong tài liệu thiết kế ban đầu.
4. **Hiệu chỉnh các kết luận học thuật:** Loại bỏ các nhận định vượt quá bằng chứng, bảo đảm tính khách quan, chặt chẽ và trung thực khoa học.

---

## 2. DANH MỤC CÁC TỆP TIN KIỂM TOÁN V2

| Tên tệp tin | Nội dung và vai trò |
|---|---|
| `TEST_DISCOVERY_FIX.md` | Báo cáo chi tiết nguyên nhân lỗi runner unittest và giải pháp khắc phục. |
| `TEST_EXECUTION_LOG.txt` | Nhật ký đầy đủ của 377 bài kiểm thử hệ thống được thực thi thực tế qua pytest. |
| `SPLIT_TIMING_AND_INFORMATION.md` | Báo cáo kiểm toán 6 câu hỏi về môi trường thông tin và phân định 2 tình huống của SPLIT. |
| `SPLIT_CONTRIBUTION_ANALYSIS.md` | Bảng phân tích đóng góp chi tiết từng họ tấn công và mức độ phụ thuộc vào SPLIT. |
| `QV_FORMULA_AUDIT.md` | Báo cáo đối chiếu công thức toán học và mã nguồn số học của Quadratic Voting. |
| `STATISTICAL_RECHECK.md` | Bảng tái xác minh độc lập toàn bộ các số đếm, mẫu số, khoảng tin cậy và chênh lệch ghép cặp. |
| `CONCLUSION_REVIEW.md` | Báo cáo rà soát và hiệu chỉnh 6 nhận định vượt quá bằng chứng. |
| `CH4_4_3_REPORT_REVISED.md` | Bản thảo hoàn thiện Mục 4.3 đã hiệu chỉnh, sẵn sàng đưa vào Luận văn học thuật. |
| `MC_MAIN_AUDIT_REVIEW.md` | Báo cáo tổng kết kiểm toán độc lập và trả lời 10 câu hỏi kết luận. |
| `audit_runner.py` | Kịch bản kiểm tra cổng kiểm toán tự động, thực thi 380 bài kiểm thử với cơ chế fail-closed. |
| `tests/test_audit_fixes.py` | Bộ bài kiểm thử xác minh căn bậc hai thực của QV, bóc tách SPLIT và bảo toàn dữ liệu gốc. |
| `AUDIT_GATE.json` | Chứng chỉ cổng kiểm toán xác nhận toàn bộ 380 bài kiểm thử đạt 100%. |

---

## 3. HƯỚNG DẪN TÁI LẬP KIỂM TOÁN (REPRODUCIBILITY INSTRUCTIONS)

Để chạy lại toàn bộ quy trình kiểm toán độc lập và xác minh cổng kiểm thử:

```powershell
python chapter4/experiments/monte_carlo_main_audit_v2/audit_runner.py
```

### Các bước kiểm tra tự động:
1. Thực thi toàn bộ 12 phạm vi kiểm thử với 380 bài kiểm thử (100% passed).
2. Kiểm tra fail-closed: bảo đảm mọi scope đều có số bài kiểm thử $> 0$.
3. Kiểm tra mã băm SHA-256 xác nhận bộ dữ liệu gốc trong `monte_carlo_main/` được bảo toàn nguyên vẹn 100%.
4. Cập nhật chứng chỉ cổng vào `AUDIT_GATE.json`.
