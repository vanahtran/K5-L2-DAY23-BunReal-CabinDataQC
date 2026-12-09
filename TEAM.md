# Nhóm BunReal · K5-L2 · Day 23

- Lớp: K5-L2.
- Fork public: https://github.com/vanahtran/K5-L2-DAY23-BunReal-CabinDataQC (đã xác nhận public qua GitHub API ngày 09/12/2026).
- Ngày hoàn thiện: 09/12/2026, GMT+7.

| MSSV | Họ và tên | Phần việc | Người kiểm chéo theo phân công |
| --- | --- | --- | --- |
| 2A202603058 | Trần Anh Văn | TODO-1/2 hồ sơ, setup, tích hợp, tổng hợp Ô 4 và soát bộ nộp | Đinh Hữu Minh |
| 2A202603129 | Đinh Hữu Minh | TODO-3/4/5 DMS; EAR, sự kiện, landmark và bộ kiểm chứng | Tạ Xuân Anh Vũ |
| 2A202603173 | Tạ Xuân Anh Vũ | TODO-6/7 OMS; mask, pose, prompt AI và bộ kiểm chứng | Trần Anh Văn |

## Kết quả bàn giao

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp | Trần Anh Văn | src/kiem_cabin.py; requirements-viewer.txt; tests/test_hoso.py |
| DMS | Đinh Hữu Minh | TODO-3/4/5; tests/test_minh_ear.py; 27 cờ DMS trong issue_list.csv |
| OMS và quy tắc AI | Tạ Xuân Anh Vũ | TODO-6/7; tests/test_vu_oms.py; prompt_ai.md; 23 cờ OMS, đủ 18 OMS cao |
| Hồ sơ | Trần Anh Văn | TODO-1/2; 7 cờ hồ sơ đã đối chiếu bảng gốc |
| Ô 4 và quyết định lô | Trần Anh Văn tổng hợp | report/team/group_report.md: Hold; 77 cờ máy, 57 cờ kiểm chéo |
| Báo cáo cá nhân | Cả ba | Ba báo cáo đặt tên theo MSSV trong report/team/ |
| Ô 5 — Đinh Hữu Minh | Đinh Hữu Minh | [report/team/tu_cham_2A202603129.csv](report/team/tu_cham_2A202603129.csv), nộp trên repo theo yêu cầu mới của Coach |
| Ô 5 — Trần Anh Văn | Trần Anh Văn | [report/team/tu_cham_2A202603058.csv](report/team/tu_cham_2A202603058.csv), đủ sáu nhóm kỹ năng và việc trước Day24 |
| Ô 5 — Tạ Xuân Anh Vũ | Tạ Xuân Anh Vũ | [report/team/tu_cham_2A202603173.csv](report/team/tu_cham_2A202603173.csv), đủ sáu nhóm kỹ năng và việc trước Day24 |

## Kiểm chứng phiên bản tích hợp

- Đã hoàn thành cả TODO-1…7; có thêm ba nhóm quy tắc nâng cao DMS/OMS từ gói bàn giao.
- 20/20 test đạt. Lô luyện: precision bắt buộc 83,9%, recall 100% (26/26), điểm script luyện 40/40. Đây không phải điểm CAB-B01.
- Report CAB-B01 tái tạo được: 27 hồ sơ + 27 DMS + 23 OMS = 77 cờ; 18 cờ OMS mức cao.
- Issue list cuối: 57 dòng, 52 cờ có vấn đề cần sửa, 5 cờ hợp lệ. Nhiều cờ cùng nguyên nhân, không phải 52 lỗi độc lập.
- Ngày09/12/2026, Minh thông báo cả ba đã xem issue/bằng chứng và rà báo cáo cá nhân. [Ghi nhận xác nhận](report/team/xac_nhan_ra_soat.json) nêu rõ phạm vi và người thông báo, không coi là chữ ký điện tử riêng của từng thành viên.
- Dữ liệu đầu vào lo/ và luyen/ giữ nguyên; các việc sửa dữ liệu trong issue list là đề xuất, chưa thực hiện trên bộ lab.
- Theo yêu cầu mới của Coach, Ô 5 của cả ba thành viên đã có CSV trên repo, mỗi file đủ sáu mức đề xuất, minh chứng đúng thành viên và việc trước Day24. Từng người rà lại mức đề xuất theo năng lực thực tế; hạn nộp theo Coach công bố.

Xem [Ô 4](report/team/group_report.md), [danh mục bộ nộp](ket-qua/README.md), [kiểm tra trước nộp](docs/kiem-tra-truoc-nop.md) và [hướng dẫn tích hợp](docs/tich-hop-ho-so.md).
