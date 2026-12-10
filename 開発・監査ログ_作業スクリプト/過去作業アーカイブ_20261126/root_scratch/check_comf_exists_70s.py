# -*- coding: utf-8 -*-
import os

for cid in [70, 71, 72, 73, 74, 75, 87, 88, 89]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    exists = os.path.exists(fpath)
    print(f"COMF{cid}.ERB exists: {exists}")
    if exists:
        with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
            for _ in range(10):
                l = f.readline()
                if 'PRINTL' in l or ';' in l and '====' not in l and '【重要】' not in l:
                    print(f"  {l.strip()[:60]}")
