"""Ca độc lập cho quy tắc EAR do AI viết và các ngoại lệ dễ nhầm."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc


def ear_case(base=.30, low=.10, length=5, label="open", start=20, missing=False):
    frames = [{"frame": str(f), "eye": "open"} for f in range(20)]
    values = {f: base for f in range(20)}
    for f in range(start, start+length):
        frames.append({"frame": str(f), "eye": label})
        values[f] = None if missing else low
    return frames, values


EAR_CASES = [
    ("S1_5_frame", dict(), [(20,24)]),
    ("S2_kinh_baseline_thap", dict(base=.12, low=.04), [(20,24)]),
    ("S3_18_frame", dict(length=18), [(20,37)]),
    ("S4_sat_duoi_45pct", dict(low=.13499), [(20,24)]),
    ("S5_frame_khong_bat_dau_0", dict(start=100), [(100,104)]),
    ("D1_chi_4_frame", dict(length=4), []),
    ("D2_dung_45pct", dict(low=.135), []),
    ("D3_nhan_closed", dict(label="closed"), []),
    ("D4_ca_clip_kinh_EAR_thap", dict(base=.10, low=.10), []),
    ("D5_thieu_diem", dict(missing=True), []),
]


class StudentRulesTest(unittest.TestCase):
    def test_ear_five_wrong_five_correct(self):
        for name, args, expected in EAR_CASES:
            with self.subTest(case=name):
                _, segments = qc.doan_ear_thap(*ear_case(**args))
                self.assertEqual(segments, expected)

    def test_missing_frame_breaks_ear_run(self):
        frames, values = ear_case(length=6)
        frames = [r for r in frames if r["frame"] != "22"]
        self.assertEqual(qc.doan_ear_thap(frames, values)[1], [])




if __name__ == "__main__":
    unittest.main()
