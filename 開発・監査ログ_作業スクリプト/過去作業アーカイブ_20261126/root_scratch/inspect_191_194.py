# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cid in [191, 192, 193, 194]:
    fpath = f'ERB/COMF/COMF{cid}.ERB'
    with open(fpath, 'r', encoding='cp932') as f:
        text = f.read()
    print(f"=== COMF{cid} ===")
    for l in text.splitlines():
        if '@TRAIN_MESSAGE' in l or 'PRINTFORMW %CALLNAME:PLAYER%' in l or 'PRINTFORMW %CALLNAME:TARGET%' in l or 'PRINTFORM %CALLNAME:PLAYER%' in l:
            l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
            print(" ", l_clean.strip())
