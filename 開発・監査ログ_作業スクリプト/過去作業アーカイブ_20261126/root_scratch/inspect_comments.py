# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
with open(k67_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

in_assi = False
current_case = None
buf = []
for line in lines:
    if '@KOJO_ASSI_COM' in line:
        in_assi = True
        continue
    elif in_assi and line.strip().startswith('@KOJO_'):
        break
    if not in_assi:
        continue
    
    m = re.match(r'^\s*CASE\s+(\d+)(.*)$', line)
    if m:
        cid = int(m.group(1))
        if cid in [0, 4, 10, 12, 23, 66, 67, 78, 79, 300]:
            print(f'=== Case {cid} ===')
            print(line.rstrip())
            current_case = cid
        else:
            current_case = None
    elif current_case is not None:
        if line.strip().startswith(';'):
            print(line.rstrip())
        elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
            current_case = None
