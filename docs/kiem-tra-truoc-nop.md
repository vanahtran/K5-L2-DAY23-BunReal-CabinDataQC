# Kiểm tra trước nộp Lab23

Nhóm BunReal, K5-L2. Ngày09/12/2026, GMT+7. Phạm vi: hồ sơ nhóm, code, kết quả, bằng chứng và ba CSV Ô5 theo yêu cầu nộp trên repo.

## Kết luận

Bộ nộp đủ tệp bắt buộc và đạt kiểm tra kỹ thuật. Minh đã thông báo cả ba xem issue/bằng chứng và rà báo cáo cá nhân; [ghi nhận xác nhận](../report/team/xac_nhan_ra_soat.json) nêu đúng phạm vi và người thông báo. CSV tự chấm có điểm đề xuất2/3 cho cả sáu nhóm kỹ năng của từng người, kèm minh chứng đúng thành viên và việc cụ thể trước Day24. Các điểm này không phải điểm Coach chấm.

Hoàn tất bài nộp không đồng nghĩa lô dữ liệu được Release. Quyết định QC vẫn là **Hold**, có nguyên nhân và kế hoạch xử lý trong Ô4. Điểm script40/40 là kết quả lô luyện; CAB-B01 không có đáp án công khai để suy ra điểm chính thức.

## Đối chiếu yêu cầu

| Yêu cầu | Kết quả kiểm | Bằng chứng |
| --- | --- | --- |
| Fork public, tên nhóm/lớp,3 thành viên/MSSV và phân công | Đủ | [TEAM](../TEAM.md) |
| Hoàn thành TODO-1 đến7, bỏ checker thiếu phiếu cơ bản | Đủ, có kiểm AST và test tích hợp | [Checker](../src/kiem_cabin.py), [bộ soát](../src/soat_bai_nop.py) |
| Lô luyện precision≥70%, recall≥80% |83,9% và100%,26/26 lỗi bắt buộc,40/40 điểm script luyện | [Grader chạy lại](../ket-qua/kiem-thu/cham_luyen_rasoat.txt) |
| Report CAB-B01 khớp code nộp |77 cờ:27 hồ sơ,27 DMS,23 OMS | [Report](../ket-qua/report_CAB-B01.csv), [kiểm tra tái tạo](../ket-qua/kiem-thu/soat_bai_nop.json) |
| Ít nhất20 issue, đủ toàn bộ OMS cao |57 dòng:7 hồ sơ,27 DMS,23 OMS; đủ18/18 OMS cao;52 cờ có vấn đề và5 hợp lệ | [Issue list cuối](../ket-qua/issue_list.csv) |
| Bằng chứng, vị trí, guideline, người xử lý và việc cần làm | Đủ trường; ảnh tham chiếu đọc được; liên kết nội bộ tồn tại | [Bằng chứng](../ket-qua/issue/), [audit đầy đủ](../ket-qua/kiem-thu/kiem_tra_nop_cuoi.json) |
| Ô4, chọn mẫu, rủi ro, quyết định lô | Đủ; mẫu ngoài cờ3 ảnh, giới hạn mẫu nhỏ và cờ chung nguyên nhân đã nêu | [Ô4](../report/team/group_report.md) |
| Prompt AI4 phần,5 sai/5 đúng và kết quả thử | Bộ OMS và bộ EAR đều5 sai→5 cờ,5 đúng→0 cờ, đối chiếu trực tiếp với code | [Prompt](../ket-qua/prompt_ai.md), [CSV OMS](../ket-qua/kiem-thu/oms_ai_5_sai_5_dung.csv), [CSV EAR](../ket-qua/kiem-thu/ai_5_sai_5_dung.csv) |
| Báo cáo cá nhân của3 thành viên | Đủ đúng MSSV/họ tên/phần việc và điều rút ra | [Văn](../report/team/2A202603058_TranAnhVan.md), [Minh](../report/team/2A202603129_DinhHuuMinh.md), [Vũ](../report/team/2A202603173_TaXuanAnhVu.md) |
| CSV Ô5 của3 người trên repo | Đủ3 file, mỗi file6 dòng/5 cột, điểm trong1–3, không còn ô trống | [Văn](../report/team/tu_cham_2A202603058.csv), [Minh](../report/team/tu_cham_2A202603129.csv), [Vũ](../report/team/tu_cham_2A202603173.csv) |
| Dependency, viewer và test | Cài sạch Windows Python3.11, pip check PASS,20 unittest PASS;3 lệnh demo sinh PNG đọc được | [Test](../ket-qua/kiem-thu/unittest_final.txt), [pip check](../ket-qua/kiem-thu/pip_check_final.txt), [audit](../ket-qua/kiem-thu/kiem_tra_nop_cuoi.json) |
| Giữ nguyên đầu vào và grader khóa học | Không đổi so commit phát hành5a1bdee | [Bộ soát](../src/soat_bai_nop.py) |

## Phần bổ sung trong lần rà này

- Bổ sung CSV Ô5 của Văn và Vũ, nối từ TEAM/báo cáo cá nhân và mở đúng ngoại lệ Git cho ba file được nộp. Minh giữ CSV đã có.
- Bổ sung minh chứng Day18/Day19 từ repo cá nhân đúng người; Day16,20,21–22 và23 có tài liệu/đóng góp tương ứng. Không lấy kết quả Minh làm thành kết quả Văn/Vũ.
- Đồng bộ hướng dẫn nộp repo, loại bỏ chỉ dẫn nộp CSV qua LMS cũ ở báo cáo Văn/Vũ.
- Sửa dòng chú thích trong requirements-viewer.txt để pip đọc được trong terminal Windows mặc định. Dependency lõi giữ nguyên.
- Tăng bộ soát để bắt buộc đủ cả ba CSV và so đầu vào/grader với commit phát hành, không chỉ với HEAD hiện tại. Thêm lệnh tái kiểm toàn bộ và ghi nhận xác nhận của nhóm.

## Phạm vi và giới hạn

- Điểm cộng danh tính nâng cao còn để tùy chọn; ba nhóm nâng cao DMS/OMS/vị trí đã triển khai. Đây không phải thiếu TODO bắt buộc.
- Precision quy tắc nâng cao trên lô luyện38,5%; cần xem ảnh/bảng khi xử lý cờ. Không cam kết điểm100/100 hay không còn lỗi.
- Các file trong ket-qua/hoso/, ket-qua/minh_vu/ và CSV nguồn DMS/OMS là snapshot trước tích hợp. Bản có hiệu lực là report_CAB-B01.csv, issue_list.csv và group_report.md; không ghép lặp snapshot vào bản cuối.
- Xác nhận của nhóm được Minh thông báo, không phải chữ ký điện tử được thu riêng từ ba tài khoản. Các việc sửa dữ liệu trong issue list là kế hoạch xử lý, chưa sửa đầu vào chuẩn của bài.

## Chạy lại

Tại gốc repo, sau khi cài requirements-viewer.txt vào venv:

```powershell
# Windows PowerShell
$env:PYTHONUTF8='1'
./.venv/Scripts/python.exe src/kiem_tra_nop_cuoi.py
```

macOS/Linux dùng `.venv/bin/python src/kiem_tra_nop_cuoi.py`. Lệnh kiểm lại dependency,20 test, report luyện/chấm, tất cả CSV Ô5, quota issue, ảnh,3 demo,20 ca AI và liên kết Markdown; kết quả lưu tại ket-qua/kiem-thu/kiem_tra_nop_cuoi.json.
