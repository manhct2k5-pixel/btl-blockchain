# Kiểm toán độ nhạy 4.4 V2

Chạy từ `D:\BTL_Blockchain`, Python với numpy và pytest. Tất cả đầu ra mới nằm trong thư mục này. Không chạy các runner cũ vì chúng ghi vào thư mục kết quả lịch sử.

~~~powershell
python chapter4/experiments/sensitivity_analysis_audit_v2/crossover_audit.py
python chapter4/experiments/sensitivity_analysis_audit_v2/difference_bands.py
python chapter4/experiments/sensitivity_analysis_audit_v2/seed_audit.py
python chapter4/experiments/sensitivity_analysis_audit_v2/extra_audit_artifacts.py
python chapter4/experiments/sensitivity_analysis_audit_v2/verify_audit.py --phase pre
python chapter4/experiments/sensitivity_analysis_audit_v2/replay_type_b.py
python chapter4/experiments/sensitivity_analysis_audit_v2/ve_audit.py
python chapter4/experiments/sensitivity_analysis_audit_v2/numerical_audit.py
python chapter4/experiments/sensitivity_analysis_audit_v2/verify_audit.py
~~~

`audit_common.prepare()` chỉ dùng một lần để đóng băng nguồn ở đầu đợt kiểm toán; không tái chạy để thay manifest. `PROTECTED_INPUTS.json` chứa SHA-256 của 1.759 tệp cũ. `READING_INDEX.json` ghi các tệp văn bản đã đọc. `protect()` so sánh byte hiện tại với manifest, không dùng sự tồn tại làm bằng chứng bất biến.

Gate trước chạy yêu cầu đủ 13 phạm vi cũ và kiểm thử đơn vị mới, không có phạm vi thu thập 0, không skip/error. Gate gắn hash toàn bộ mã Python kiểm toán và hợp đồng; đổi mã/hợp đồng phải chạy gate lại. Gate cuối bổ sung kiểm thử các đầu ra thực tế; không được chạy gate cuối trước khi tạo đủ dữ liệu. Các log từng phạm vi và `VERIFICATION.json` ghi số bài thực tế.

`replay_type_b.py` dùng 56 khóa ô gốc, tái tạo cấu hình theo world và chạy simulator với quyền thông tin được khai báo tường minh. Bộ nhớ đệm chỉ gộp cấu hình/điều kiện/grant/block giống hệt theo hash; mỗi cell/world vẫn có dòng riêng. Đầu ra 27.034 dòng không phải 27.034 world độc lập. Tính lại tổng hợp độc lập bằng `numerical_audit.py`; trường rỗng CSV biểu thị null, không đổi thành False hay 0.

`VE_SUPPLEMENT_CONTRACT.json` là đăng ký riêng sáu ô trước chạy. `active=False` ghi trạng thái lúc đăng ký; `VE_SUPPLEMENT_ACTIVATION.json` là bằng chứng kích hoạt sau gate, kèm hash và thời điểm UTC. Đây là phần bổ sung, không nhập vào 56 ô hay thay kết quả VE gốc. Tỷ lệ thời gian đo trên phần tối đa còn lại khả thi tại snapshot; tỷ lệ amount đo trên MANA khai báo. Sự kiện EXTEND tương lai không tác động snapshot; nếu thành no-op/rút ngắn khóa sau biến đổi thì được loại theo quy tắc hợp đồng.

Đọc báo cáo chính `CH4_4_4_REPORT_REVISED.md`, các kiểm toán chuyên đề, và `SENSITIVITY_AUDIT_FINAL_REVIEW.md` trước khi diễn giải kết quả. `CHECKSUMS.json` là manifest đầu ra cuối (không tự băm chính nó). `RNG_STREAM_AUDIT.json` bổ sung đối chiếu từng dictionary stream seed của 1.200 world: các stream vp, preferences, budgets, information, attack, ownership, locks và scenario_selection được dẫn xuất bằng SHA-256 từ version/master/group/replicate/family/variable trong mã sinh gốc.

`TYPE_B_EXECUTION_GATE.json`, `VE_SUPPLEMENT_EXECUTION_GATE.json` và `EXECUTION_CODE_MANIFEST.json` lưu gate/mã tại thời điểm chạy. `execution_code_snapshot/*.py.txt` bảo toàn byte mã đó. Sau khi chạy được khởi động, chỉ bổ sung script tái tạo metadata/hình và sửa cách hiển thị null của bảng chẩn đoán VE; `replay_type_b.py`, `information_v2.py` và hàm mô phỏng/phép biến đổi bổ sung không đổi. Gate trước chẩn đoán và gate cuối kiểm tra lại phiên bản hoàn chỉnh. Bản tái chạy từ mã hiện tại tạo cùng số liệu với ngữ nghĩa chẩn đoán đã sửa.
