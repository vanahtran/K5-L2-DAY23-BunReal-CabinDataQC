# Nộp bài nhóm · Day 23

Khi Coach mở repo gốc, một thành viên tạo fork **public** từ repo Student và mời các bạn trong nhóm cộng tác. Đặt tên theo mẫu `K5-<Level>-DAY23-<TenNhom>-CabinDataQC`, ví dụ `K5-L3-DAY23-N03-CabinDataQC`. Thay Level bằng lớp Coach công bố, rồi mỗi người clone URL HTTPS của fork.

## Hồ sơ trên fork

| Đường dẫn | Yêu cầu |
| --- | --- |
| `TEAM.md` | Tên nhóm, lớp, MSSV và phần việc của từng thành viên |
| `src/kiem_cabin.py`, `src/cabin_chuan.py` | Script đã hoàn thành và mô-đun chạy kèm. Đặt mô-đun nhóm viết thêm trong `src/` |
| `ket-qua/report_CAB-B01.csv` | Report do đúng phiên bản script trên fork sinh ra |
| `ket-qua/issue_list.csv`, `ket-qua/issue/` | Ít nhất 20 cờ đã xác nhận, gồm toàn bộ cờ OMS mức `cao` do script của nhóm tạo. Chọn thêm mẫu ở các phần còn lại. Chỉ thêm thư mục ảnh cắt khi có ảnh đính kèm |
| `ket-qua/prompt_ai.md` | Prompt, 5 ca sai, 5 ca đúng và kết quả thử |
| `report/team/group_report.md` | Ô 4, gồm dữ liệu máy quét, phần kiểm tay, rủi ro và quyết định lô |
| `report/team/<MSSV>_<HoTen>.md` | Báo cáo cá nhân của từng thành viên |
| `report/team/tu_cham_<MSSV>.csv` | Ô 5 của cả ba thành viên, sáu dòng theo mẫu; nộp trên repo theo cập nhật của Coach |

Dùng mã ảnh hoặc clip/frame cho DMS và OMS. Với hồ sơ, dùng khóa dòng như tên file, mã phiếu, mã người hoặc ô ma trận, kèm tên cột làm bằng chứng. Trong `issue_list.csv`, ghi đường dẫn ảnh tương đối từ gốc repo hoặc tọa độ. Nhiều dòng manifest chỉ có metadata, dùng tên bảng và khóa dòng để kiểm các cờ đó.

## Chạy lại và nộp

Từ thư mục gốc của fork với Python đã cài dependency, chạy:

```sh
python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
git status --short
```

Soát danh sách tệp, commit và push bài lên fork public để Coach truy cập theo yêu cầu nộp trên repo đã cập nhật cho nhóm. Giữ nguyên dữ liệu đầu vào của bài. Coach chạy lại script ở commit đã nhận trên bản CAB-B01 chuẩn từ repo phát hành. Điểm script lấy từ report tái tạo. Coach dùng CSV trong fork để ghi nhận chênh lệch và đối chiếu danh sách issue với các cờ của report tái tạo.

## Nộp Ô 5 trên repo — cập nhật 09/12/2026

Theo yêu cầu mới của Coach do nhóm cung cấp, CSV Ô 5 được commit và push lên repo, không nộp qua LMS. Giữ schema của `mau/tu_cham.csv`, điền đủ sáu nhóm kỹ năng với điểm 1–3, bằng chứng và việc cụ thể trước Day24; lưu tại `report/team/tu_cham_<MSSV>.csv` và dẫn liên kết từ báo cáo cá nhân.

Ba file: [Văn](report/team/tu_cham_2A202603058.csv), [Minh](report/team/tu_cham_2A202603129.csv), [Vũ](report/team/tu_cham_2A202603173.csv). `.gitignore` mở ngoại lệ đúng ba file này; `local/` và các bản nháp cá nhân khác tiếp tục được bỏ qua. Hướng dẫn nộp Ô 5 riêng qua LMS trước đây được thay bằng mục này. Mức đề xuất được ghi rõ trong từng báo cáo cá nhân, từng người rà lại theo năng lực thực tế.

## Hạn nộp

Áp dụng cùng hạn cho fork và tệp Ô 5. Nộp trước buổi Day24 và trước hạn Coach công bố. Nếu lớp chưa công bố mốc riêng, áp dụng hạn của chương trình theo GMT+7. Ca sáng trước23:59 ngày lab, ca chiều/tối trước11:59 ngày hôm sau. Nếu hai mốc khác nhau, hoàn tất theo mốc đến trước.
