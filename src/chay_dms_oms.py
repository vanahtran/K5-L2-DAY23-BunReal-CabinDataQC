"""Chạy riêng DMS/OMS; dùng sau khi ghép minh_vu_code.patch vào repo lab."""
import argparse, csv
from pathlib import Path
import kiem_cabin as qc

CHECKERS = ['dms_bang_su_kien', 'oms_bai1_co_ban', 'todo3_dms_su_kien_vs_frame', 'todo4_dms_ear', 'todo5_bai3_cau_truc', 'todo6_bai2_mat_na', 'todo7_bai4_pose', 'tuychon_dms_mar_kich_ban', 'tuychon_oms_nang_cao', 'tuychon_bai3_vi_tri']

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('lo'); p.add_argument('--out',default='ket-qua/minh_vu/report_DMS_OMS_chay_lai.csv')
    args=p.parse_args()
    lot=qc.nap_lo(args.lo)
    qc.FLAGS.clear()
    for name in CHECKERS:
        getattr(qc,name)(lot)
    out=Path(args.out); out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['phan','doi_tuong','vi_tri','quy_tac','muc','bai','chi_tiet'])
        w.writeheader(); w.writerows(qc.FLAGS)
    print(f'{len(qc.FLAGS)} co DMS/OMS -> {out}')

if __name__ == '__main__':
    main()
