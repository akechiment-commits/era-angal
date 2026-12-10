# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

k67_file = [f for f in glob.glob('ERB/CHAR/*67*') if 'COM' not in f and ('新設' in f or 'V' in f)][0]
with open(k67_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

in_assi = False
k67_headers = {}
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
        if current_case is not None:
            k67_headers[current_case] = (case_raw, buf)
        current_case = int(m.group(1))
        case_raw = line.rstrip()
        buf = []
    elif current_case is not None:
        if line.strip().startswith(';'):
            buf.append(line.rstrip())
        elif line.strip().startswith('IF ') or line.strip().startswith('A ='):
            k67_headers[current_case] = (case_raw, buf)
            current_case = None
            buf = []

print(f'Parsed {len(k67_headers)} cases from K67.')

# Check for each case:
for cid in sorted(k67_headers.keys()):
    raw_case, comments = k67_headers[cid]
    parts = raw_case.split(';', 1)
    name = parts[1].strip() if len(parts) > 1 else ''
    # verify comments
    cmd_comm = [c for c in comments if '【コマンド】' in c]
    role_comm = [c for c in comments if any(k in c for k in ['【キャラ受け', '【キャラ攻め', '【キャラ奉仕', '【相互', '【同伴', '【協力', '【観賞', '【両者', '【特殊'])]
    
    status = []
    if not name:
        status.append('MISSING_NAME')
    if not cmd_comm:
        status.append('NO_CMD_ANNOT')
    if not role_comm:
        status.append('NO_ROLE_ANNOT')
    
    if status:
        print(f'Case {cid}: {", ".join(status)} | comments: {len(comments)}')
