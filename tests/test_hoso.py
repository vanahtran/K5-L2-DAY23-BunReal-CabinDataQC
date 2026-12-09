"""Kiểm chứng độc lập quy tắc hồ sơ; không dùng đáp án lô chấm."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc


class HoSoTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(file="a.mp4", person_id="P1", source="real",
                        consent_id="C1", light="ngay")
        self.phieu = dict(person_id="P1", muc_dich="1", du_lieu="1", thoi_han="1",
                          rut_lai="1", lien_he="1", don_vi="1",
                          nguoi_tick="nguoi_tham_gia", trang_thai="hieu_luc")
        self.lo = {"manifest": [self.row], "phieu": {"C1": self.phieu},
                   "nguoi": {"P1": {"phu_kien": "kinh"}}, "chia_tap": {"a.mp4": "train"},
                   "muc_tieu": {"hang": ["kinh"], "cot": ["ngay"], "muc_tieu_moi_o": 1}}

    def flags(self, fn, lo=None):
        with patch.object(qc, "FLAGS", []):
            fn(self.lo if lo is None else lo)
            return list(qc.FLAGS)

    def test_valid_consent_and_synthetic_need_no_flag(self):
        self.assertEqual(self.flags(qc.todo1_hoso_phieu), [])
        for source in ("synth", "synthetic"):
            with self.subTest(source=source):
                self.row.update(source=source, consent_id="")
                self.assertEqual(self.flags(qc.todo1_hoso_phieu), [])

    def test_missing_unknown_and_wrong_person_have_distinct_rules(self):
        for cid, pid, rule in (("", "P1", "thieu_phieu"),
                               ("C404", "P1", "phieu_khong_ton_tai"),
                               ("C1", "P2", "phieu_sai_nguoi")):
            with self.subTest(rule=rule):
                self.row.update(consent_id=cid, person_id=pid)
                flags = self.flags(qc.todo1_hoso_phieu)
                self.assertEqual([f["quy_tac"] for f in flags], [rule])
                self.assertEqual((flags[0]["doi_tuong"], flags[0]["vi_tri"]),
                                 ("a.mp4", "consent_id"))

    def test_each_tick_and_voluntary_and_withdrawal_are_checked(self):
        cases = [(k, "0") for k in ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")]
        cases += [("nguoi_tick", "nhan_vien"), ("trang_thai", "da_rut"), ("lien_he", "")]
        for key, value in cases:
            with self.subTest(key=key, value=value):
                lo = copy.deepcopy(self.lo)
                lo["phieu"]["C1"][key] = value
                flags = self.flags(qc.todo1_hoso_phieu, lo)
                self.assertEqual([f["quy_tac"] for f in flags], ["phieu_khong_hop_le"])
                self.assertIn(key, flags[0]["chi_tiet"])

    def test_multiple_invalid_fields_are_one_flag_per_file(self):
        self.phieu.update(muc_dich="0", trang_thai="da_rut")
        self.assertEqual(len(self.flags(qc.todo1_hoso_phieu)), 1)
        self.lo["manifest"].append({**self.row, "file": "b.mp4"})
        self.assertEqual({f["doi_tuong"] for f in self.flags(qc.todo1_hoso_phieu)},
                         {"a.mp4", "b.mp4"})

    def test_synthetic_test_and_leakage_are_not_the_same_rule(self):
        self.lo["manifest"] += [{**self.row, "file": "b.mp4"},
                                 {**self.row, "file": "s.png", "source": "synth", "person_id": ""}]
        self.lo["chia_tap"].update({"b.mp4": "test", "s.png": "test"})
        flags = self.flags(qc.todo2_hoso_chia_tap_ma_tran)
        self.assertEqual({(f["quy_tac"], f["doi_tuong"], f["vi_tri"]) for f in flags},
                         {("ro_ri_nguoi", "P1", "split"), ("synth_trong_test", "s.png", "split")})

    def test_train_val_is_not_train_test_leakage(self):
        self.lo["manifest"].append({**self.row, "file": "b.mp4"})
        self.lo["chia_tap"]["b.mp4"] = "val"
        self.assertEqual(self.flags(qc.todo2_hoso_chia_tap_ma_tran), [])

    def test_matrix_counts_distinct_real_clips_at_threshold_and_empty_cells(self):
        self.lo["muc_tieu"]["cot"].append("ham")
        self.lo["muc_tieu"]["muc_tieu_moi_o"] = 2
        self.lo["manifest"] += [dict(self.row), {**self.row, "file": "s.png", "source": "synth"}]
        flags = self.flags(qc.todo2_hoso_chia_tap_ma_tran)
        self.assertEqual({f["vi_tri"] for f in flags}, {"kinh|ngay", "kinh|ham"})
        self.assertTrue(any("1 clip thật" in f["chi_tiet"] for f in flags))
        self.assertTrue(any("0 clip thật" in f["chi_tiet"] for f in flags))
        self.lo["manifest"].append({**self.row, "file": "b.mp4"})
        self.assertEqual([f["vi_tri"] for f in self.flags(qc.todo2_hoso_chia_tap_ma_tran)], ["kinh|ham"])

    def test_main_uses_new_consent_checker_and_can_be_called_twice(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "report.csv")
            args = ["kiem_cabin.py", "fixture", "--out", out]
            lo = {**self.lo, "events": {}, "anh": {}, "ten_lop": {}, "frames": {},
                  "diem": {}, "coco": {"images": []}, "pose": {}, "vung_ghe": {}, "kich_ban": {}}
            with patch.object(qc, "nap_lo", return_value=lo), patch.object(sys, "argv", args), \
                 patch.object(qc, "hoso_danh_tinh_co_ban"), \
                 patch.object(qc, "hoso_thieu_phieu_co_ban", side_effect=AssertionError("checker cũ")), \
                 patch("builtins.print"), patch.object(qc, "FLAGS", []):
                self.row["consent_id"] = ""
                qc.main()
                first = Path(out).read_text()
                qc.main()
                self.assertEqual(Path(out).read_text(), first)
                self.assertEqual(len(qc.FLAGS), 1)


if __name__ == "__main__":
    unittest.main()
