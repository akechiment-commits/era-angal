# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Target characters that have written dialogue (not 942 empty slots)
written_chars = [1, 2, 3, 4, 38, 39, 40, 67, 68, 69, 70, 71]

for cno in written_chars:
    pattern = f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB'
    matched = glob.glob(pattern)
    if not matched:
        print(f"K{cno:02d}: Not found")
        continue
    fpath = matched[0]
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    m = re.search(r'(@KOJO_ASSI_COM_K\d+.*?)(?=@KOJO_|\Z)', content, re.DOTALL)
    if m:
        block = m.group(1)
        empty_cnt = len(re.findall(r'「」', block))
        print(f"K{cno:02d} ({fpath}): empty slots = {empty_cnt}")
    else:
        print(f"K{cno:02d}: ASSI_COM block not found")
