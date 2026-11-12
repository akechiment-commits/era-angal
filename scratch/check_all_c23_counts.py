# -*- coding: utf-8 -*-
import glob
import re

for fp in glob.glob('ERB/CHAR/CHAR_*_新設.ERB'):
    with open(fp, 'r', encoding='cp932') as f:
        text = f.read()
    c23_cnt = len(re.findall(r'\tCASE 23\b', text))
    if c23_cnt > 1:
        print(f"{fp}: CASE 23 count = {c23_cnt}")
