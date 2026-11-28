# Khởi tạo mục 4.1.1

Python 3.10 trở lên, chỉ thư viện chuẩn và module Baseline có sẵn. Chạy từ D:\BTL_Blockchain. Không cần truy cập mạng để khởi tạo hoặc kiểm lại; không chạy collector, quyết định tác tử hay Monte Carlo.

~~~powershell
python chapter4/initialization/initialize.py
python chapter4/initialization/verify.py
~~~

Lệnh đầu tạo outputs cho cả A/B và kiểm replay A tới cuối. Lệnh sau chạy kiểm thử, kiểm độc lập trạng thái đầu rồi tái lập vào replay_outputs với socket bị chặn. Không ghi đè dữ liệu hoặc mã ở các mục trước. TEST_LOG.txt và VERIFICATION.json là bằng chứng kiểm, RUN_LOG.txt/VERIFY_LOG.txt là nhật ký lần bàn giao.

Có thể chạy riêng kiểm thử:

~~~powershell
python -m unittest discover -s chapter4/initialization/tests -v
~~~

## Chế độ và tệp xuất

- mode_A: 6.004 ví hồi cứu, 1.023 môi trường; phiếu ban đầu bằng 0. Hàng đợi 63.662 retained votes chỉ cho bộ kiểm.
- mode_B: 6.004 địa chỉ như quần thể giả định cố định, 1.023 môi trường, không nhập hàng đợi hoặc mạng tham gia; VP/quyền/utility/ngân sách thiếu không suy diễn.
- evaluation_archive: sự kiện, cạnh ví–đề xuất hồi cứu và đối chiếu Baseline từng proposal. Không đưa trực tiếp cho luật hành vi.

Mỗi mode có CONFIG.json, AGENTS_INITIAL.json, RESOURCE_ACCOUNTS.json, PROPOSALS_INITIAL.json, CONTEXT_STATES_INITIAL.json và NETWORK_POLICY.json. File cấu hình có seed và randomness_used=false. Initial context rỗng là cách tạo theo yêu cầu, không thiếu định nghĩa trạng thái: agent_view trả mặc định null/UNVERIFIED cho cặp hợp lệ sau start.

PROPOSALS_INITIAL là thiết lập hành chính có các cờ sau đóng, không phải thông tin công khai cho tác tử. agent_view là hợp đồng chỉ đọc đã lọc. Lịch sự kiện thực thi, tín hiệu xã hội và toàn bộ lịch thay phiếu chưa được tái dựng.

## Cấu hình B tùy chọn

~~~powershell
python chapter4/initialization/initialize.py --scenario chapter4/initialization/SCENARIO_TEMPLATE.json --seed 0 --output chapter4/initialization/scenario_outputs
~~~

Output phải nằm trong thư mục nhiệm vụ. Template rỗng không tạo thêm tiền, quyền hoặc tác tử. Chỉ nhận các trường của INPUT_DATA_CONTRACT. A không chấp nhận override. Cùng principal dùng chung số dư; VP giả định vẫn UNVERIFIED và không là phiếu.

verify.py kiểm bộ outputs mặc định. Nếu muốn kiểm một cấu hình tùy chọn, cần một phép đối chiếu dành riêng cấu hình đó; không gọi số đếm của kiểm mặc định là chứng nhận mọi scenario.

## API khởi tạo

build_world tạo đối tượng A hoặc B. agent_view(wallet,snapshot_id) là giao diện thông tin ở đồng hồ hiện tại. advance_before(t) chỉ có cho replay A, áp toàn lô created<t. B từ chối gọi lịch vì luật 4.1.2 chưa có.

Một ví là một agent theo đơn vị quan sát; không có chức năng tự suy chủ, attacker hoặc eligibility. Không có import mạng ảnh hưởng/delegation chưa có chứng cứ. Tham chiếu block mạng phụ chưa biết giữ null.

## Kiểm nguồn và phạm vi

PROTECTED_INPUTS khóa 1.292 tệp trước nhiệm vụ. INPUT_AUDIT trong outputs ghi hồ sơ đã đọc. OUTPUT_MANIFEST khóa 17 tệp đầu ra; replay_outputs phải khớp byte. Số 1.023 replay khớp Baseline là đối chiếu cùng rule ứng viên, khác với 1.016 khớp trạng thái chính thức.

Tài liệu bắt đầu: ODD_FRAMEWORK, AGENT_NETWORK_MODEL, INITIALIZATION_DESIGN, STATE_VARIABLES, INPUT_DATA_CONTRACT, INITIALIZATION_VALIDATION và CH4_4_1_1_REPORT_DRAFT. Chỉ 4.1.1 đã triển khai; chưa phải ABM hành vi hoàn chỉnh.
