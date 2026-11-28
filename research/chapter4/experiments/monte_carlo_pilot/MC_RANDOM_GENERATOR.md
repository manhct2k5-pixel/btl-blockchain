# Nguồn ngẫu nhiên và hợp đồng tái lập

Generator LEVEL_A_WORLD_GENERATOR_V1 dùng random.Random của thư viện chuẩn Python, với một đối tượng riêng cho mỗi stream trong mỗi world. Seed được xác định bằng SHA256 của JSON canonical chứa generator version, master seed, group, replicate ID, family và tên biến.

Family có stream scenario_selection riêng dùng nhãn FAMILY_SELECTION. Sau khi chọn family, các stream là vp, preferences, budgets, information, attack, ownership và locks. Không dùng hash() mặc định, thời gian máy hoặc trạng thái RNG toàn cục để sinh world.

Choice rời rạc lấy đều các giá trị trong danh sách. Số nguyên dùng randint đóng cả hai đầu. Bernoulli dùng p hữu tỷ và randrange(mẫu số)<tử số, tránh sai số xác suất do float. Tiền/VP đầu vào được ghi thập phân hữu hạn; các quyết định utility và kết quả biểu quyết vẫn dùng hữu tỷ hoặc chứng nhận căn.

Mechanism không nằm trong seed cho world. Mỗi cơ chế nhận deepcopy của cùng config; không có draw mới trong simulate. Do đó đảo thứ tự TW/QV/CAP không thay world, belief, ngân sách hoặc kết quả riêng của từng cơ chế.

SEEDS.json ghi master, stream seed, world ID, group, replicate ID và hash world. WORLDS.json lưu toàn bộ draws sau các biến đổi ràng buộc và cấu hình đầu vào. MC_PILOT_RESULTS.csv ghi model/generator/numeric version, seed, contract hash, distribution hash, input hash riêng nhánh và shared_world_hash chung.

CODE_MANIFEST.json bao phủ mã pilot và các module cơ chế/attack kế thừa. PROTECTED_INPUTS.json giữ toàn checksum tệp cũ, bao gồm catalog và đầu vào liên quan. Phiên chạy dùng Python 3.12.10; khả năng byte-identical được kiểm trong môi trường này, không hứa mọi phiên bản Python đều cho cùng chuỗi cấp cao.

Generator không rejection-sample theo tính khả thi hoặc outcome. Mọi world qua schema được giữ cùng kết quả feasibility, kể cả không đủ budget, quyền hoặc deadline. Seed không được thay để tạo đáp án đẹp.

## Kiểm đã làm

Kiểm cùng seed tạo cùng world; tách stream khi đổi miền VP không đổi profile principal; hỗ trợ miền hữu hạn; cùng target trước outcome; asset-first VE; chia nguồn bảo toàn; không tăng budget theo alias; chạy cơ chế ngược thứ tự. Hai lượt đầy đủ cùng 120 world cho tám tệp kết quả giống byte.

EXECUTION_LOG.json giữ thứ tự cơ chế thực đã chạy và UTC của thao tác chương trình. Vì lượt replay đảo thứ tự và có thời gian máy khác, nhật ký này không nằm trong tám tệp được yêu cầu giống byte. Timestamp nhật ký không được dùng làm thời gian hoàn tất hành động hoặc latency blockchain.
