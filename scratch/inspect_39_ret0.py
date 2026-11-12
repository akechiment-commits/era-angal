# -*- coding: utf-8 -*-
import glob

f39 = glob.glob('ERB/CHAR/CHAR_39_*_新設.ERB')[0]
with open(f39, 'r', encoding='cp932') as fp:
    lines = fp.readlines()

for line_no in [7376, 7439, 7479, 7481, 7483]:
    start = max(0, line_no - 10)
    end = min(len(lines), line_no + 10)
    print(f'=== Line {line_no} ===')
    for i in range(start, end):
        print(f'{i+1:5d}: {lines[i]}', end='')
