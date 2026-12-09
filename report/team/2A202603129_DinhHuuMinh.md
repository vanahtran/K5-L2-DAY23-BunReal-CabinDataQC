# Báo cáo cá nhân · Day23

- MSSV: 2A202603129
- Họ và tên: Đinh Hữu Minh
- Nhóm: BunReal · K5-L2
- Ngày: 09/12/2026 (GMT+7)

## Phần việc và bằng chứng

TODO-3/4/5: đối chiếu sự kiện/frame, EAR theo từng mắt/clip, cấu trúc landmark 50 điểm. Có thêm quy tắc MAR/kịch bản và hình học điểm.

Bằng chứng: tests/test_minh_ear.py; ket-qua/issue_Minh_DMS.csv; 27 cờ DMS trong ket-qua/issue_list.csv.

Triển khai các quy tắc đối chiếu sự kiện–frame, EAR theo clip và kiểm tra cấu trúc landmark. Mở các frame bị gắn cờ, đối chiếu nhãn với hình ảnh và ghi kết luận vào issue list.. Ngày09/12/2026, Minh xác nhận cả ba đã xem issue/bằng chứng và rà báo cáo cá nhân; xem [ghi nhận rà soát](xac_nhan_ra_soat.json). Danh sách cuối là [issue_list.csv](../../ket-qua/issue_list.csv), thay thế trạng thái chờ xác nhận của CSV nguồn.

## Kết quả kiểm chứng chung

20/20 test đạt; bộ EAR 5 ca sai→5 cờ, 5 ca đúng→0 cờ; bộ OMS 5 ca sai→5 cờ, 5 ca đúng→0 cờ. Lô luyện của script tích hợp đạt precision bắt buộc 83,9%, recall 100% (26/26), tương đương 40/40 phần script luyện. CAB-B01 có 77 cờ; đây không phải 77 lỗi độc lập và chưa có điểm chấm chính thức.

## Điều rút ra

I-042: EAR mắt trái thấp do landmark bị ép dẹt qua kính, trong khi frame gốc 162 mắt mở. Cần sửa điểm, giữ nhãn open. I-077 là tư thế ngẩng đầu hợp lệ, không sửa điểm chỉ để đạt thứ tự dọc.

Cờ máy là câu hỏi. Cần đối chiếu ảnh/frame và bảng liên quan trước khi sửa, tìm nguyên nhân chung để không xử lý trùng. Không sửa dữ liệu chuẩn của bài lab để làm đẹp điểm.

## Việc trước Day24

Rà lại phần việc và kết luận với bằng chứng, xử lý các lỗi được giao trong quy trình thực tế và tái QC. Với bài lab, giữ đầu vào nguyên trạng. Nhóm quyết định Hold theo [Ô 4](group_report.md); hoàn tất bài nộp không đồng nghĩa được Release dữ liệu.

Ô 5 được nộp trên repo theo yêu cầu mới của Coach: [CSV tự chấm của Minh](tu_cham_2A202603129.csv). Sáu mức 2/3 là đề xuất dựa trên sản phẩm và bằng chứng từ Day16–23; mỗi dòng có việc cụ thể cần củng cố trước Day24. Đây là mức tự chấm đề xuất, không phải điểm Coach chấm. Không nộp CSV Ô 5 qua LMS theo hướng dẫn mới.
