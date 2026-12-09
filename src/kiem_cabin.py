"""kiem_cabin.py — script QC lô cabin, Day 23 · GĐ2 (bản học viên).

Chạy:   python src/kiem_cabin.py lo/CAB-B01 --out report.csv
Chấm thử trên lô luyện:  python src/kiem_cabin.py luyen/CAB-L01 --out r.csv
                         python src/cham_report.py r.csv luyen/dap_an_CAB-L01.csv

Mỗi dòng report là MỘT CÂU HỎI cho người kiểm, chưa phải kết luận (Day 21).
Cột report: phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet
  phan      : hoso | dms | oms
  doi_tuong : hoso -> tên file / consent_id / person_id / "ma_tran"
              dms  -> mã clip        oms -> image_id
  vi_tri    : dms  -> "start-end" (frame, tính cả hai đầu), để trống nếu cấp clip
              oms  -> "ann=<id>[;<id>...]"
              hoso -> tên cột liên quan: file | ghi_chu | consent_id | split; ô ma trận: "<phu_kien>|<light>"
  muc       : cao | tb | thap

Đã có sẵn (lấy từ script trong video Day 21, 22, 23):
  hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban
Phần TODO-1 … TODO-7 là phần bắt buộc của Lab. Phần TUỲ CHỌN (+) có điểm cộng.
Được nhờ trợ lý AI viết code, nhưng: quy tắc lấy từ guideline, không để AI đoán;
chạy thử trên dòng sai cố ý và dòng đúng trước khi tin; không dán ảnh mặt vào AI.
"""
import argparse, csv, json, math, os, re, statistics
from collections import Counter, defaultdict

from cabin_chuan import (GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, EAR_DIEM, GHE,
                         THUOC_TINH_PERSON, CAP_POSE, MOC_DAU, NGUONG_POSE_VISIBLE,
                         doc_csv, ear_mat, mar, runs, doc_coco)

FLAGS = []

def visible(p):
    return p.get("x", "") != "" and p.get("y", "") != "" and p["occluded"] == p["outside"] == "0"

def pose_can_uncertain(pose):
    """TODO-7: ít Visible nhưng còn mốc đầu phải có UNCERTAIN_SCOPE."""
    n = sum(visible(p) for p in pose.values())
    head = any(p in pose and pose[p]["outside"] == "0" and pose[p]["x"] != "" for p in MOC_DAU)
    return n < NGUONG_POSE_VISIBLE and head and not all(p["scope"] == "UNCERTAIN_SCOPE" for p in pose.values())

def doan_ear_thap(frames, values):
    """Quy tắc AI: ngưỡng từng mắt, từng clip; trả baseline và đoạn cần hỏi."""
    opened = [int(r["frame"]) for r in frames if r["eye"] == "open"]
    baseline = [values[f] for f in opened if values.get(f) is not None]
    if not baseline:
        return None, []
    median = statistics.median(baseline)
    bad = [f for f in opened if values.get(f) is not None and values[f] < .45*median]
    return median, [(s, t) for s, t in gop_frame(bad) if t-s+1 >= 5]
def flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet):
    FLAGS.append(dict(phan=phan, doi_tuong=str(doi_tuong), vi_tri=vi_tri, quy_tac=quy_tac,
                      muc=muc, bai=bai, chi_tiet=chi_tiet))

def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap: out[-1][1] = f
        else: out.append([f, f])
    return out

# =====================================================================
# Nạp lô — đã viết sẵn, không cần sửa
# =====================================================================
def nap_lo(lo):
    L = {}
    hd, dd, od = (os.path.join(lo, x) for x in ("hoso", "dms", "oms"))
    L["manifest"] = doc_csv(os.path.join(hd, "manifest.csv"))
    L["nguoi"] = {r["person_id"]: r for r in doc_csv(os.path.join(hd, "nguoi_tham_gia.csv"))}
    L["phieu"] = {r["consent_id"]: r for r in doc_csv(os.path.join(hd, "phieu_dong_y.csv"))}
    L["chia_tap"] = {r["file"]: r["split"] for r in doc_csv(os.path.join(hd, "chia_tap.csv"))}
    L["kich_ban"] = {r["scenario"]: r for r in doc_csv(os.path.join(hd, "kich_ban.csv"))}
    L["muc_tieu"] = json.load(open(os.path.join(hd, "muc_tieu.json"), encoding="utf-8"))
    # DMS
    L["frames"] = defaultdict(list)                    # clip -> list dòng frames.csv (đã sắp theo frame)
    for r in doc_csv(os.path.join(dd, "frames.csv")):
        L["frames"][r["clip"]].append(r)
    for c in L["frames"]:
        L["frames"][c].sort(key=lambda r: int(r["frame"]))
    L["events"] = defaultdict(list)                    # clip -> list dòng events.csv
    for r in doc_csv(os.path.join(dd, "events.csv")):
        L["events"][r["clip"]].append(r)
    L["diem"] = defaultdict(list)                      # (clip, frame) -> list dòng face_points.csv
    with open(os.path.join(dd, "face_points.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            L["diem"][(r["clip"], int(r["frame"]))].append(r)
    # OMS
    L["coco"], L["ten_lop"] = doc_coco(os.path.join(od, "instances_default.json"))
    L["anh"] = defaultdict(list)                       # image_id -> list annotation
    for a in L["coco"]["annotations"]:
        L["anh"][a["image_id"]].append(a)
    L["pose"] = defaultdict(dict)                      # person_ann_id -> {point: dòng pose_points.csv}
    for r in doc_csv(os.path.join(od, "pose_points.csv")):
        L["pose"][int(r["person_ann_id"])][int(r["point"])] = r
    L["vung_ghe"] = json.load(open(os.path.join(od, "so_do_ghe.json"), encoding="utf-8"))["vung"]
    return L

def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có toạ độ và không Outside."""
    return {int(p["point_id"]): (float(p["x"]), float(p["y"]))
            for p in L["diem"][(clip, frame)] if p["x"] != "" and p["outside"] == "0"}

# =====================================================================
# ĐÃ CÓ SẴN — bản cơ bản theo video
# =====================================================================
def hoso_danh_tinh_co_ban(L):
    """Video Day 23 · chặng 2: check_danh_tinh.py. Chỉ bắt dạng Ho_Ten và chữ GPS."""
    bt = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+|GPS|gps")
    for r in L["manifest"]:
        if bt.search(r["file"] + " " + r["ghi_chu"]):
            flag("hoso", r["file"], "file+ghi_chu", "danh_tinh", "cao", "Ô 2", "DANH TINH")

def hoso_thieu_phieu_co_ban(L):
    """Video: ai chưa có mã phiếu thì in THIEU PHIEU. (Bản này còn ngây thơ — xem TODO-1.)"""
    for r in L["manifest"]:
        if not r["consent_id"]:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2", "THIEU PHIEU")

def dms_bang_su_kien(L):
    """Video Day 21 · chặng 5: check_events.py (đã sửa: nhắm mắt <= 15 frame là quá ngắn)."""
    for clip, evs in L["events"].items():
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                flag("dms", clip, f"{t}-{s}", "end_nho_hon_start", "cao", "DMS", f"dòng {e['row']}: end < start")
                continue
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                flag("dms", clip, f"{s}-{t}", "su_kien_qua_ngan", "cao", "DMS", f"dòng {e['row']}: {ten} {t-s+1} frame")

def oms_bai1_co_ban(L):
    """Video Day 22 (kiem_oms.py) + Day 23 (check_oms.py đã sửa: chỉ đếm person, trừ 1 người lớn + 1 trẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        ghe = defaultdict(list)
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            at = a.get("attributes", {})
            thieu = [k for k in ("seat", "age", "belt") if not at.get(k)]
            if thieu:
                flag("oms", img, f"ann={a['id']}", "thieu_thuoc_tinh", "cao", "Bài 1", "THIEU " + ",".join(thieu))
            if at.get("age") == "child" and at.get("seat") == "S1":
                flag("oms", img, f"ann={a['id']}", "tre_ghe_lai", "cao", "Bài 1", "TRE O GHE LAI")
            if at.get("seat"):
                ghe[at["seat"]].append(a)
        for s, ps in ghe.items():
            tuoi = [p.get("attributes", {}).get("age") or "chua_gan" for p in ps]
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == set(tuoi)):
                flag("oms", img, "ann=" + ";".join(str(p["id"]) for p in ps), "trung_ghe", "cao", "Bài 1", f"ghế {s}: {tuoi}")

# =====================================================================
# TODO — BẮT BUỘC
# =====================================================================
def todo1_hoso_phieu(L):
    """TODO-1 (Ô 2). Thay hoso_thieu_phieu_co_ban bằng kiểm phiếu thật sự:
    - chỉ clip source=real mới cần phiếu (synthetic không có người thật);
    - consent_id phải có trong phieu_dong_y.csv và đúng person_id của clip;
    - phiếu hợp lệ: đủ 6 ô tick (muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi),
      nguoi_tick = nguoi_tham_gia (tự nguyện), trang_thai khác da_rut.
    Gợi ý: báo theo từng file của manifest, doi_tuong = tên file.
    """
    cac_o = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")
    for r in L["manifest"]:
        if r["source"] != "real":
            continue
        cid = r["consent_id"]
        if not cid:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2",
                 "Dữ liệu real thiếu consent_id")
            continue
        p = L["phieu"].get(cid)
        if p is None:
            flag("hoso", r["file"], "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2",
                 f"Phiếu {cid} không có trong phieu_dong_y.csv")
            continue
        if p["person_id"] != r["person_id"]:
            flag("hoso", r["file"], "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                 f"Phiếu {cid}: person_id={p['person_id']}, manifest={r['person_id']}")
        ly_do = [f"{k} chưa tick" for k in cac_o if p.get(k) != "1"]
        if p.get("nguoi_tick") != "nguoi_tham_gia":
            ly_do.append(f"nguoi_tick={p.get('nguoi_tick', '')}, không phải người tham gia")
        if p.get("trang_thai") == "da_rut":
            ly_do.append("trang_thai=da_rut")
        if ly_do:
            flag("hoso", r["file"], "consent_id", "phieu_khong_hop_le", "cao", "Ô 2",
                 f"Phiếu {cid}: " + "; ".join(ly_do))

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3).
    a) chia_tap.csv: synthetic không được nằm ở test; một person_id không được có clip ở cả train và test
       (báo doi_tuong = person_id).
    b) Ma trận phủ: đếm clip THẬT theo (phu_kien của người, light). Phụ kiện lấy từ nguoi_tham_gia.csv
       qua person_id. Ô nào < muc_tieu.json["muc_tieu_moi_o"] -> flag("hoso", "ma_tran", "kinh|ham", "o_thieu", ...).
    """
    tap_nguoi = defaultdict(set)
    clip_theo_o = defaultdict(set)
    for r in L["manifest"]:
        split = L["chia_tap"].get(r["file"])
        if r["source"] in ("synth", "synthetic") and split == "test":
            flag("hoso", r["file"], "split", "synth_trong_test", "cao", "Ô 3",
                 "Dữ liệu synthetic nằm trong tập test")
        if r["person_id"] and split:
            tap_nguoi[r["person_id"]].add(split)
        if r["source"] == "real":
            nguoi = L["nguoi"].get(r["person_id"], {})
            clip_theo_o[(nguoi.get("phu_kien"), r["light"])].add(r["file"])
    for pid, cac_tap in sorted(tap_nguoi.items()):
        if {"train", "test"} <= cac_tap:
            flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3",
                 f"{pid} có clip ở cả train và test")
    mt = L["muc_tieu"]
    for phu_kien in mt["hang"]:
        for light in mt["cot"]:
            n = len(clip_theo_o[(phu_kien, light)])
            if n < mt["muc_tieu_moi_o"]:
                flag("hoso", "ma_tran", f"{phu_kien}|{light}", "o_thieu", "tb", "Ô 1",
                     f"{phu_kien} × {light}: {n} clip thật < mục tiêu {mt['muc_tieu_moi_o']}")

def todo3_dms_su_kien_vs_frame(L):
    """TODO-3 (DMS). Đối chiếu hai chiều giữa events.csv và nhãn từng frame:
    a) trong một sự kiện eyes_closed không được có frame eye=open; sự kiện yawn/phone phải có
       ít nhất một nửa số frame mouth=yawn / gaze=phone;
    b) đoạn eye=closed liên tục >= 16 frame, mouth=yawn >= 30, gaze=phone >= 30 mà không có
       sự kiện cùng loại phủ ít nhất một nửa -> thiếu sự kiện.
    Hàm runs() trong cabin_chuan trả về các đoạn liên tiếp.
    Sau giờ thực hành, bổ sung nhãn frame ngoài GIA_TRI và hai sự kiện cùng loại chồng nhau.
    Dùng các mã quy tắc trong bảng mã QC để report được chấm đúng loại lỗi.
    """
    mapping = {"eyes_closed": ("eye", "closed"), "yawn": ("mouth", "yawn"), "phone": ("gaze", "phone")}
    for clip, frames in L["frames"].items():
        events = [e for e in L["events"].get(clip, []) if int(e["start"]) <= int(e["end"])]
        for e in events:
            s, t, name = int(e["start"]), int(e["end"]), e["event"]
            if name not in mapping:
                continue
            rows = [r for r in frames if s <= int(r["frame"]) <= t]
            field, value = mapping[name]
            bad = (any(r["eye"] == "open" for r in rows) if name == "eyes_closed"
                   else sum(r[field] == value for r in rows) < (t-s+1)/2)
            if bad:
                flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS", f"dòng {e['row']}: {name} lệch nhãn frame")
        invalid = [int(r["frame"]) for r in frames if any(r[k] not in v for k, v in GIA_TRI.items())]
        for s, t in gop_frame(invalid):
            flag("dms", clip, f"{s}-{t}", "gia_tri_khong_hop_le", "cao", "DMS", "Nhãn frame ngoài tập GIA_TRI")
        for name, (field, value) in mapping.items():
            for s, t in gop_frame([int(r["frame"]) for r in frames if r[field] == value]):
                if t-s+1 < SO_FRAME_TOI_THIEU[name]:
                    continue
                covered = {f for e in events if e["event"] == name
                           for f in range(max(s, int(e["start"])), min(t, int(e["end"]))+1)}
                if len(covered) < (t-s+1)/2:
                    flag("dms", clip, f"{s}-{t}", "frame_thieu_su_kien", "cao", "DMS", f"{name}: event phủ {len(covered)}/{t-s+1} frame")
        for i, a in enumerate(events):
            for b in events[i+1:]:
                s, t = max(int(a["start"]), int(b["start"])), min(int(a["end"]), int(b["end"]))
                if a["event"] == b["event"] and s <= t:
                    flag("dms", clip, f"{s}-{t}", "chong_lan", "cao", "DMS", f"dòng {a['row']}/{b['row']}: {a['event']} chồng nhau")

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — NGƯỠNG THEO TỪNG CLIP.
    - EAR mỗi mắt: ear_mat(diem, "mattrai") / ear_mat(diem, "matphai") (6 trên 8 điểm, xem cabin_chuan).
    - Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open của chính clip đó.
    - Cờ đoạn >= 5 frame: eye=open mà EAR < 45% mức mở (mỗi mắt xét riêng).
    Đừng dùng một ngưỡng chung 0,2 cho mọi người: thử rồi xem clip đeo kính trong lô luyện.
    Mỗi cờ là câu hỏi: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)? -> mở video.
    """
    for clip, frames in L["frames"].items():
        suspicious = defaultdict(list)
        for eye in EAR_DIEM:
            values = {int(r["frame"]): ear_mat(diem_dung_duoc(L, clip, int(r["frame"])), eye) for r in frames}
            median, segments = doan_ear_thap(frames, values)
            for s, t in segments:
                suspicious[s, t].append(f"{eye}: baseline={median:.4f}, ngưỡng={.45*median:.4f}")
        for (s, t), details in sorted(suspicious.items()):
            flag("dms", clip, f"{s}-{t}", "ear_vs_nhan", "cao", "DMS × Bài 3", "; ".join(details) + "; mở video phân biệt nhãn/điểm sai")

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3, Facial Landmark 50). Với mỗi (clip, frame):
    - Point ID lặp trong group; skeleton thiếu hẳn (mọi điểm của skeleton không có dòng nào);
    - điểm vừa occluded=1 vừa outside=1;
    - trái/phải THEO ẢNH: trung bình x của mattrai (14–21) phải nhỏ hơn matphai (22–29);
      longmaytrai (0–4) nhỏ hơn longmayphai (5–9).
    Gộp các frame liền nhau bằng gop_frame() để báo theo đoạn.
    """
    found = defaultdict(list)
    for (clip, frame), points in L["diem"].items():
        groups = defaultdict(list)
        for p in points:
            groups[p["group"]].append(p)
        for group, pts in groups.items():
            if len({p["point_id"] for p in pts}) < len(pts):
                found[clip, "trung_point_id"].append(frame)
            if set(SKELETON) - {p["skeleton"] for p in pts}:
                found[clip, "thieu_skeleton"].append(frame)
            if any(p["occluded"] == p["outside"] == "1" for p in pts):
                found[clip, "occ_va_out"].append(frame)
            for left, right in (("mattrai", "matphai"), ("longmaytrai", "longmayphai")):
                xs = [[float(p["x"]) for p in pts if p["skeleton"] == side and p["x"] and p["outside"] == "0"] for side in (left, right)]
                if all(xs) and statistics.mean(xs[0]) >= statistics.mean(xs[1]):
                    found[clip, "dao_trai_phai"].append(frame)
    for (clip, rule), frames in sorted(found.items()):
        for s, t in gop_frame(frames):
            flag("dms", clip, f"{s}-{t}", rule, "cao", "Bài 3", "Kiểm cấu trúc 50 điểm theo group; trái/phải theo ảnh")

def todo6_bai2_mat_na(L):
    """TODO-6 (Bài 2, mặt nạ dây an toàn; category 'seatbelt', attributes part/seat).
    - person belt=fastened mà ghế đó không có mặt nạ part=diagonal;
    - cổ tay (pose 10, 11) Visible nằm trong mặt nạ dây chéo -> mặt nạ phủ tay (chỉ tô pixel nhìn thấy);
    - hai mặt nạ trùng nhau > 30% diện tích mặt nạ nhỏ hơn.
    Gợi ý: vẽ polygon ra ảnh nhị phân bằng PIL.ImageDraw.polygon rồi so pixel (numpy).
    """
    import numpy as np
    from PIL import Image, ImageDraw
    sizes = {im["id"]: (im["width"], im["height"]) for im in L["coco"]["images"]}
    for img, anns in L["anh"].items():
        people = [a for a in anns if L["ten_lop"][a["category_id"]] == "person"]
        belts = [a for a in anns if L["ten_lop"][a["category_id"]] == "seatbelt"]
        masks = {}
        for belt in belts:
            mask = Image.new("1", sizes[img], 0)
            draw = ImageDraw.Draw(mask)
            for poly in belt.get("segmentation", []):
                if len(poly) >= 6:
                    draw.polygon(list(zip(poly[::2], poly[1::2])), fill=1)
            masks[belt["id"]] = np.asarray(mask, dtype=bool)
        for person in people:
            at = person.get("attributes", {})
            diagonal = [b for b in belts if b.get("attributes", {}).get("part") == "diagonal" and b.get("attributes", {}).get("seat") == at.get("seat")]
            if at.get("belt") == "fastened" and not diagonal:
                flag("oms", img, f"ann={person['id']}", "thieu_mat_na", "cao", "Bài 2", f"seat={at.get('seat')}: fastened thiếu diagonal")
            for point, row in L["pose"].get(person["id"], {}).items():
                if point not in (10, 11) or not visible(row):
                    continue
                x, y = round(float(row["x"])), round(float(row["y"]))
                for b in belts:
                    m = masks[b["id"]]
                    if b.get("attributes", {}).get("part") == "diagonal" and 0 <= y < m.shape[0] and 0 <= x < m.shape[1] and m[y, x]:
                        flag("oms", img, f"ann={b['id']};{person['id']}", "mat_na_phu_tay", "cao", "Bài 2", f"cổ tay {point} Visible tại ({x},{y}) nằm trong diagonal; cần mở ảnh")
        for i, a in enumerate(belts):
            for b in belts[i+1:]:
                ma, mb = masks[a["id"]], masks[b["id"]]
                small = min(int(ma.sum()), int(mb.sum()))
                overlap = int(np.logical_and(ma, mb).sum())
                if small and overlap/small > .30:
                    flag("oms", img, f"ann={a['id']};{b['id']}", "mat_na_trung", "cao", "Bài 2", f"giao/nhỏ={overlap}/{small}={overlap/small:.1%}")

def todo7_bai4_pose(L):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ).
    - person không có skeleton nào;
    - điểm vừa occluded=1 vừa outside=1;
    - dưới 6 điểm Visible mà scope khác UNCERTAIN_SCOPE (khi còn mốc đầu 1–5);
    - L/R theo ảnh: x(7) < x(6) và x(13) < x(12). KHÔNG kiểm cổ tay: khoanh tay là hợp lệ.
    """
    for img, anns in L["anh"].items():
        for a in anns:
            if L["ten_lop"][a["category_id"]] != "person":
                continue
            pos = f"ann={a['id']}"
            pose = L["pose"].get(a["id"], {})
            if not pose:
                flag("oms", img, pos, "thieu_pose", "cao", "Bài 4", "Person không có skeleton pose")
                continue
            if any(p["occluded"] == p["outside"] == "1" for p in pose.values()):
                flag("oms", img, pos, "pose_occ_out", "cao", "Bài 4", "Có điểm vừa Occluded vừa Outside")
            n = sum(visible(p) for p in pose.values())
            if pose_can_uncertain(pose):
                flag("oms", img, pos, "pose_thieu_scope", "cao", "Bài 4", f"{n} Visible, còn mốc đầu nhưng thiếu UNCERTAIN_SCOPE")
            for right, left in ((6, 7), (12, 13)):
                if all(p in pose and visible(pose[p]) for p in (right, left)) and float(pose[left]["x"]) >= float(pose[right]["x"]):
                    flag("oms", img, pos, "pose_dao_lr", "cao", "Bài 4", f"x({left}) >= x({right}); không kiểm cổ tay khoanh")

# =====================================================================
# TUỲ CHỌN (+)
# =====================================================================
def tuychon_danh_tinh_nang_cao(L):
    """(+) Bắt cả 'tran.thi.binh_...' (họ phổ biến, chữ thường), toạ độ không có chữ GPS,
    biển số kiểu 30A-512.34. Và đừng cờ 'GPS tắt' — không có toạ độ thì không lộ vị trí."""
    pass

def tuychon_dms_mar_kich_ban(L):
    """(+) MAR (môi trong 42/46, 44/48) cao >= 10 frame mà mouth không phải yawn; số sự kiện
    theo kich_ban.csv (cột su_kien_ky_vong) khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống)."""
    manifest = {os.path.splitext(r["file"])[0]: r for r in L["manifest"]}
    for clip, frames in L["frames"].items():
        bad = []
        for r in frames:
            f = int(r["frame"])
            value = mar(diem_dung_duoc(L, clip, f))
            if value is not None and value > .60 and r["mouth"] != "yawn":
                bad.append(f)
        for s, t in gop_frame(bad):
            if t-s+1 >= 10:
                flag("dms", clip, f"{s}-{t}", "mar_vs_nhan", "tb", "DMS × Bài 3", "MAR > 0.60 liên tục ≥10 frame; ứng viên ngáp, phân biệt nói chuyện bằng video")
        scenario = L["kich_ban"].get(manifest.get(clip, {}).get("scenario"), {})
        expected = scenario.get("su_kien_ky_vong", "-")
        want = Counter({k: int(v) for k, v in (pair.split("=") for pair in expected.split(";") if "=" in pair)})
        actual = Counter(e["event"] for e in L["events"].get(clip, []))
        if actual != want:
            flag("dms", clip, "", "lech_kich_ban", "tb", "Ô 1 / DMS", f"kỳ vọng={dict(want)}, đã gán={dict(actual)}; kiểm lại kịch bản/quá trình thu")

def tuychon_oms_nang_cao(L):
    """(+) seat theo hông (trung điểm pose 12–13 nằm trong vùng ghế nào, so_do_ghe.json);
    belt=fastened mà hai vai không Visible; person nằm trong box child_seat nhưng khác seat;
    child_seat không có trẻ -> ứng viên 'ghế trống hay thiếu nhãn trẻ' (mức thấp, phải mở ảnh)."""
    def inside(x, y, box):
        return box[0] <= x <= box[2] and box[1] <= y <= box[3]
    for img, anns in L["anh"].items():
        people = [a for a in anns if L["ten_lop"][a["category_id"]] == "person"]
        seats = [a for a in anns if L["ten_lop"][a["category_id"]] == "child_seat"]
        for a in people:
            at, pose = a.get("attributes", {}), L["pose"].get(a["id"], {})
            if all(p in pose and visible(pose[p]) for p in (12, 13)):
                x, y = (sum(float(pose[p][axis]) for p in (12, 13))/2 for axis in ("x", "y"))
                regions = [s for s, box in L["vung_ghe"].items() if inside(x, y, box)]
                if len(regions) == 1 and at.get("seat") and at["seat"] != regions[0]:
                    flag("oms", img, f"ann={a['id']}", "seat_theo_hong", "cao", "Bài 1 / 4", f"hông ({x:.1f},{y:.1f}) trong {regions[0]}, nhãn seat={at['seat']}")
            diagonal = any(L["ten_lop"][b["category_id"]] == "seatbelt" and b.get("attributes", {}).get("part") == "diagonal" and b.get("attributes", {}).get("seat") == at.get("seat") for b in anns)
            if at.get("belt") == "fastened" and not all(p in pose and visible(pose[p]) for p in (6, 7)) and not diagonal:
                flag("oms", img, f"ann={a['id']}", "belt_khong_can_cu", "cao", "Bài 1 / 2", "Vai không đủ Visible và không có diagonal; cần kiểm căn cứ fastened")
        for seat in seats:
            x, y, w, h = seat["bbox"]
            children = [a for a in people if a.get("attributes", {}).get("age") == "child" and inside(a["bbox"][0]+a["bbox"][2]/2, a["bbox"][1]+a["bbox"][3]/2, [x,y,x+w,y+h])]
            for a in children:
                if a.get("attributes", {}).get("seat") != seat.get("attributes", {}).get("seat"):
                    flag("oms", img, f"ann={seat['id']};{a['id']}", "ghe_tre_lech", "cao", "Bài 1", "Trẻ trong child_seat nhưng khác seat")
            if not children:
                flag("oms", img, f"ann={seat['id']}", "ghe_tre_khong_tre", "thap", "Bài 1", "Ghế trẻ em không có box trẻ; ghế trống hoặc thiếu nhãn, không tự kết luận lỗi")

def tuychon_bai3_vi_tri(L):
    """(+) điểm ngoài hộp mặt; skeleton nhảy > 10% bề rộng mặt giữa hai frame;
    thứ tự dọc mắt < mũi < miệng (mức thấp: mặt ngửa với camera táp-lô là hợp lệ)."""
    found = defaultdict(list)
    for clip, frames in L["frames"].items():
        previous = {}
        previous_frame = None
        for row in frames:
            frame = int(row["frame"])
            points = diem_dung_duoc(L, clip, frame)
            x1, y1, x2, y2 = (float(row[k]) for k in ("face_x1", "face_y1", "face_x2", "face_y2"))
            if any(not (x1 <= x <= x2 and y1 <= y <= y2) for x, y in points.values()):
                found[clip, "diem_ngoai_hop"].append(frame)
            if previous_frame == frame-1 and any(math.dist(p, previous[i]) > .10*(x2-x1) for i, p in points.items() if i in previous):
                found[clip, "nhay_diem"].append(frame)
            ys = [[p[1] for i, p in points.items() if i in ids] for ids in (list(range(14,30)), list(range(10,14)), list(range(30,50)))]
            if all(ys) and not statistics.mean(ys[0]) < statistics.mean(ys[1]) < statistics.mean(ys[2]):
                found[clip, "thu_tu_doc"].append(frame)
            previous, previous_frame = points, frame
    for (clip, rule), frames in sorted(found.items()):
        for s, t in gop_frame(frames):
            flag("dms", clip, f"{s}-{t}", rule, "thap" if rule == "thu_tu_doc" else "tb", "Bài 3", "Ứng viên hình học; kiểm tư thế, hộp mặt và điểm trên video")

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    FLAGS.clear()
    L = nap_lo(a.lo)
    for fn in (hoso_danh_tinh_co_ban, dms_bang_su_kien, oms_bai1_co_ban,
               todo1_hoso_phieu, todo2_hoso_chia_tap_ma_tran, todo3_dms_su_kien_vs_frame, todo4_dms_ear,
               todo5_bai3_cau_truc, todo6_bai2_mat_na, todo7_bai4_pose,
               tuychon_danh_tinh_nang_cao, tuychon_dms_mar_kich_ban, tuychon_oms_nang_cao, tuychon_bai3_vi_tri):
        fn(L)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"])
        w.writeheader(); w.writerows(FLAGS)
    c = Counter((x["phan"], x["quy_tac"]) for x in FLAGS)
    print(f"{len(FLAGS)} cờ -> {a.out}")
    for (p, q), n in sorted(c.items()):
        print(f"  {p:5s} {q:22s} {n}")

if __name__ == "__main__":
    main()
