# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cno in [1, 3, 4, 38, 39, 40, 68, 69, 70]:
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        head = [f.readline() for _ in range(40)]
    print(f"=== K{cno:02d} Header ===")
    for l in head:
        if any(k in l for k in ['呼称', '口調', '一人称', '二人称', '設定', '性格', '【']):
            print(" ", l.strip())
