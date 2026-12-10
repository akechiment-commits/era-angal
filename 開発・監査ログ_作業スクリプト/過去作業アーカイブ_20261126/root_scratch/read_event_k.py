# -*- coding: utf-8 -*-
import glob

files = glob.glob('ERB/EVENT_K*')
for fpath in files:
    with open(fpath, 'r', encoding='cp932', errors='replace') as f:
        lines = f.readlines()
    for i, line in enumerate(lines):
        if 'KOJO_ASSI_COM' in line:
            start = max(0, i - 25)
            end = min(len(lines), i + 25)
            print(f'=== {fpath} around line {i+1} ===')
            for j in range(start, end):
                print(f'{j+1}: {lines[j].rstrip()}')
