# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [62, 66, 68]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        lines = f.readlines()
    print(f'=== {fpath} ===')
    for l in lines[:30]:
        if any(k in l for k in ['PRINT', 'TSTR', 'COM_NAME', ';', 'SOURCE']):
            print(l.rstrip())
