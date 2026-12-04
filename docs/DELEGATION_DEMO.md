# Chạy và trình bày DAO Governance Simulator

Ứng dụng mở trực tiếp **Adaptive Delegation Governance**, chỉ dùng phiên bản sửa đổi. Ba tab là Mạng DAO, Đối chứng & kết quả và Đề xuất cho DAO. Các hướng dẫn nhiều màn hình trước đây đã được lưu trữ.

## Khởi động

```powershell
cd D:\BTL_Blockchain
python project.py run
```

Mở http://127.0.0.1:8501. Nếu cổng bận: `python project.py run --port 8510`. Trong gói ZIP, tạo môi trường mới rồi cài:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
.\.venv\Scripts\python.exe project.py run
```

Sau khi cài thư viện, dữ liệu và tính toán demo chạy ngoại tuyến. Liên kết nguồn chỉ cần mạng khi người dùng mở. Không có giao dịch blockchain thật.

## Preset trình diễn có chủ đích

Giữ seed 2026, 24 chủ nguồn + 8 đại diện, tổng 4 triệu VP, T₀=1 triệu, T′=600 nghìn, Alpha_QC1=1, nguồn tập trung, tham gia 0,65, bật vắng đại diện đầu, chưa bật trần. Đây là preset minh họa quan hệ nhân quả, không phải một seed được chọn để chứng minh cơ chế thắng.

1. Bấm **Khởi tạo mạng**. Đại diện `receiver_000` nhận phần lớn cạnh; mỗi đường là VP thực từ mô hình. Chọn đại diện này trong danh sách tác nhân để xem số VP sở hữu, nhận, kiểm soát và đã bỏ riêng.
2. Bấm **Một bước**: pha phân bổ chốt mạng; số VP bỏ vẫn bằng 0. Bấm tiếp để bỏ phiếu rồi cập nhật lịch sử. Hoặc dùng **Một vòng** để hoàn tất cả ba pha.
3. Chạy đến vòng 2–4. Đại diện đầu bị buộc vắng theo lịch sốc đã khai báo. Xem nhật ký `absent`, sau đó `trust` và `withdraw` ở phân bổ vòng sau. Có thể xem lại các trạng thái trước bằng thanh thời gian.
4. Sau khi hoàn tất vòng, mở **Thiết lập mạng và chính sách**, bật trần, giữ tỷ lệ tổng nguồn=0,05 tức C_D=200.000 VP, rồi bấm **Áp dụng chính sách cho vòng kế**. Mạng hiện tại được giữ. Bấm **Một bước** để thấy `over_capacity`, `return`, `redelegate`, `abstain` hoặc `no_capacity` thực tế. VP sở hữu không bị cắt.
5. Dùng **Chạy liên tục** để quan sát mỗi giây một pha; **Tạm dừng** để giải thích một tác nhân. Tự dừng ở 100 vòng để giới hạn tài nguyên. **Đặt lại** chạy lại mạng khởi đầu với cấu hình đã chốt gần nhất. Muốn quay về preset chưa trần thì tắt trần và Khởi tạo.
6. Tab **Đối chứng & kết quả** chạy 30 hoặc 50 vòng với 5 cơ chế từ cùng mạng gốc. Đối chứng này độc lập với thao tác bật trần giữa chuỗi đang trình diễn; không trộn hai thí nghiệm. Xem bảng chặn/qua mới, R/L, genuine relief và Pareto, tải JSON để kiểm tra.
7. Tab **Đề xuất cho DAO** trình bày chính sách và bộ nhiều seed đã lưu. Phải đọc kết luận theo bảng kết quả thật. Một seed minh họa luôn hiện chưa đủ bằng chứng khuyến nghị.

Đổi quần thể/seed cần Khởi tạo; chỉ đổi chính sách được Apply ở ranh giới vòng. Cấu hình chưa bấm không ghi đè kết quả đang chạy. Nếu tham số không hợp lệ, thông báo lỗi xuất hiện và trạng thái đã chốt vẫn giữ nguyên.

## Thuyết trình khoảng 4 phút

**0:00–0:40 — Vấn đề.** “Đề tài của nhóm không chỉ hỏi một đề xuất có thông qua hay không. Chúng tôi hỏi DAO phụ thuộc vào ai, và điều gì xảy ra nếu đại diện lớn vắng mặt. Lịch sử cho phép chẩn đoán, nhưng để đánh giá thay đổi hành vi cần một mạng tác nhân giữ trạng thái qua nhiều vòng.”

**0:40–1:30 — Tương tác.** “Mỗi nút là một ví, mỗi mũi tên là quyền biểu quyết từ đúng chủ nguồn. Khi nhiều ví chọn cùng đại diện, sức chứa còn lại giảm. Đại diện vắng thì VP đang kiểm soát không tự động trở thành phiếu. Người ủy quyền quan sát attendance, giảm tin cậy và có thể chuyển sang người khác ở vòng sau. Lựa chọn của một ví thay đổi lựa chọn khả dụng của những ví còn lại.” Bấm Một vòng, chọn đại diện đầu và xem nhật ký.

**1:30–2:20 — Chính sách.** “Nhóm đề xuất giới hạn VP nhận ủy quyền, giữ nguyên VP sở hữu. Phần vượt trả về chủ; chủ có thể tự bỏ, chuyển người khác hoặc nghỉ. Cơ chế chạy trước snapshot. Đây là thiết kế nghiên cứu cần strategy mới, không phải chức năng có sẵn mà chỉ cần bật trong Decentraland.” Bật trần và chạy phân bổ; chỉ các sự kiện thực sự xuất hiện mới được dùng để giải thích.

**2:20–3:20 — Kiểm chứng và đánh đổi.** “Năm cơ chế dùng cùng quần thể và cùng nguồn ngẫu nhiên. Chúng tôi chạy 50 vòng trên cả mạng tập trung/phân tán, tham gia thấp/cao, vắng mặt, hết chỗ, Sybil và phản ứng tham gia hai chiều. R giảm phụ thuộc phải đi cùng L, số bị chặn và qua mới. Nếu chỉ làm mọi đề xuất thất bại, R cao cũng không phải chính sách hữu ích.” Mở bảng và đồ thị, đọc các con số của bộ validation đã lưu trong báo cáo.

Con số có thể đọc thêm: “Trần 2,5% được chọn chỉ từ development; trên sáu môi trường validation, R đạt 40–90,65%, L từ −21,13 đến 1,87 đpt. Nhưng tham gia thấp có nhiều lượt bị chặn được bù bằng lượt qua mới và một môi trường không đạt cổng CI, nên nhóm chỉ gọi đây là ứng viên nghiên cứu.”

**3:20–4:00 — Giá trị và giới hạn.** “Trên 37 Draft lịch sử, riêng điều chỉnh T giữ 33 đề xuất qua và giảm pivotal từ 6 còn 1. Chúng tôi đã kiểm tra lại từ phiếu gốc, nhưng không coi đó là bằng chứng cho mạng động. Sản phẩm giúp DAO thử chính sách trước triển khai, phát hiện đình trệ hoặc tập trung trở lại, và công bố khi chưa đủ bằng chứng. Bước tiếp theo là thu mạng ủy quyền thật, kiểm thử strategy chống tính trùng và thử nghiệm không ràng buộc có giám sát.”

## Tái lập kết quả và kiểm thử

```powershell
python tools/run_delegation_research.py --seeds 30 --rounds 50 --workers 6
python -m pytest tests/test_dynamic_delegation.py tests/test_delegation_ui.py -q
python tools/verify_delegation_delivery.py
```

Pipeline khóa hash nguồn và protocol; nếu mã hoặc thiết kế đổi, dùng `--output artifacts/adaptive_delegation_new` thay vì ghi đè kết quả khác thiết kế. Bộ chạy đầy đủ cần thêm NumPy/Pandas đã có trong runtime; công cụ vẽ cần Matplotlib. Hình PNG/SVG phục vụ slide nằm trong `artifacts/adaptive_delegation/figures/`.

Gói runtime hiện hành ở `artifacts/current_demo/DAO_Governance_Simulator.zip` có bảng chính sách và hình cần cho demo. Tái thu thập hoặc dựng phiếu raw yêu cầu repository đầy đủ có `datasets/`. Các log và nguồn trước sửa được giữ để kiểm toán. Bản kết quả superseded được chuyển vào ZIP sao lưu ngoài workspace; xem `CURRENT_DEMO.md`.
