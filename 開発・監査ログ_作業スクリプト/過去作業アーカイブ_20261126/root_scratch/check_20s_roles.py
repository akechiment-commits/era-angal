# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [20, 21, 22, 23, 24, 25, 26, 27, 28, 29]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        text = f.read()
    # Find lines checking TALENT:PLAYER, TALENT:TARGET, PENIS, etc.
    print(f'=== COMF {cid} ===')
    for l in text.splitlines():
        if any(k in l for k in ['PLAYER:12', 'TARGET:12', 'ペニバン', '挿入', 'ふたなり', 'オトコ']):
            print(' ', l.strip()[:80])
