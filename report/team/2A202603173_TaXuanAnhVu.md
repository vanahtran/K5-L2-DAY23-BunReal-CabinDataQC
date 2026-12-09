# Báo cáo cá nhân · Day23

- MSSV: 2A202603173
- Họ và tên: Tạ Xuân Anh Vũ
- Nhóm: BunReal · K5-L2
- Ngày: 09/12/2026 (GMT+7)

## Phần việc và bằng chứng

TODO-6/7: mặt nạ dây an toàn và pose 17 điểm. Có thêm kiểm OMS nâng cao; chủ trì đặc tả AI về pose_thieu_scope.

Bằng chứng: tests/test_vu_oms.py; ket-qua/prompt_ai.md; ket-qua/kiem-thu/oms_ai_5_sai_5_dung.csv; 23 cờ OMS, đủ 18 cao.

Triển khai kiểm tra mặt nạ dây an toàn và pose. Rà toàn bộ cờ OMS mức cao trên ảnh, đối chiếu polygon, tọa độ và thuộc tính để xác định cách sửa. Ngày09/12/2026, Minh thông báo cả ba đã xem issue/bằng chứng và rà báo cáo cá nhân; xem [ghi nhận rà soát](xac_nhan_ra_soat.json). Danh sách cuối là [issue_list.csv](../../ket-qua/issue_list.csv), thay thế trạng thái chờ xác nhận của CSV nguồn.

## Kết quả kiểm chứng chung

20/20 test đạt; bộ EAR 5 ca sai→5 cờ, 5 ca đúng→0 cờ; bộ OMS 5 ca sai→5 cờ, 5 ca đúng→0 cờ. Lô luyện của script tích hợp đạt precision bắt buộc 83,9%, recall 100% (26/26), tương đương 40/40 phần script luyện. CAB-B01 có 77 cờ; đây không phải 77 lỗi độc lập và chưa có điểm chấm chính thức.

## Điều rút ra

I-052/I-072: ảnh38 hông ở S3 nhưng seat=S4, khiến máy báo thiếu mask S4. Sửa seat trước, không thêm mặt nạ sai. I-070 có trẻ thật trong ghế nhưng thiếu person; các ghế trống I-065/I-068/I-071/I-073 giữ nguyên.

Cờ máy là câu hỏi. Cần đối chiếu ảnh/frame và bảng liên quan trước khi sửa, tìm nguyên nhân chung để không xử lý trùng. Không sửa dữ liệu chuẩn của bài lab để làm đẹp điểm.

## Việc trước Day24

Rà lại phần việc và kết luận với bằng chứng, xử lý các lỗi được giao trong quy trình thực tế và tái QC. Với bài lab, giữ đầu vào nguyên trạng. Nhóm quyết định Hold theo [Ô 4](group_report.md); hoàn tất bài nộp không đồng nghĩa được Release dữ liệu.

Ô 5 nộp trên repo theo yêu cầu mới của Coach: [CSV tự chấm của Vũ](tu_cham_2A202603173.csv). Sáu mức 2/3 là đề xuất dựa trên sản phẩm và minh chứng của Vũ từ Day16–23, gồm báo cáo Day18/Day19 trên repo cá nhân; mỗi dòng có việc cần củng cố trước Day24. Từng mức cần được rà theo năng lực thực tế, không phải điểm Coach chấm.
