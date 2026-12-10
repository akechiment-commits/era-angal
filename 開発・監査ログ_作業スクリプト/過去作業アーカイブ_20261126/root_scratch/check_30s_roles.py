# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [30, 31, 32, 33, 34, 35, 36, 37, 38, 39]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        text = f.read()
    print(f'=== COMF {cid} ===')
    for l in text.splitlines()[:20]:
        if any(k in l for k in ['PRINT', 'STR:0', 'PLAYER', 'TARGET', ';']):
            if not '====' in l and not '【重要】' in l and not '成人' in l:
                print(' ', l.strip()[:80])
