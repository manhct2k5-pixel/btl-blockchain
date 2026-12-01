# Tính chất QC1 và nghiệm chính xác

Đặt Y=sumYesVP, N=sumNoVP và C(a)=sum_Yes min(v_i,aT). Trên miền0<a<=1, T>=0, outcome=1{Y>N}1{C(a)>=T}.

**Định lý1.** Với phiếu cố định, giảm a không thể chuyển fail thành pass. Mỗi min(v_i,aT) không giảm theo a; điều kiện đa số không đổi. Bởi vậy tập pass là một khoảng trên, hoặc rỗng. a=1 tương đương Y>=T vì nếu Y>=T thì sum min(v_i,T)>=T, và chiều đảo hiển nhiên. Khi T=0 chỉ còn đa số.

**Nghiệm tới hạn.** Nếu Y<=N hoặc Y<T, nghiệm rỗng. Nếu T=0 và Y>N, alpha_critical=0. Với T>0, sắp z_i=v_i/T dương tăng dần. Sau k phần tử đã bão hòa, C(a)/T=P_k+(m-k)a. Nghiệm ứng viên a=(1-P_k)/(m-k); chọn đoạn đầu tiên ứng viên<=z_(k+1). Tính bằng Fraction từ biểu diễn thập phân VP nguồn. Đây là nghiệm chính xác đối với số VP API đã lưu, không khẳng định khôi phục toàn bộ độ chính xác token trước API.

**Định lý2–3.** Pivotality không đơn điệu. VíYes có100 VP và hai víYes khác60 VP mỗi ví, T=100. M0: rút ví 100 còn120, nên ví lớn không pivotal. a=1/3: tổng được tính100, rút ví lớn còn200/3<100; ví lớn trở thành pivotal. Điều kiện đa số vẫn đúng. Do đó giảm trần có thể tạo phụ thuộc mới dù không đổi phiếu.

**Định lý4.** Giảm pivotality có thể chỉ phản ánh đình trệ. Hai víYes100và20, T=100: M0 pass và ví 100 pivotal; a=.1 fail cả khi có và khi rút, pivotality0. Không có cải thiện vận hành.

**Định lý5.** HHI, Gini, Nakamoto và tỷ trọng VP gốc không đổi khi chỉ sửa đóng góp vào ngưỡng. Phân bố VP hiệu dụng không thể thay cho phân bố VP gốc.

**Khoảng pivotal.** Cho f=alpha_full, r=alpha_without của chính ví whale đã cố định. VíYes không thể làm kết quả tốt hơn khi bị rút, nên f<=r khi cả hai tồn tại và pivotal trên[f,r). Nếu r không tồn tại nhưng f tồn tại thì khoảng[f,1] trong miền nghiên cứu. Nếu cả hai không có thì không pivotal. VíNo có thể tạo tình huống ngược: [r,f), hoặc[r,1] khi full không có nghiệm; luôn kiểm tra đa số sau rút. VíAbstain không thay đa số/ngưỡng. Hòa phiếu thất bại, không có phiếu thất bại. T=0 nghiệm0 phải kết hợp điều kiện đa số và endpoint. Không có whale thì hai nghiệm giống nhau.

Khoảng toàn miền được phân hoạch bởi tất cả f,r, có điểm trái bao gồm và điểm phải không bao gồm; điểm 1 tách riêng. CRITICAL_ALPHA_V3 và CONTINUOUS_ALPHA_REGIONS lưu phân số, không nội suy từ lưới.

Các định lý được kiểm bằng test biên, phản ví dụ và kiểm tra ngẫu nhiên đơn điệu. Kết quả133 proposal tái lập25pivotal tạiM0,28tại1/3 và13 proposal bị chặn. PIVOTALITY_TRANSITIONS phân rã xuất hiện mới, mất, không đổi và mất vì bị chặn.
