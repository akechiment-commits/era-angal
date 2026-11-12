# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [76, 78, 79]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        print(f'=== {fpath} ===')
        for _ in range(20):
            l = f.readline().strip()
            if l.startswith(';') or 'PRINTL' in l or 'STR:0' in l:
                print(' ', l)
