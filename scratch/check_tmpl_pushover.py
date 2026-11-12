# -*- coding: utf-8 -*-
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    lines = fp.readlines()

for lno in [2854, 2878]:
    start = max(0, lno - 10)
    end = min(len(lines), lno + 5)
    print(f'=== Line {lno} ===')
    for i in range(start, end):
        print(f'{i+1:5d}: {lines[i]}', end='')
