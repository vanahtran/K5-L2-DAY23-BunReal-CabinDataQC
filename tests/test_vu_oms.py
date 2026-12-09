"""5 ca sai và 5 ca đúng cho quy tắc AI thuộc phần OMS TODO-7."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import kiem_cabin as qc


def scope_case(visible_count=5, scope='', one_blank=False, last_head=False,
               no_head=False, empty=False, occluded_head=False):
    if empty:
        return {}
    pose = {p: dict(x=str(100+p), y='100', occluded='0', outside='1', scope=scope) for p in range(1,18)}
    order = ([5,6,7,12,13] if last_head else list(range(1,18)))
    if no_head:
        order = list(range(6,18))
    for p in order[:visible_count]:
        pose[p]['outside'] = '0'
    if one_blank:
        pose[17]['scope'] = ''
    if occluded_head:
        pose[1].update(outside='0', occluded='1')
    return pose


OMS_CASES = [
    ('S1_5_visible_thieu_scope', dict(), 1),
    ('S2_4_visible_scope_sai', dict(visible_count=4, scope='FULL_BODY'), 1),
    ('S3_1_visible', dict(visible_count=1), 1),
    ('S4_scope_khong_dong_nhat', dict(scope='UNCERTAIN_SCOPE', one_blank=True), 1),
    ('S5_moc_dau_5_con_toa_do', dict(last_head=True), 1),
    ('D1_dung_6_visible', dict(visible_count=6), 0),
    ('D2_17_visible', dict(visible_count=17), 0),
    ('D3_5_visible_scope_dung', dict(scope='UNCERTAIN_SCOPE'), 0),
    ('D4_khong_con_moc_dau', dict(visible_count=5, no_head=True), 0),
    ('D5_head_occluded_scope_dung', dict(visible_count=0, occluded_head=True, scope='UNCERTAIN_SCOPE'), 0),
]


def run_case(args):
    pose = scope_case(**args)
    lot = {'ten_lop': {1:'person'}, 'anh': {1:[{'id':1,'category_id':1}]}, 'pose': {1:pose}}
    with patch.object(qc, 'FLAGS', []):
        qc.todo7_bai4_pose(lot)
        return [r for r in qc.FLAGS if r['quy_tac'] == 'pose_thieu_scope']


class OmsAiTest(unittest.TestCase):
    def test_five_wrong_five_correct_through_checker(self):
        for name, args, expected in OMS_CASES:
            with self.subTest(case=name):
                flags = run_case(args)
                self.assertEqual(len(flags), expected)
                if flags:
                    self.assertEqual((flags[0]['phan'], flags[0]['doi_tuong'], flags[0]['vi_tri']), ('oms','1','ann=1'))

    def test_missing_skeleton_is_separate_rule(self):
        lot = {'ten_lop': {1:'person'}, 'anh': {1:[{'id':1,'category_id':1}]}, 'pose': {}}
        with patch.object(qc, 'FLAGS', []):
            qc.todo7_bai4_pose(lot)
            self.assertEqual([r['quy_tac'] for r in qc.FLAGS], ['thieu_pose'])


if __name__ == '__main__':
    unittest.main()
