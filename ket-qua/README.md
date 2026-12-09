# Bộ nộp Lab23 · BunReal

Phiên bản tích hợp TODO-1…7 ngày 09/12/2026; lô CAB-B01 quyết định **Hold**.

| Tệp | Vai trò |
| --- | --- |
| report_CAB-B01.csv | 77 cờ do script tích hợp tái tạo |
| issue_list.csv | 57 cờ đã kiểm chéo, gồm toàn bộ 18 OMS mức cao |
| issue/ | 42 ảnh bàn giao, 3 ảnh OMS ngoài cờ và ảnh ghép frame gốc kiểm chéo |
| prompt_ai.md | Quy tắc AI OMS, 5 ca sai/5 ca đúng và đối chứng EAR |
| report_CAB-L01.csv; cham_CAB-L01.txt | Luyện: precision bắt buộc 83,9%, recall 100%, 40/40 |
| kiem-thu/ | 20 test đạt, bộ 5 sai/5 đúng, truy vết OMS cao, môi trường đã kiểm |
| ../report/team/group_report.md | Ô 4 và quyết định Hold |
| ../report/team/<MSSV>_<HoTen>.md | Ba báo cáo cá nhân đã điền thông tin |
| ../report/team/tu_cham_<MSSV>.csv | Ba CSV Ô5 theo mẫu, điểm đề xuất và việc trước Day24 |

Các tệp issue_Minh_DMS.csv, issue_Vu_OMS.csv, minh_vu/ và kiem_tra_Minh_Vu.html giữ nguyên bản bàn giao để truy vết; trạng thái chờ xác nhận trong đó thuộc bản trước tích hợp. **Dùng issue_list.csv và group_report.md làm kết quả cuối**, không ghép lặp CSV nguồn. hoso/ cũng là snapshot trước tích hợp, không phải report cuối.

Chạy tại gốc repo:

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python src/kiem_cabin.py luyen/CAB-L01 --out ket-qua/report_CAB-L01.csv
.venv/bin/python src/cham_report.py ket-qua/report_CAB-L01.csv luyen/dap_an_CAB-L01.csv
.venv/bin/python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
.venv/bin/python src/soat_bai_nop.py
```

Không có đáp án CAB-B01; không tuyên bố điểm chấm chính thức. Theo yêu cầu mới của Coach, Ô 5 nộp trên repo theo [SUBMISSION.md](../SUBMISSION.md). CSV: [Văn](../report/team/tu_cham_2A202603058.csv), [Minh](../report/team/tu_cham_2A202603129.csv), [Vũ](../report/team/tu_cham_2A202603173.csv). Không đưa bản nháp trong `local/` lên repo. Mức tự chấm là đề xuất dựa trên sản phẩm và bằng chứng đúng từng người, cần rà theo năng lực thực tế.
