# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [62, 66, 68]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        text = f.read()
    print(f'=== {cid} ===')
    for line in text.splitlines():
        if 'PRINTFORMW' in line or 'PRINTFORML' in line:
            print(line.strip())
