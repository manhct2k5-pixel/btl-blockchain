# So sánh ghép cặp

100 world MAIN được đánh giá theo ba cơ chế, tạo 100 bộ ba và 300 cặp so sánh theo world nếu xét cả TW–QV, TW–Capping, QV–Capping. Đây không phải 300 world độc lập. Cả ba giữ cùng registry nguồn, ngân sách, principal, utility, beliefs, target và lịch; chỉ biến đổi trọng số theo cơ chế.

68 world cùng khả thi dưới cả ba cơ chế; trong đó cùng 37 world được attacker chọn thực hiện. Việc các tập này trùng nhau là hệ quả của beliefs ngoại sinh cố định và điều kiện quyền/vốn chung, chưa chứng minh người thật sẽ chọn hành động giống nhau dưới các cơ chế.

## Chênh lệch trên 68 cơ hội chung

Định nghĩa D=policy_success của cơ chế thứ hai trừ cơ chế thứ nhất.

| Cặp: thứ nhất → thứ hai | Chỉ thứ nhất thành công | Chỉ thứ hai thành công | Cùng thành công | Cùng không thành công | Trung bình D |
| --- | ---: | ---: | ---: | ---: | ---: |
| TW → QV | 1 | 2 | 3 | 62 | +1/68 = +1,47 điểm % |
| TW → Capping | 1 | 3 | 3 | 61 | +2/68 = +2,94 điểm % |
| QV → Capping | 0 | 1 | 5 | 62 | +1/68 = +1,47 điểm % |

31 world tự từ chối có policy_success=False ở cả ba và không bị ghi thành failed attempt. Trên 37 common attempts, chênh lệch thành công QV−TW là +1/37, Capping−TW +2/37 và Capping−QV +1/37. PAIRED_COMPARISONS.json giữ cả hai mẫu số và các bảng theo family.

Không dùng khoảng tin cậy hai mẫu độc lập, không lấy chênh hai khoảng Wilson làm khoảng cho D. Pilot báo mô tả ghép cặp và số bất đồng; không phát biểu khác biệt có ý nghĩa hay xếp hạng phòng thủ từ vài world bất đồng. Nếu mở rộng, cần kế hoạch khoảng cho D hoặc bootstrap theo world/pair được chốt trước.

## VE riêng

20 world VE được sinh từ MANA và lịch khóa, có đơn vị và phân bố nguồn khác nhóm MAIN. Mỗi world có cặp không/có hành động dưới VE, nhưng không ghép kết quả 2/9 với 4/37 của TW ở nhóm khác. Không báo VE là tốt hơn hoặc kém hơn từ hai mẫu này.

## Phân biệt cơ chế và luật hành vi

OutcomePolicy chung giữ Yes>No không quorum. QV không là QV cổ điển phân bổ tín dụng; Capping là trần theo ví dễ bị chia; VE không chứng nhận chống hối lộ người đã khóa. Luật ra quyết định chưa có beliefs phụ thuộc cơ chế, chỉ phản ứng theo các profile đã khai báo.

Vì vậy các số pilot đo pipeline và tác động có điều kiện trong cùng world. Cỡ mẫu nhỏ, giả định về phân bố, quyền, kiểm soát ví và menu cố định đều có thể ảnh hưởng kết quả. Không suy từ số tấn công thành công hoặc Gini thấp thành cơ chế phòng thủ hiệu quả ngoài đời.
