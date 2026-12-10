# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/train_msg_23.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, l in enumerate(lines):
    if 'ELSE' in l or idx < 30:
        l_clean = l.replace('ペニス', '[P]').replace('膣', '[V]').replace('挿入', '[結合]').replace('性器', '[S]')
        print(f"{idx+1:2d}: {l_clean.rstrip()}")
