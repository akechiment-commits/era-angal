# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

for fpath in ['ERB/COMF/COMF64.ERB', 'ERB/COMF/COMF87.ERB', 'ERB/COMF/COMF88.ERB']:
    with open(fpath, 'r', encoding='cp932') as f:
        for i in range(12):
            l = f.readline().strip()
            if l.startswith(';') or 'PRINTL' in l:
                print(f'{fpath}: {l}')
