# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/comf195_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

for l in text.splitlines():
    if 'PRINT' in l or 'MESSAGE' in l:
        l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
        print(l_clean)
