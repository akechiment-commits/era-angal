# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

targets = [1, 3, 4, 38, 39, 40, 68, 69, 70]

for cno in targets:
    fpath = glob.glob(f'tools/era_angal_work/misc/CHAR_{cno:02d}_*設定.txt')[0]
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    print(f"=== K{cno:02d} Setting ===")
    for l in content.splitlines()[:25]:
        if any(k in l for k in ['名前', '一人称', '二人称', '呼称', '性格', '口調', '特徴', '口癖', '台詞例']):
            print(" ", l.strip())
