# -*- coding: utf-8 -*-
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    lines = fp.readlines()

for lno in [442, 2423, 2800, 2927, 2954, 3006, 3302]:
    print(f'=== Line {lno} ===')
    start = max(0, lno - 5)
    end = min(len(lines), lno + 5)
    for i in range(start, end):
        print(f'{i+1:5d}: {lines[i]}', end='')
