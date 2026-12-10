# -*- coding: utf-8 -*-
import glob

f1 = glob.glob('ERB/CHAR/CHAR_01_*_新設.ERB')[0]
with open(f1, 'r', encoding='cp932') as fp:
    lines = fp.readlines()

for lno in [680, 705, 1282, 1317]:
    print(f'=== Line {lno} in CHAR_01 ===')
    start = max(0, lno - 5)
    end = min(len(lines), lno + 5)
    for i in range(start, end):
        print(f'{i+1:5d}: {lines[i]}', end='')
