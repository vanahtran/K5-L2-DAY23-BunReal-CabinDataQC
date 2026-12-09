# Báo cáo cá nhân · Day23

- MSSV: 2A202603058
- Họ và tên: Trần Anh Văn
- Nhóm: BunReal · K5-L2
- Ngày: 09/12/2026 (GMT+7)

## Phần việc và bằng chứng

TODO-1/2: kiểm phiếu real, chia tập và ma trận phủ; setup Python 3.12, tích hợp code/bằng chứng, tổng hợp Ô 4 và kiểm bộ nộp.

Bằng chứng: tests/test_hoso.py; ket-qua/issue_list_hoso.csv; ket-qua/report_CAB-B01.csv; report/team/group_report.md.

Các kết luận kiểm ảnh/bảng trong bản cuối được kiểm chéo bằng công cụ trong phiên tích hợp. Ngày09/12/2026, Minh thông báo cả ba đã xem issue/bằng chứng và rà báo cáo cá nhân; xem [ghi nhận rà soát](xac_nhan_ra_soat.json). Danh sách cuối là [issue_list.csv](../../ket-qua/issue_list.csv), thay thế trạng thái chờ xác nhận của CSV nguồn.

## Kết quả kiểm chứng chung

20/20 test đạt; bộ EAR 5 ca sai→5 cờ, 5 ca đúng→0 cờ; bộ OMS 5 ca sai→5 cờ, 5 ca đúng→0 cờ. Lô luyện của script tích hợp đạt precision bắt buộc 83,9%, recall 100% (26/26), tương đương 40/40 phần script luyện. CAB-B01 có 77 cờ; đây không phải 77 lỗi độc lập và chưa có điểm chấm chính thức.

## Điều rút ra

I-HS-002: phiếu C021 đã rút thì các clip dùng phiếu đó phải được giữ và xử lý theo quy trình. Synthetic không cần phiếu nhưng không được nằm test; người thật không được rò giữa train và test.

Cờ máy là câu hỏi. Cần đối chiếu ảnh/frame và bảng liên quan trước khi sửa, tìm nguyên nhân chung để không xử lý trùng. Không sửa dữ liệu chuẩn của bài lab để làm đẹp điểm.

## Việc trước Day24

Rà lại phần việc và kết luận với bằng chứng, xử lý các lỗi được giao trong quy trình thực tế và tái QC. Với bài lab, giữ đầu vào nguyên trạng. Nhóm quyết định Hold theo [Ô 4](group_report.md); hoàn tất bài nộp không đồng nghĩa được Release dữ liệu.

Ô 5 nộp trên repo theo yêu cầu mới của Coach: [CSV tự chấm của Văn](tu_cham_2A202603058.csv). Sáu mức 2/3 là đề xuất dựa trên sản phẩm và minh chứng của Văn từ Day16–23, gồm báo cáo Day18/Day19 trên repo cá nhân; mỗi dòng có việc cần củng cố trước Day24. Từng mức cần được rà theo năng lực thực tế, không phải điểm Coach chấm.
