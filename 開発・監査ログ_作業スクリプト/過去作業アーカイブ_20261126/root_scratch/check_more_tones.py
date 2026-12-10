# -*- coding: utf-8 -*-
import glob
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cno in [4, 38, 39, 40, 68, 70]:
    fpath = glob.glob(f'tools/era_angal_work/misc/CHAR_{cno:02d}_*設定.txt')[0]
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    print(f"=== K{cno:02d} Details ===")
    for l in text.splitlines():
        if any(k in l for k in ['一人称', '口調', '語尾', '性格', '呼称']) and len(l.strip()) < 80:
            print(" ", l.strip())
