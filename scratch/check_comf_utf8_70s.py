# -*- coding: utf-8 -*-
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [70, 71, 72, 73, 74, 75, 87, 88, 89]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    if os.path.exists(fpath):
        with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
            for _ in range(12):
                l = f.readline().strip()
                if l.startswith('PRINTL') or (l.startswith(';') and not any(k in l for k in ['====', '【重要】', '成人'])):
                    print(f"COMF{cid}: {l}")
