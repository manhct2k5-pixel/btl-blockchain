# Mô tả ODD của mô hình QC1

## Overview

Mục đích: kiểm tra lợi ích/đình trệ/chia ví của QC1 trong mô hình giả định sau khi M0 chưa đạt kiểm định. Thực thể là 86 chủ, mỗi chủ có nguồn VP cố định và ngân sách; chủ lớn nhất có 1/2/4/8/16 ví, các chủ còn lại một ví. Đề xuất có ngưỡng chuẩn hóa 0.39594279 trên tổng nguồn bằng 1, snapshot trước lúc bỏ phiếu. MAIN có 24 kỳ; trạng thái ngân sách và outcome kỳ trước truyền sang kỳ sau, không gọi các seed độc lập là tương tác nhiều vòng.

Lịch: thiết lập nguồn/chủ và aliases trước snapshot đầu; trả phí alias một lần; sinh quality normal=.8 hoặc harmful=.2 luân phiên; chủ quan sát quality/cơ chế/nguồn/budget/outcome kỳ trước; quyết định utility và xác suất tham gia; chốt phiếu đồng thời; bộ đánh giá tính outcome/counterfactual; trừ phí từ owner budget; công bố outcome cho kỳ sau. Không di chuyển VP sau snapshot. Không tái phân bổ VP ủy quyền lịch sử; nguồn synthetic này chỉ là VP có thể phân bổ trước snapshot theo giả định.

## Design Concepts

Tập trung VP là can thiệp: whale nắm .15/.4/.7, phần còn lại Dirichlet(2). Đây không phải phân bố chủ sở hữu đã hiệu chỉnh. Whale chỉ có động cơ thông qua harmful; normal không gán mọi whale là attacker. Tương tác gián tiếp qua kiểm phiếu và phản hồi outcome; không có mạng xã hội, thương lượng, hối lộ, mua token hay giao dịch blockchain.

Thích nghi xác suất p_i=clip(.7 + reaction×(1−effective_fraction_i)+learning×(.5−previous_pass),.01,.99); reaction=.15, learning=.1. effective_fraction_i=min(VP_i,αT)/VP_i; whale dùng min(W,kαT)/W. Xác suất tăng khi đóng góp bị cắt là giả định huy động; biến reaction=0/.3 khảo sát độ nhạy. learning chỉ dùng kết quả đã công bố, không dùng tương lai.

Ngẫu nhiên dùng các stream hash độc lập resources, preferences, participation, utility; stream không chứa α hoặc k nên ghép cặp cùng seed. Khi hành vi thay đổi, path có thể tách sau outcome khác; đây là phản hồi mô hình, không mất ghép cặp nguồn ngẫu nhiên. Phân tích dùng seed làm đơn vị độc lập; 24 kỳ trong seed không là 24 seed.

## Details

Ngân sách 100 utility/chủ; phí tham gia .05/kỳ; phí alias .1 mỗi ví thêm; alias chia cùng nguồn/utility/chọn phiếu, không có draw tham gia độc lập, không tạo ngân sách mới. Các khoản phí không hoàn lại; k=16 mất 1.5 utility trước kỳ đầu. Ngân sách hiện khá rộng, chưa làm ràng buộc binding trong MAIN; không được diễn giải chi phí Sybil thực tế. Chính sách chất lượng và chi phí là giả định công bố, không ước lượng từ nhãn lịch sử.

Đầu vào hiệu chỉnh chỉ là hai thước đo quy mô từ tập trước 2024, không đủ nhận diện hàm hành vi hay tổng eligible population. Mẫu holdout được giữ nguyên sau khi kiểm định thất bại. Cấu hình đầy đủ trong configs/FITTED_PARAMETERS.json; mã core.py và test chỉ ra các bất biến. Mô hình rút gọn chưa mô phỏng tách biệt LAND/MANA/NAME và điều kiện chuyển từng tài sản; đây là giới hạn ngoại suy Sybil.


Các số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.
