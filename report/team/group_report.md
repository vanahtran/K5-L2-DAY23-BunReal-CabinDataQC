# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động CAB-B01

Nhóm BunReal · K5-L2. Người tổng hợp: Trần Anh Văn — 2A202603058. Ngày: 09/12/2026 (GMT+7). Guideline: Day21-DMS; Day22-OMS; TODO trong README Day23 và docs/ma-quy-tac.md.

## 1. Máy quét gì

| Phần | Phạm vi quét | Số cờ | Cờ mức cao |
| --- | --- | ---: | ---: |
| Hồ sơ | 354 dòng manifest; 56 phiếu; 110 người; 354 dòng chia tập; 13 kịch bản; 15 ô ma trận | 27 | 24 |
| DMS | 8 clip, 2.880 frame, 11 event, 143.695 dòng điểm mặt | 27 | 17 |
| OMS | 40 ảnh, 264 annotation (97 person, 150 seatbelt, 10 child_seat, 7 item), 1.632 dòng pose | 23 | 18 |
| Tổng | Hồ sơ và dữ liệu nhãn của CAB-B01 | 77 | 59 |

Số clip/frame ở phần DMS là dữ liệu nhãn/video thực có trong lô, khác với 300 tham chiếu file real trong manifest dùng để kiểm hồ sơ/phủ ma trận. Có 54 dòng source=synth. Đếm phủ bằng file real khác nhau, phụ kiện nối theo person_id.

Máy kiểm phiếu real (đúng người, đủ 6 tick, tự tick, chưa rút), synthetic trong test, rò rỉ người train/test, ô phủ; event/frame hai chiều, thời lượng, chồng event, giá trị nhãn, EAR riêng từng mắt/clip, cấu trúc landmark; thuộc tính OMS, mask dây và pose. Có thêm MAR/kịch bản, hình học Bài 3 và OMS nâng cao. Checker danh tính cơ bản vẫn có giới hạn regex; nhóm chưa tuyên bố kiểm hết các dạng định danh.

Bằng chứng: [report cuối](../../ket-qua/report_CAB-B01.csv). Lô luyện đạt precision bắt buộc 83,9%, recall 100% (26/26), điểm script luyện 40/40; điểm cộng có precision 38,5%, recall 100% (5/5). [Kết quả grader](../../ket-qua/cham_CAB-L01.txt). Không suy ra điểm CAB-B01 từ điểm luyện.

## 2. Đã kiểm gì và cách chọn mẫu

- Đã đối chiếu 57 cờ trong [issue list](../../ket-qua/issue_list.csv): 7 hồ sơ, 27 DMS, 23 OMS. Bao gồm đủ 18/18 cờ OMS mức cao, kể cả hai cờ vai/hông cùng ann160. [Bảng truy vết OMS cao](../../ket-qua/kiem-thu/doi_chieu_OMS_cao.json).
- DMS/OMS: mở 42 ảnh/frame bằng chứng trong gói bàn giao (24 frame DMS, 18 ảnh OMS) và đối chiếu CSV/COCO/pose; xem bổ sung frame gốc ở ba thời điểm cho cab_1003, cab_1004, cab_1008. [Ảnh ghép frame gốc bổ sung](../../ket-qua/issue/kiem_cheo_frame_goc.png). Đây là kiểm ảnh/frame chọn mẫu, không phải xem hết 8 video hay mọi frame trong từng đoạn. Hồ sơ: nối manifest, phiếu và chia tập qua khóa file/consent_id/person_id.
- Kết luận kiểm chéo trong phiên tích hợp được đối chiếu ảnh/bảng bằng công cụ. Ngày09/12/2026, Minh thông báo cả ba thành viên đã xem issue/bằng chứng và rà báo cáo cá nhân. [Ghi nhận xác nhận của nhóm](xac_nhan_ra_soat.json) giữ rõ người thông báo và phạm vi xác nhận. Người xử lý là người phụ trách thực hiện việc sửa tiếp theo.
- Trong mẫu: 52 cờ phản ánh vấn đề cần sửa, 5 cờ hợp lệ. Tỷ lệ cờ có vấn đề trên mẫu = 52/57 ≈ 91,2%; đây là ước lượng theo mẫu có chủ đích, không phải precision toàn lô và không phải 52 lỗi độc lập. Ví dụ event đảo gây hai cờ, pose đảo gây hai cờ, seat sai gây cả cờ trùng ghế/thiếu mask.
- Cờ hợp lệ: I-065, I-068, I-071, I-073 là ghế trẻ em trống; I-077 là hình học mặt do ngẩng đầu với camera táp-lô. Giữ nguyên các trường hợp này.
- Mẫu ngoài cờ: mở ảnh OMS 1, 4, 5, đều không có cờ OMS trong report. Kiểm sơ bộ box, ghế, dây, pose thấy 0 lỗi hiển nhiên trên 3 ảnh. [Ảnh đối chứng](../../ket-qua/issue/ngoai_co/). Mẫu nhỏ, không ngẫu nhiên; 0/3 không chứng minh tỷ lệ lọt bằng 0 và không đủ ước lượng lỗi lọt toàn lô.

Các ca phân biệt nơi cần sửa:

| Issue | Nhận định sau đối chiếu | Cách xử lý |
| --- | --- | --- |
| I-042 | cab_1003 frame162 mắt thật mở, EAR trái thấp do landmark | Sửa điểm mắt trái, giữ eye=open; không đổi cả clip theo EAR |
| I-037 / I-043 | cab_1004 frame100 mắt thật nhắm nhưng eye=open | Sửa nhãn frame sau soát biên, đối chiếu event hiện có |
| I-006 / I-064 | Hai người lớn ở ghế khác nhau, ann18 sai seat | Sửa S5→S4 cho ann18, giữ cả hai box |
| I-052 / I-072 | Ảnh38 hông ở S3, nhãn seat=S4, đã có diagonal S3 | Sửa seat trước; không thêm mask S4 |
| I-051 / I-069 | Ảnh33 thân bị che, không thấy căn cứ fastened | Đề xuất belt=unknown; không vẽ dây suy đoán |
| I-070 | Ảnh36 ghế trẻ em có trẻ nhưng thiếu person | Bổ sung nhãn trẻ; khác với ghế trống hợp lệ |

## 3. Rủi ro và phần có thể bỏ lọt

- Script không đảm bảo bắt box lỏng, nhãn thiếu hẳn, phân loại tuổi sai hoặc landmark đặt sai nhưng vẫn đúng cấu trúc. Hồ sơ cũng không chứng minh tính xác thực của phiếu ngoài các trường được cung cấp.
- EAR/MAR phụ thuộc điểm và baseline; kính, nói chuyện, tư thế và điểm sai có thể tạo cờ. Quy tắc danh tính dùng regex chưa bao phủ mọi định dạng và có thể báo nhầm ghi chú GPS tắt.
- Quy tắc nâng cao thiên về gợi ý: point nhảy có thể do chuyển động/tư thế; child_seat trống không mặc nhiên thiếu trẻ. Precision điểm cộng trên lô luyện thấp, nên bắt buộc kiểm hình ảnh trước khi sửa.
- Một nguyên nhân có thể phát sinh nhiều cờ. Tỷ lệ trong mẫu tính theo cờ; không dùng số cờ làm số lỗi gốc hay tỷ lệ chất lượng toàn lô.
- Chỉ kiểm 7/27 cờ hồ sơ trong issue list, chưa xác nhận riêng toàn bộ các file liên quan cùng phiếu. Cần rà hết dữ liệu liên quan phiếu rút/sai trước khi phát hành.

## 4. Quyết định lô: Hold

Giữ lô CAB-B01, chưa phát hành. Có lỗi hồ sơ và nhãn cần xử lý, chưa có bằng chứng sửa xong/tái QC.

- I-HS-001: clip real thiếu phiếu; I-HS-002: phiếu C021 đã rút; I-HS-003: C045 do nhân viên tick; I-HS-004: phiếu sai người; I-HS-005: C026 thiếu tick. Tạm giữ dữ liệu liên quan, xử lý đồng ý/rút đúng quy trình, không chỉ sửa ô để hết cờ.
- I-HS-006: synthetic trong test; I-HS-007: P002 ở cả train/test. Phân chia lại theo người và giữ synthetic ngoài test, rồi kiểm rò rỉ lại.
- Ba ô phủ thiếu: khau_trang×dem_ir 7/10; khau_trang×nang_gat 0/10; khau_trang×ham 8/10. Lập kế hoạch bổ sung lần lượt 3, 10, 2 clip real nếu mục tiêu giữ nguyên.
- Xử lý event, nhãn frame, landmark, mask và pose theo issue; ưu tiên các cờ cao. Sửa đúng nguyên nhân trước khi chạy lại để tránh sửa dây do seat sai hoặc đổi nhãn eye do landmark sai.
- Điều kiện xem xét Release: hoàn tất xử lý hồ sơ/phiếu, chia tập và yêu cầu phủ; sửa nhãn đã xác nhận; tái chạy checker; kiểm lại mọi OMS cao và mẫu không bị cờ; ghi bằng chứng đóng issue và quyết định mới của người phụ trách.

Giữ nguyên dữ liệu đầu vào của bài lab. Các hành động trên là đề xuất cho tình huống QC; không sửa bộ CAB-B01 chuẩn để làm đẹp kết quả. Việc hoàn thành bài nộp không đồng nghĩa lô dữ liệu được Release.
