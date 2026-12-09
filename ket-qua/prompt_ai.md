# Quy tắc OMS nhờ AI viết · Day23

Phần phụ trách: Vũ — TODO-6/7; chủ đề thử chính: pose_thieu_scope (TODO-7).

## Prompt đặc tả4 phần

1. **Dữ liệu vào:** oms/instances_default.json, annotation category=person, id/image_id; oms/pose_points.csv nối person_ann_id, point1–17, x/y, occluded/outside, scope. Visible khi có x/y và occluded=outside=0. Mốc đầu là1–5; pose nhóm theo person_ann_id.
2. **Quy tắc:** theo TODO-7 Day23 và cabin_chuan.py, person có pose với dưới6 điểm Visible nhưng vẫn còn mốc đầu có tọa độ, outside=0 phải dùng UNCERTAIN_SCOPE. Có đúng6 Visible thì không gắn cờ thiếu scope theo quy tắc này. Mốc đầu còn nhưng Occluded vẫn là mốc còn trong ảnh. Person thiếu hẳn skeleton phải báo thieu_pose riêng. Không kiểm cổ tay trái/phải để tránh cờ khoanh tay.
3. **Đầu ra:** phan=oms, doi_tuong=image_id, vi_tri=ann=<person_id>, quy_tac=pose_thieu_scope, muc=cao, bai=Bài4, chi_tiet chứa số Visible và lý do cần scope. Trả boolean từ helper pose_can_uncertain, gọi trong todo7_bai4_pose.
4. **Ràng buộc:** helper dưới15 dòng, dùng thư viện chuẩn và hằng số guideline; không đọc ảnh/video, không nhận ảnh mặt. Không dùng đáp án CAB-B01. Tạo5 trường hợp sai và5 đúng, chạy qua todo7_bai4_pose để kiểm cả vị trí và mã cờ, không chỉ kiểm helper.

## 5 ca sai và5 ca đúng

| Ca | Điều kiện | Số cờ kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| S1 |5 Visible, còn mốc đầu, scope trống |1 |1 PASS |
| S2 |4 Visible, scope FULL_BODY |1 |1 PASS |
| S3 |1 Visible là mốc đầu, scope trống |1 |1 PASS |
| S4 |5 Visible, scope UNCERTAIN_SCOPE không đồng nhất giữa các điểm |1 |1 PASS |
| S5 | Mốc đầu5 còn tọa độ, tổng5 Visible, scope trống |1 |1 PASS |
| D1 | Đúng6 Visible, scope trống |0 |0 PASS |
| D2 | Đủ17 Visible |0 |0 PASS |
| D3 |5 Visible và UNCERTAIN_SCOPE đầy đủ |0 |0 PASS |
| D4 |5 Visible nhưng toàn bộ mốc đầu Outside |0 |0 PASS |
| D5 | Mốc đầu Occluded, ít Visible, UNCERTAIN_SCOPE đúng |0 |0 PASS |

Kết quả: bộ SAI5/5 cờ; bộ ĐÚNG0/5 cờ. Test bổ sung person thiếu pose chỉ tạo thieu_pose, không tạo pose_thieu_scope. Các ca là dữ liệu tổng hợp độc lập, không lấy từ đáp án chấm.

Lệnh: `.venv/bin/python -m unittest discover -s tests -v` (macOS/Linux); Windows dùng `.venv/Scripts/python.exe`.
Code: tests/test_vu_oms.py; helper: src/kiem_cabin.py::pose_can_uncertain; [kết quả CSV](kiem-thu/oms_ai_5_sai_5_dung.csv).

## Điều chỉnh và giới hạn

Tách helper để kiểm biên5/6 Visible, mốc đầu1–5 thay vì chỉ mũi, scope không đồng nhất, mốc đầu Occluded và thiếu hẳn skeleton. Giữ nguyên loại cờ và vị trí annotation. Quy tắc chỉ phát hiện yêu cầu scope; không quyết định thay người kiểm về độ chính xác tọa độ hay điểm Visible được gán đúng hay chưa.

CAB-B01 có cờ I-056 (ảnh28, ann194,5 Visible còn mốc đầu thiếu scope), đã có ảnh và dữ liệu pose để xác nhận. Đã kiểm chéo bằng công cụ trong phiên tích hợp: ann194 có5 Visible, còn mốc đầu và scope trống; kết luận loi_that, cần UNCERTAIN_SCOPE. CAB-L01 của phiên bản tích hợp cuối đạt precision bắt buộc83,9%, recall100%,40/40 phần script. Không coi kết quả lô luyện là điểm CAB-B01.

## Đối chứng bổ sung: EAR của DMS

Bộ10 ca EAR ở tests/test_minh_ear.py và [ai_5_sai_5_dung.csv](kiem-thu/ai_5_sai_5_dung.csv):5 đoạn sai→5 cờ;5 đúng→0 cờ. Các biên gồm4/5 frame, bằng45% baseline, baseline kính thấp, nhãn closed, thiếu điểm và frame gián đoạn. Đây là kiểm thử bổ sung cho TODO-4.

## Chạy lại sau tích hợp

Ngày09/12/2026:20/20 unittest đạt. Hai bộ5 sai/5 đúng được chạy lại trên code tích hợp; kết quả vẫn5/5 cờ cho bộ sai,0/5 cờ cho bộ đúng. Minh đã thông báo cả ba thành viên xem issue/bằng chứng và rà báo cáo cá nhân; xem [ghi nhận rà soát](../report/team/xac_nhan_ra_soat.json).
