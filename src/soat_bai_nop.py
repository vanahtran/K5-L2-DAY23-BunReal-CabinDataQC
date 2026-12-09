"""Soát tính nhất quán bộ nộp; chạy từ gốc repo, không sửa dữ liệu đầu vào."""
import ast
import csv
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEMBERS = ('2A202603058', '2A202603129', '2A202603173')
RELEASE_BASE = '5a1bdeeed38d3699a0165cb55916ce466d57d208'
sys.path.insert(0, str(ROOT / 'src'))
import cham_report as grade


def read(path):
    with (ROOT / path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def key(row):
    return (row['phan'], row['doi_tuong'], row['vi_tri'],
            row.get('quy_tac', row.get('quy_tac_script')))


def validate_self_assessment(path):
    rows = read(path)
    template = read('mau/tu_cham.csv')
    require(len(rows) == len(template), f'{path}: thiếu/thừa nhóm kỹ năng')
    for row, source in zip(rows, template):
        require(set(row) == set(source), f'{path}: sai schema CSV')
        require((row['nhom_ky_nang'], row['buoi']) == (source['nhom_ky_nang'], source['buoi']),
                f'{path}: thay đổi nhóm kỹ năng/buổi')
        require(row['diem_1_den_3'] in {'1', '2', '3'}, f'{path}: điểm phải là 1–3')
        require(all(value and value.strip() for value in row.values()), f'{path}: còn ô trống')
    return [int(row['diem_1_den_3']) for row in rows]


def main():
    required = ['TEAM.md', 'ket-qua/report_CAB-B01.csv', 'ket-qua/issue_list.csv',
                'ket-qua/prompt_ai.md', 'report/team/group_report.md',
                'report/team/2A202603058_TranAnhVan.md',
                'report/team/2A202603129_DinhHuuMinh.md',
                'report/team/2A202603173_TaXuanAnhVu.md']
    required += [f'report/team/tu_cham_{mssv}.csv' for mssv in MEMBERS]
    for name in required:
        require((ROOT / name).is_file(), f'Thiếu {name}')
    functions = {n.name: n for n in ast.parse((ROOT / 'src/kiem_cabin.py').read_text(encoding='utf-8')).body
                 if isinstance(n, ast.FunctionDef)}
    for number in range(1, 8):
        fn = next(n for name, n in functions.items() if name.startswith(f'todo{number}_'))
        require(not any(isinstance(n, ast.Pass) for n in ast.walk(fn)), f'{fn.name} còn pass')
    report = grade.doc_bang(ROOT / 'ket-qua/report_CAB-B01.csv', grade.COT_REPORT)
    with tempfile.TemporaryDirectory() as tmp:
        generated = Path(tmp) / 'report.csv'
        subprocess.run([sys.executable, str(ROOT / 'src/kiem_cabin.py'),
                        str(ROOT / 'lo/CAB-B01'), '--out', str(generated)],
                       check=True, stdout=subprocess.DEVNULL)
        reproduced = grade.doc_bang(generated, grade.COT_REPORT)
        require(grade.doi_chieu_report(report, reproduced) == (0, 0),
                'Report CAB-B01 khác kết quả chạy lại script')
    issues = read('ket-qua/issue_list.csv')
    require(len(issues) >= 20, 'Chưa đủ 20 issue')
    require(len({r['ma_issue'] for r in issues}) == len(issues), 'Mã issue trùng')
    counts = Counter(map(key, report))
    owners = {'Trần Anh Văn', 'Đinh Hữu Minh', 'Tạ Xuân Anh Vũ'}
    for issue in issues:
        # Cờ cấp clip được để trống vi_tri theo schema của lab.
        require(all(value for field, value in issue.items() if field not in {'vi_tri', 'ghi_chu'}),
                f'{issue["ma_issue"]} thiếu trường')
        require(key(issue) in counts, f'{issue["ma_issue"]} không khớp report')
        require(issue['quyet_dinh'] in {'loi_that', 'hop_le'},
                f'{issue["ma_issue"]} chưa kết luận')
        require(issue['nguoi_xu_ly'] in owners, f'{issue["ma_issue"]} sai người xử lý')
        if issue['phan'] != 'hoso':
            require((ROOT / issue['anh_cat_hoac_toa_do']).is_file(),
                    f'{issue["ma_issue"]} thiếu ảnh bằng chứng')
    high = [r for r in report if r['phan'] == 'oms' and r['muc'] == 'cao']
    require(Counter(map(key, high)) <= Counter(map(key, issues)), 'Thiếu cờ OMS cao')
    # Kiểm cả số lần xuất hiện để không bỏ một trong hai cờ vai/hông cùng annotation.
    for sample in (1, 4, 5):
        require(not any(r['phan'] == 'oms' and r['doi_tuong'] == str(sample) for r in report),
                f'Ảnh ngoài cờ {sample} thực tế có cờ OMS')
        require((ROOT / f'ket-qua/issue/ngoai_co/oms_{sample:04}.png').is_file(), 'Thiếu ảnh ngoài cờ')
    subprocess.run(['git', 'diff', '--exit-code', RELEASE_BASE, '--', 'lo', 'luyen',
                    'src/cabin_chuan.py', 'src/cham_report.py', 'tests/test_qc.py'], cwd=ROOT,
                   check=True, stdout=subprocess.DEVNULL)
    tracked_private = subprocess.check_output(['git', 'ls-files', 'local'], cwd=ROOT, text=True).strip()
    require(not tracked_private, 'Bản nháp local đang bị Git theo dõi')
    allowed = {f'report/team/tu_cham_{mssv}.csv' for mssv in MEMBERS}
    tracked_assessments = subprocess.check_output(['git', 'ls-files', '*tu_cham_*.csv'], cwd=ROOT, text=True).splitlines()
    require(set(tracked_assessments) <= allowed, 'CSV tự chấm ngoài đường dẫn nộp đã quy định')
    require(set(tracked_assessments) == allowed, 'Chưa đủ CSV Ô5 của cả ba thành viên trong Git')
    assessments = {path: validate_self_assessment(path) for path in tracked_assessments}
    result = dict(status='PASS', report_reproduced=True, flags=len(report),
                  flags_by_part=dict(Counter(r['phan'] for r in report)),
                  issues=len(issues), decisions=dict(Counter(r['quyet_dinh'] for r in issues)),
                  oms_high=len(high), all_oms_high_covered=True,
                  unchanged_inputs=True, private_self_assessments_untracked=True,
                  self_assessment_submission='repo', self_assessment_scores=assessments)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
