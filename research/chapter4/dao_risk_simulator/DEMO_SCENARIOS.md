# Năm kịch bản trình diễn đã thực thi

Các trường hợp được chọn trước để minh họa, seed4302027. Không dùng chúng ước lượng tần suất thao túng. `demos/DEMO_CONTRACT.json` ghi kỳ vọng trước thực thi, `DEMO_RESULTS.json` ghi5/5PASS; mỗi thư mục có scenario, results, summary, report và manifest. Chạy lại bằng `python chapter4/dao_risk_simulator/demos.py`.

| Demo | Cấu hình | Kỳ vọng kiểm tra và kết quả |
|---|---|---|
|1. TW | SWITCH,replicate95 | VP không đồng đều; tổng điểm TW bằng nguồn tally. Đã chạy, kiểm tra đạt; không suy ví lớn là attacker thực |
|2. QV/SPLIT | SPLIT,replicate9,grant ngoại sinh,k1→4 | Tổng nguồn và tiền giữ nguyên, TW không đổi điểm; QV tăng điểm căn bậc hai và policy success False→True. Đã đạt |
|3. Capping | Cùng SPLIT9,cap25k/100k/200k | Điểm hiệu lực thay đổi theo trần, source VP không đổi. Đã đạt; không kết luận trần thấp luôn kém an toàn |
|4. VE | VE_MOBILIZE22,remaining0,25;amount0,5→1; thêm biến thể remaining0,25→1 | Khóa thực đo tại snapshot; tăng amount gấp đôi làm điểm gấp đôi trong độ chính xác hiển thị; đổi remaining đổi điểm/end. Đã đạt; VE không xếp cùng nhóm VP |
|5. Thông tin | SPLIT9:thiếu grant,informed có grant,uninformed,general | Thiếu grant NOT_READY; grant hợp lệ eligible; uninformed targeted INFEASIBLE; general NOT_READY. Đã đạt, không nhận dạng proposer thực |

Khi kiểm tra số thập phân điểm VE đã được model xuất ra, phép nhân2 dùng sai số tuyệt đối<10^-100 để tôn trọng độ chính xác hiển thị; không sửa công thức hay outcome của model cho khớp chuỗi thập phân. Chứng cứ outcome vẫn từ model gốc.

Để demo tương tác, nhập scenario.json tương ứng ở Tái lập & xuất hoặc cấu hình cùng template/replicate. Trong demo2/3/4, scenario.json là cấu hình nguồn; các request sau biến đổi và factor_value nằm trong manifest/CSV. Có thể chạy lại lưới từ trang Độ nhạy. Không diễn giải năm demo chọn trước là một mẫu Monte Carlo ngẫu nhiên.
