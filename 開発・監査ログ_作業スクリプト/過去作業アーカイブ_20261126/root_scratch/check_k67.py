# -*- coding: utf-8 -*-
import glob

k67_file = glob.glob('ERB/CHAR/*67*.ERB')[0]
print('K67 file:', k67_file)

with open(k67_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'ASSI_COM' in line:
        print(f'Line {i+1}: {line.strip()}')
