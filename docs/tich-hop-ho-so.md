# Bàn giao TODO-1/2 và setup · 09/12/2026

> Đã tích hợp xong gói Minh/Vũ. Nội dung bên dưới giữ mốc trước tích hợp để truy vết. Kết quả cuối: 20/20 test đạt; CAB-L01 precision bắt buộc 83,9%, recall 100%, 40/40 phần script luyện; CAB-B01 77 cờ, issue list 57 cờ có kết luận và đủ 18 OMS cao. Xem `ket-qua/README.md` và `report/team/group_report.md`. Chạy `python src/soat_bai_nop.py` để tái kiểm bộ nộp.

## Phần đã hoàn thành

- `todo1_hoso_phieu`: chỉ dữ liệu real cần phiếu; kiểm mã tồn tại, đúng người, đủ 6 tick, người tham gia tự tick và phiếu chưa rút. Cờ theo từng file, ghi mã phiếu và nguyên nhân.
- `todo2_hoso_chia_tap_ma_tran`: phát hiện synth/synthetic ở test, một người ở cả train/test, ô phủ dưới mục tiêu. Phụ kiện lấy qua person_id; chỉ đếm các file real khác nhau; xét cả ô không có clip.
- `main()` đã bỏ lời gọi checker thiếu phiếu cơ bản và xóa FLAGS của lần chạy trước. Các lời gọi TODO-3…7 đã có sẵn, giữ nguyên để nhận code hai anh.
- Không sửa dữ liệu đầu vào, grader, đáp án, TODO-3…7 hoặc các quy tắc nâng cao. Checker danh tính cơ bản vẫn báo nhầm ghi chú GPS tắt trên lô luyện; việc cải tiến quy tắc đó nằm ngoài TODO-1/2.

## Môi trường

Máy hiện tại đã tạo `.venv` với Python 3.12 và cài dependency, kèm OpenCV để đọc video. Python mặc định của máy là 3.9, nên dùng `.venv/bin/python` hoặc kích hoạt môi trường trước khi chạy. `.venv` được Git bỏ qua, không chuyển môi trường này sang máy khác.

Thiết lập lại trên macOS có Python 3.12:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements-viewer.txt
python -m pip check
```

Máy khác dùng Python >=3.10 và cách kích hoạt theo README. Nếu không có wheel phù hợp thì chọn phiên bản Python/gói phù hợp hoặc dùng FFmpeg theo README; không cần sửa dependency lõi chỉ để chạy checker hồ sơ.

## Kết quả hiện tại

- 16/16 test đạt: 8 test nền và 8 test hồ sơ mới, có kiểm tra tích hợp main, không lặp cờ khi gọi main hai lần.
- Cả ba lệnh demo EAR, DMS và OMS trong README đã chạy thành công, sinh `xem_cab_9002_ear.png`, `xem_cab_9002_f85.png`, `xem_oms_9.png` tại gốc repo (được Git bỏ qua). Đây là kiểm tra công cụ xem, không phải xác nhận cờ thay cho hai anh.
- CAB-L01 toàn script: 25 cờ, 16 lỗi khớp riêng biệt, 8 cờ trùng theo grader, 1 cờ nhầm; precision bắt buộc 94,1%, recall 61,5% (16/26), điểm luyện 25/40.
- Riêng TODO-1/2: bắt đủ 9/9 lỗi luyện, không cờ nhầm. Các cờ nhiều file cùng phiếu được grader ghi nhận là trùng, không phải lỗi bổ sung.
- CAB-B01: report tạm 32 cờ, gồm 27 hồ sơ, 2 DMS, 3 OMS. Chưa có đáp án nên không kết luận precision/recall của lô này.
- `ket-qua/hoso/report_CAB-L01.csv`, `cham_CAB-L01.txt` và `report_CAB-B01_tam.csv` là bằng chứng của phiên bản chỉ mới hoàn thành TODO-1/2, không thay thế report nộp cuối.
- `ket-qua/issue_list_hoso.csv`: 7 cờ đã đối chiếu trực tiếp các bảng hồ sơ CAB-B01, đủ tên bảng/khóa/cột. Chưa sửa dữ liệu đầu vào hay thực hiện hành động xử lý đề xuất.

## Khi hai anh bàn giao code

1. Nhận đúng các hàm TODO-3/4/5 của anh Minh và TODO-6/7 của anh Vũ cùng helper cần thiết. Giữ phần TODO-1/2 và thay đổi main của lần này; ghép import nếu cần. Không chép đè toàn bộ script bằng phiên bản cũ của thành viên khác.
2. Chạy lại từ gốc repo:

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
.venv/bin/python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
.venv/bin/python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
```

3. Mục tiêu luyện: recall >=80%, precision >=70% cho phần bắt buộc. Kiểm lại mọi issue theo report mới; đủ toàn bộ cờ OMS mức cao và ít nhất 20 cờ đã xác nhận.
4. Ghép issue hồ sơ với `issue_list_minh.csv` và `issue_list_vu.csv` thành `ket-qua/issue_list.csv`, giữ một header, không giữ ví dụ. Không coi nhiều issue cùng nguyên nhân là nhiều lỗi độc lập khi mô tả số lỗi.
5. Tổng hợp Ô 4 từ report cuối và kiểm tay thực tế; hoàn tất prompt AI, MSSV/họ tên, báo cáo cá nhân và Ô 5 riêng trước nộp.

Việc tích hợp cuối, Ô 4 và quyết định toàn lô còn phụ thuộc code và bằng chứng của hai anh. Chưa commit hoặc push trong lần làm này.
