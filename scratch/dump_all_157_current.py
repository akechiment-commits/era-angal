# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
with open(k67_file, 'r', encoding='cp932') as f:
    k67_lines = f.readlines()

in_assi = False
k67_data = {}
current_case = None
buf = []
for line in k67_lines:
    if '@KOJO_ASSI_COM' in line:
        in_assi = True
        continue
    elif in_assi and line.strip().startswith('@KOJO_'):
        break
    if not in_assi:
        continue
    
    m = re.match(r'^\s*CASE\s+(\d+)(.*)$', line)
    if m:
        if current_case is not None:
            k67_data[current_case] = (case_raw, buf)
        current_case = int(m.group(1))
        case_raw = line.rstrip()
        buf = []
    elif current_case is not None:
        if line.strip().startswith(';'):
            buf.append(line.rstrip())
        elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
            k67_data[current_case] = (case_raw, buf)
            current_case = None
            buf = []

# Dump all to scratch/k67_headers_dump.txt
with open('scratch/k67_headers_dump.txt', 'w', encoding='utf-8') as f:
    for cid in sorted(k67_data.keys()):
        raw_case, comments = k67_data[cid]
        f.write(f'CASE {cid}:\n')
        f.write(f'  raw: {raw_case}\n')
        for c in comments:
            f.write(f'  cmt: {c}\n')
        f.write('\n')

print('Dumped 157 headers to scratch/k67_headers_dump.txt')
