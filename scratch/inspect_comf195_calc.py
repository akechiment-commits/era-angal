# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/comf195_raw.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, l in enumerate(lines[50:120]):
    l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
    if any(k in l_clean for k in ['EXP', 'SOURCE', 'PLAYER', 'TARGET', 'PRINT']):
        print(f"{idx+51:2d}: {l_clean.rstrip()}")
