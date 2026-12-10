# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932') as f:
    lines = f.readlines()

for i in range(2860, 2905):
    print(f'{i+1}: {lines[i].rstrip()}')
