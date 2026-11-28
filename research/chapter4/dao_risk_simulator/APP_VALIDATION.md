# Đối chiếu kết quả với mô hình gốc

Ứng dụng không chỉ hiển thị bảng Monte Carlo đã có. test_valid_scenario_calls_actual_engine_and_matches tạo một request, chạy service TW/QV/CAP, rồi gọi trực tiếp audited_simulate trên cùng config/grant cho từng cơ chế. Điểm từng lựa chọn và policy success khớp. test_real_modules_loaded kiểm đường dẫn tuyệt đối baseline/engine.py và wrapper4.4V2 để tránh import nhầm module cùng tên.

Demo SPLIT9 dùng đúng nguồn VP và shared principal. k1→4 giữ TW điểm không đổi, QV tăng điểm và đổi policy success, trong khi sổ tiền/sourceVP không tăng. Bộ thử conservation kiểm cả k1/2/4/8 và mọi principal. UI không có thuật toán tally riêng; Plotly vẽ từ options do model trả.

Demo VE22 dùng ledger/snapshot gốc: khi giữ lịch và tăng amount0,5→1, điểm gấp đôi trong sai số hiển thị<10^-100; đổi remaining tạo end khác và điểm khác. Test xóa các EXTEND tương lai khỏi cấu hình cho cùng kết quả snapshot, kiểm states.locked/end đúng CREATE tại thời điểm chốt. VE không được truyền cùng TW/QV/CAP trong một phép đối chứng.

Thông tin SPLIT đi qua validator thực. Thiếu grant, sai role/principal/content/timing, uninformed targeted và block rule thiếu đều bị chặn theo đúng trạng thái; general preallocation trả NOT_READY. Không mặc định execution thành công khi không hành động, không điền chi phí USD thực bằng0.

TypeA kiểm endpoint p0 cho TW17/452 và p1 cho QV19/257; valid root fraction đọc đúng0,7565 từ kiểm toán4.4. TypeB alias grid gọi model lại và tạo điểm khác, không nội suy. Ghép cặp được kiểm bằng ví dụ3world có chênh lệch biết trước1/3 và hai hướng bất đồng2/1.

Xuất request rồi nhập lại cho cùng đầu ra khoa học và input hash. Khác timing thực thi là bình thường. Đã kiểm đổi tham số và fingerprint làm vô hiệu kết quả phiên, và spy chứng minh hai lần run_scenario gọi model hai lần, không dùng cache đầu ra.

Explorer kiểm phạm vi1.023/63.662/6.004 và943assessed; số phiếu của proposal được chọn khớp Baseline. Cờ production deployment và thiếu chứng cứ được giữ trong bảng. Không nhận trạng thái Governance được quan sát làm đáp án cho thuật toán mô phỏng.

Đợt kiểm chứng cuối đạt505bài và5demo;1.854 tệp cũ giữ nguyên hash. Đây là xác minh triển khai trong phạm vi mô hình đã khai báo, không xác nhận rằng hành vi mô phỏng là động cơ hay rủi ro thực tế tại Decentraland.
