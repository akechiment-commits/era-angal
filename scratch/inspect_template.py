# -*- coding: utf-8 -*-
import glob
import os

files = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')
print('Found template files:', files)

for filepath in files:
    with open(filepath, 'r', encoding='cp932') as f:
        lines = f.readlines()
    in_assi = False
    assi_lines = []
    for line in lines:
        if '@KOJO_ASSI_COM' in line:
            in_assi = True
        elif in_assi and line.strip().startswith('@KOJO_'):
            break
        if in_assi:
            assi_lines.append(line)
    print(f'File: {filepath}, assi lines: {len(assi_lines)}')
    cases = [l.strip() for l in assi_lines if l.strip().startswith('CASE ')]
    print(f'CASE count: {len(cases)}')
