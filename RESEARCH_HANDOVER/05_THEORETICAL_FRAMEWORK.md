# Lý thuyết và cơ chế QC1

Gọi Y=ΣYes VP_i, N=ΣNo VP_i, T≥0. M0 chấp nhận khi Y>N và Y≥T. QC1(α) chấp nhận khi Y>N và Eα=ΣYes min(VP_i,αT)≥T, với 0<α≤1. Abstain không cộng vào Y,N hoặc Eα. Đa số dùng VP nguyên gốc. Hàm exact dùng Fraction từ chuỗi thập phân; α=1/3 là phân số, không phải 0.33. Khi T=0 điều kiện ngưỡng luôn đúng, đa số vẫn nghiêm ngặt. Khi T>0 số ví Yes tối thiểu ceil(1/α), chỉ là điều kiện cần.

Chứng minh α=1: nếu Y≥T thì hoặc một VP_i≥T, hoặc mọi VP_i<T và tổng min=Y≥T; chiều ngược do min≤VP_i. Vì vậy QC1(1)=M0. Với α giảm, từng min không tăng, nên đề xuất thất bại không thể trở thành qua khi giữ phiếu. Kết quả này không tự mở rộng sang hành vi thích nghi làm thay phiếu.

Chủ có W VP chia đều k ví đóng góp min(W,kαT), thay vì min(W,αT). Khi k≥ceil(W/(αT)), trần ví không còn cắt tổng nguồn của chủ. Tổng VP và quyền đa số vẫn W. HHI ví giảm từ (W/S)^2 thành (W/S)^2/k dù HHI chủ không đổi khi các phiếu giữ nguyên. Nakamoto ví cũng có thể tăng cơ học. Đây là lỗ hổng cấu trúc của giới hạn theo ví khi không có liên kết chủ đáng tin.

H3 cấu trúc: trên cùng phiếu, cùng cơ hội thêm Yes và counterfactual bỏ attacker thất bại ở cả hai cơ chế, QC1 qua kéo theo M0 qua. Vì vậy chênh lệch thành công không vượt M0 có thể đúng do tập thông qua co lại, kể cả đình trệ. Nếu counterfactual QC1 bị chặn còn M0 tự thông qua, hoặc hành vi đổi giữa cơ chế, không được suy ra định lý này cho chỉ tiêu causal success một cách vô điều kiện. Structural stress báo riêng, ABM thích nghi kiểm thật.

Chỉ tiêu phân bố: HHI=Σs_i²; Gini=2Σi x_(i)/(nΣx)−(n+1)/n; Nakamoto=min{k:Σ_topk VP>0.5ΣVP}; TopK=Σ_topK VP/ΣVP. Không đồng nhất phân bố tập trung với thao túng quan sát. Quyền lực theo chủ chỉ được tính trong thế giới tổng hợp có nhãn chủ khai báo.

Utility kế thừa dạng U=E[v(z)]−C−E[D]; ở mô hình rút gọn, B_i∈[.3,1.3], U_i=B_i×q−.05 cho normal, B_i×(1−q)−.05 cho harmful. Chi phí và ngân sách cùng đơn vị utility giả định. Không dùng số tiền grant làm lợi ích riêng hoặc VP làm USD. Quyết định chỉ dựa q, VP và ngân sách tại t, α công khai và outcome trước t; không đọc tally kỳ hiện tại.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
