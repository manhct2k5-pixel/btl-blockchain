# Kiểm toán seed

Seed sinh world thực tế là **4302027**. `run_sensitivity.py` nạp hợp đồng qua `main_generator.load_contract()` của 4.3, sửa kích thước mẫu nhưng không gán lại `master_seed`. Giá trị 4302028 trong hợp đồng đăng ký 4.4 và dòng in ra không đi vào bộ sinh.

`seed_audit.py` tái tạo cả 1.000 MAIN và 200 VE, đối chiếu toàn bộ cấu hình, master seed và các seed/stream được lưu: **1.200/1.200 khớp**. Chi tiết máy đọc được trong `WORLD_SEED_REGENERATION.json` và `MASTER_SEED_AUDIT.json`; kiểm thử seed dùng bộ sinh thay thế để kiểm tra đối số thực sự truyền vào, thay vì tìm chuỗi trong mã.

Type B sử dụng lại world 4.3 để ghép cặp giữa cơ chế/cấu hình. Đây không phải mẫu độc lập mới mang seed 4302028. Seed bootstrap riêng là **4302029**, 10.000 lần. `AUDIT_CONTRACT.json` trỏ tới hợp đồng sinh world thực tế và giữ nguyên seed; bản xuất world mới ghi seed thực. Hợp đồng gốc được giữ nguyên như bằng chứng sai lệch metadata, không sửa lịch sử kết quả.

`EFFECTIVE_SENSITIVITY_CONTRACT.json` là bản metadata hiệu chỉnh riêng: ghi master_seed=4302027, seed đăng ký cũ=4302028, generator thực `LEVEL_A_WORLD_GENERATOR_V2`, tái sử dụng world 4.3, điều kiện grant và phạm vi VE thực thi. `RNG_STREAM_AUDIT.json` đối chiếu riêng toàn bộ dictionary stream của 1.200 world, đều khớp: scenario_selection và bảy stream vp/preferences/budgets/information/attack/ownership/locks. Hàm `seed_for` dẫn xuất seed bằng SHA-256 từ version, master, group, replicate, family và variable; seed mô hình là stream `model` được lưu trong config. Không thay seed để làm đẹp kết quả.
