"""Rà bộ nộp Lab23, xuất bằng chứng chạy lại và phân biệt kiểm máy với xác nhận cá nhân."""
import csv
import hashlib
import importlib.metadata
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

from PIL import Image
import cham_report as grade
import kiem_cabin as qc

ROOT = Path(__file__).resolve().parents[1]
MEMBERS = ('2A202603058', '2A202603129', '2A202603173')
LOGS = ROOT / 'ket-qua/kiem-thu'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')


def run(args, log=None, include_stderr=False):
    result = subprocess.run(args, cwd=ROOT, env=dict(os.environ, PYTHONUTF8='1'),
                            capture_output=True, text=True, encoding='utf-8')
    if log:
        (LOGS / log).write_text(result.stdout + result.stderr, encoding='utf-8')
    if result.returncode:
        raise ValueError(f"Lệnh thất bại: {args}\n{result.stdout}\n{result.stderr}")
    return result.stdout + result.stderr if include_stderr else result.stdout


def rows(path):
    with (ROOT / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check_markdown_links():
    names = run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '*.md']).splitlines()
    checked = 0
    missing = []
    for name in names:
        file = ROOT / name
        content = re.sub(r'```.*?```', '', file.read_text(encoding='utf-8-sig'), flags=re.S)
        for raw in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', content):
            target = raw.strip().strip('<>')
            if target.startswith(('http:', 'https:', 'mailto:', '#', 'plugin:')):
                continue
            target = unquote(target.split('#')[0])
            if not target or '<MSSV>' in target or '<HoTen>' in target:
                continue
            checked += 1
            if not (file.parent / target).exists():
                missing.append(f'{name}: {raw}')
    if missing:
        raise ValueError('Liên kết nội bộ không tồn tại:\n' + '\n'.join(missing))
    return checked


def check_ai_cases():
    sys.path.insert(0, str(ROOT / 'tests'))
    from test_minh_ear import EAR_CASES, ear_case
    from test_vu_oms import OMS_CASES, run_case
    expected_ear = {}
    for name, args, expected in EAR_CASES:
        _, actual = qc.doan_ear_thap(*ear_case(**args))
        if actual != expected:
            raise ValueError(f'EAR: {name} không đạt')
        expected_ear[name] = len(actual)
    for row in rows('ket-qua/kiem-thu/ai_5_sai_5_dung.csv'):
        actual = expected_ear.pop(row['ca'])
        if int(row['so_co_ky_vong']) != actual or int(row['so_co_thuc_te']) != actual or row['ket_qua'] != 'PASS':
            raise ValueError(f"CSV kết quả EAR sai: {row['ca']}")
    if expected_ear:
        raise ValueError('CSV EAR thiếu ca')
    expected_oms = {}
    for name, args, expected in OMS_CASES:
        actual = len(run_case(args))
        if actual != expected:
            raise ValueError(f'OMS: {name} không đạt')
        expected_oms[name] = actual
    for row in rows('ket-qua/kiem-thu/oms_ai_5_sai_5_dung.csv'):
        actual = expected_oms.pop(row['ca'])
        if int(row['co_ky_vong']) != actual or int(row['co_thuc_te']) != actual or row['ket_qua'] != 'PASS':
            raise ValueError(f"CSV kết quả OMS sai: {row['ca']}")
    if expected_oms:
        raise ValueError('CSV OMS thiếu ca')
    return {'EAR': {'wrong': 5, 'correct': 5}, 'OMS': {'wrong': 5, 'correct': 5}}


def main():
    os.chdir(ROOT)
    LOGS.mkdir(parents=True, exist_ok=True)
    (ROOT / 'out').mkdir(exist_ok=True)
    run([sys.executable, '-m', 'pip', 'check'], 'pip_check_final.txt')
    test_log = run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-v'], 'unittest_final.txt', include_stderr=True)
    test_count = int(re.search(r'Ran (\d+) tests', test_log)[1])
    audit = json.loads(run([sys.executable, 'src/soat_bai_nop.py'], 'soat_bai_nop.json'))
    practice = ROOT / 'out/report_luyen_rasoat.csv'
    run([sys.executable, 'src/kiem_cabin.py', 'luyen/CAB-L01', '--out', str(practice)])
    run([sys.executable, 'src/cham_report.py', str(practice), 'luyen/dap_an_CAB-L01.csv',
         '--submitted', 'ket-qua/report_CAB-L01.csv'], 'cham_luyen_rasoat.txt')
    generated = grade.doc_bang(practice, grade.COT_DOI_CHIEU)
    submitted = grade.doc_bang(ROOT / 'ket-qua/report_CAB-L01.csv', grade.COT_DOI_CHIEU)
    if grade.doi_chieu_report(generated, submitted) != (0, 0):
        raise ValueError('Report lô luyện khác code')
    truth = grade.doc_bang(ROOT / 'luyen/dap_an_CAB-L01.csv', grade.COT_DAP_AN)
    _, _, _, total, hit, wrong, _, _, duplicate = grade.cham(generated, truth)
    scope = grade.BAT_BUOC
    precision = grade.ti_le(hit[scope], hit[scope] + wrong[scope])
    recall = grade.ti_le(hit[scope], total[scope])
    if precision < .70 or recall < .80:
        raise ValueError('Lô luyện chưa đạt ngưỡng bắt buộc')
    issues = rows('ket-qua/issue_list.csv')
    issue_counts = Counter(r['phan'] for r in issues)
    if not (issue_counts['hoso'] >= 6 and issue_counts['dms'] >= 7 and issue_counts['oms'] >= 7):
        raise ValueError('Issue chưa đủ phân công 6 hồ sơ/7 DMS/7 OMS')
    evidence = sorted({r['anh_cat_hoac_toa_do'] for r in issues if r['phan'] in ('dms', 'oms')})
    evidence += [f'ket-qua/issue/ngoai_co/oms_{n:04}.png' for n in (1, 4, 5)]
    evidence += [p.relative_to(ROOT).as_posix() for p in (ROOT / 'ket-qua/issue').rglob('*.png')]
    for name in set(evidence):
        with Image.open(ROOT / name) as image:
            image.verify()
    demo_commands = [('ear', 'luyen/CAB-L01', 'cab_9002'),
                     ('dms', 'luyen/CAB-L01', 'cab_9002', '85'),
                     ('oms', 'luyen/CAB-L01', '9')]
    for args in demo_commands:
        run([sys.executable, 'src/xem.py', *args])
    demos = ['xem_cab_9002_ear.png', 'xem_cab_9002_f85.png', 'xem_oms_9.png']
    for name in demos:
        with Image.open(ROOT / name) as image:
            image.verify()
    ai = check_ai_cases()
    links = check_markdown_links()
    input_gaps = {}
    for mssv in MEMBERS:
        missing = [r['buoi'] for r in rows(f'report/team/tu_cham_{mssv}.csv')
                   if r['bang_chung (1 câu)'].startswith('Chưa có')]
        if missing:
            input_gaps[mssv] = missing
    review_path = ROOT / 'report/team/xac_nhan_ra_soat.json'
    review = json.loads(review_path.read_text(encoding='utf-8')) if review_path.exists() else {}
    review_confirmed = (review.get('review_confirmed') is True
                        and {m['mssv'] for m in review.get('reviewed_members', [])} == set(MEMBERS)
                        and review.get('reported_by', {}).get('mssv') in MEMBERS)
    ready = review_confirmed and not input_gaps
    result = {
        'technical_status': 'PASS', 'audit_base_commit': run(['git', 'rev-parse', 'HEAD']).strip(),
        'python': sys.version.split()[0],
        'dependencies': {name: importlib.metadata.version(name) for name in ('numpy', 'Pillow', 'matplotlib', 'opencv-python')},
        'unit_tests_passed': test_count, 'submission_audit': audit,
        'practice': {'precision_required': precision, 'recall_required': recall,
                     'required_matched': hit[scope], 'required_total': total[scope],
                     'required_points': grade.diem_script(recall, precision), 'duplicates': duplicate},
        'issue_counts': dict(issue_counts), 'evidence_images_valid': len(set(evidence)),
        'demo_images_valid': demos, 'internal_links_valid': links, 'ai_cases_verified': ai,
        'self_assessment_files': [f'report/team/tu_cham_{mssv}.csv' for mssv in MEMBERS],
        'personal_evidence_gaps': input_gaps,
        'member_review_confirmed': review_confirmed,
        'member_review_confirmation': 'report/team/xac_nhan_ra_soat.json' if review_confirmed else 'Chưa ghi nhận xác nhận của nhóm.',
        'submission_ready': ready,
        'submission_status': 'READY: đủ hồ sơ, kiểm tra kỹ thuật đạt và có xác nhận rà soát do Minh thông báo.' if ready else 'Cần hoàn tất minh chứng hoặc xác nhận rà soát.',
        'self_assessment_score_status': 'Mức tự chấm đề xuất theo sản phẩm và minh chứng từng người, không phải điểm Coach.',
        'sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
                   for p in ['src/kiem_cabin.py', 'src/cabin_chuan.py', 'ket-qua/report_CAB-B01.csv',
                             'ket-qua/issue_list.csv', *[f'report/team/tu_cham_{m}.csv' for m in MEMBERS]]}
    }
    (LOGS / 'kiem_tra_nop_cuoi.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
