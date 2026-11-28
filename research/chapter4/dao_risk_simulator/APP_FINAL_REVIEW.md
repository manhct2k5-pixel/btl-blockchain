# Kết luận bàn giao mục 4.5

1. **Công nghệ:** Python 3.12, Streamlit 1.64.0, pandas, numpy, Plotly; phù hợp mô hình Python cục bộ, một lệnh chạy, không viết lại tally ở frontend.
2. **Khởi động:** đã chạy thật tại http://127.0.0.1:8501, kiểm tra trình duyệt và AppTest.
3. **Khu vực:** Tổng quan, Dữ liệu DAO, Cấu hình & thực thi, So sánh cơ chế, Độ nhạy, Tái lập & xuất.
4. **Gọi model trực tiếp:** chạy một lượt, đối chứng TW/QV/CAP hoặc VE, batch giới hạn và lưới Type B.
5. **Chỉ khám phá/tính từ kết quả cũ:** explorer lịch sử/Baseline/phản thực tế 4.2; Type A tái trọng số vector 4.4 V2 và bootstrap cũ.
6. **Tham số:** template/family, seed/world, VP/phân bố, k1/2/4/8, budget, cap, thông tin/grant/block, lịch sự kiện, chi phí utility; VE MANA/amount/remaining. JSON hỗ trợ các trường đúng schema như beliefs/lịch khóa chi tiết.
7. **Đối chứng:** TW/QV/Capping cùng world nguồn, tách điểm/đơn vị và outcomes; batch dùng cặp world, không nhân mẫu theo cơ chế.
8. **VE:** nhóm MANA/lịch sử khóa riêng, không cho vào cùng đối chứng VP thiếu tương thích. Snapshot không đọc sự kiện tương lai.
9. **Thông tin SPLIT:** kiểm tra thực bằng validator4.4V2; không chỉ dùng nhãn informed. Grant là giả định ngoại sinh. General preallocation chưa triển khai, NOT_READY; BLOCKED cần rule cụ thể.
10. **Tái lập:** cùng request/seed cho cùng đầu ra mô hình; hash/fingerprint đi kèm. Không cam kết timing thực thi giống byte.
11. **Xuất/nhập:** JSON cấu hình, CSV world/tổng hợp, manifest, report Markdown, SVG; nạp lại JSON một world. Manifest giữ cả danh sách request batch/lưới nhưng chưa có nút nhập nguyên manifest.
12. **Kiểm thử:** 505/505 đạt, gồm 62 mới và 443 hồi quy, 5 demo đạt. Không skip/error/failure hay phạm vi thu thập 0 bài. 1.854 tệp cũ không đổi SHA-256.
13. **Chức năng chỉ giao diện:** không có nút thực thi giả. Các chức năng chưa khả dụng được ghi rõ: general preallocation, held-loan đầy đủ, giám sát thời gian thực/giao dịch/risk score không triển khai.
14. **Bản thảo:** CH4_4_5_REPORT_DRAFT.md phản ánh chức năng đã chạy, tách TypeA/TypeB, giữ giới hạn quyền/thực thi/dữ liệu.
15. **Sẵn sàng:** đủ điều kiện demo và đưa vào báo cáo như công cụ nghiên cứu Cấp A trong phạm vi đã công bố; không phải hệ thống dự báo xác suất tấn công thực tế.

Đầu ra ở duy nhất chapter4/dao_risk_simulator. Không thay các kết quả đã chốt Chương 3 và 4.1–4.4. Tham khảo README để chạy và APP_LIMITATIONS để diễn giải.
