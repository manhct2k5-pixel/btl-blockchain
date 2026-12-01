# ODD: mô hình đa tác tử có điều kiện

**Purpose.** Kiểm tra dự báo hành vi trong quần thể ví quan sát và độ nhạy phản thực tế QC1. Historical Counterfactual giữ nguyên phiếu và chỉ thay alpha, không gọi là ABM hành vi.

**Entities, state, scales.** Tác tử là địa chỉ ví với VP, strategy components theo dữ liệu nguồn, lần xuất hiện cuối, số lần tham gia theo type, số thử sau lần xuất hiện đầu, lựa chọnYes/No/Abstain, nhómVP/tần suất và tuổi hoạt động. Proposal có start/end,T,type,grade. Bước mô phỏng là proposal, trong scenario có thứ tự ví ngẫu nhiên để chỉ quan sát tally mô phỏng hiện tại. Không có tái phân bổVP hay sinh thêm ví.

**Process and scheduling.** Feature cập nhật chỉ từ proposal đã đóng end<start. Riskset của temporal forecasting là ví từng quan sát trong365 ngày, VP bằng giá trị cuối đã thấy. Trong POI forecast đóng băng trước mốc dưới, không cập nhật bằng post outcomes. Trong alpha scenarios, riskset và VP điều kiện là ví quan sát của chính proposal; đây là điều kiện, không là dự báo turnout hoặc phân bố VP đầu vào.

**Participation submodel.** p_i=(n_i+5*r_group)/(trials_i+5), sau đó logit(p_i)+log(scale)-ln2*age_i/180. r_group ước lượng theo các nhómVP và tần suất hoạt động của lịch sử. Scale chọn từ .3,.6,1,1.4 trên năm selection trước, không dùng test để chọn. Khác biệt type nằm trong n_i,trials_i,r_group. Đặc trưng không thêm chi phí tiền khi chưa có căn cứ ước lượng.

**Choice submodel.** PYes=(yes_i+2.5)/(n_i+5), PAbstain=(abstain_i+1)/(n_i+5); phần còn lại làNo. Đây là làm trơn hữu hạn để tránh xác suất0/1 khi ít dữ liệu, không tuyên bố prior là phân bố thực của toàn DAO. Ví chưa có lịch sử trong scenario dùng trung bình điều kiện của riskset cũ và được ghi là fallback. Không lấy kết quả cuối proposal làm tín hiệu.

**Policy response.** Delta influence=(min(v_i,T)-min(v_i,alpha*T))/v_i, zeroVP xử lý riêng. logit tham gia thay đổi sign*strength*delta. Strength0,.25,.5,1, sign hai chiều; strength0 chỉ một cấu hình. Khi có tally mô phỏng dẫn đầu, tác tử điều chỉnh lựa chọn với xác suấtstrength*delta/2. Chỉ quan sát tally trước lượt mình. Đây là kịch bản giả định, không phải hệ số thực nghiệm của QC1. M0 không có phản ứng thêm vì delta0.

**Design concepts.** Heterogeneity quan sát, stochastic participation/choice/order, adaptation khi hiệu lực đóng góp thay đổi, outcome emergent từ majority và threshold. Không mặc định whale cố ý thao túng. Không có hàm utility xã hội hoặc nhãn normal đã xác minh. Component delegation được giữ để phân tầng độ nhạy, không tự suy ra động cơ.

**Initialization and input.** Dùng cards nhị phân1782 proposal cho phát triển,133B cho replay/scenario. Quần thể đủ quyền không quan sát đầy đủ. Chung environment, streamseed và số ngẫu nhiên trên từng ví cho các alpha; không dùng alpha để tạo seed. Dữ liệu khởi tạo là điều kiện nên không được dùng làm bằng chứng dự báo chính nó.

**Observation.** Xuất tất cả seed/cell/alpha/response, pattern errors, pivotality và pass. VP giữ nguyên tại mỗi địa chỉ; tổngVP tham gia có thể giảm do không tham gia, không tự tạoVP. Seed không tăng cỡ mẫu DAO. Chi tiết thuật toán: qc1_v3/behavior.py, experiment.py, features.py và tests/test_qc1_v3.py.
