# -*- coding: utf-8 -*-
import re

with open('ERB/CHAR/CHAR_70_神無月ほとり_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

lines = text.splitlines()
cur_func = ''
for i, line in enumerate(lines, 1):
    if line.strip().startswith('@'):
        cur_func = line.strip()
    for kw in ['服の上から', '押し倒され', '挿入され', '見つめられ']:
        if kw in line:
            print(f'Line {i} [{cur_func}]: {line.strip()[:60]}')
