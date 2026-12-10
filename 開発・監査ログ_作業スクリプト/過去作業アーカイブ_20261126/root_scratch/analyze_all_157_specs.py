# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Get all 157 case IDs from template
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

in_assi = False
case_ids = []
for line in lines:
    if '@KOJO_ASSI_COM' in line:
        in_assi = True
        continue
    elif in_assi and line.strip().startswith('@KOJO_'):
        break
    if not in_assi:
        continue
    m = re.match(r'^\s*CASE\s+(\d+)', line)
    if m:
        case_ids.append(int(m.group(1)))

print(f'Total ASSI_COM case IDs: {len(case_ids)}')

# 2. Map CSV names
train_csv = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            train_csv[int(parts[0])] = parts[1].strip()

# Add unlisted in TRAIN.CSV
if 64 not in train_csv:
    train_csv[64] = "３Ｐ"
if 87 not in train_csv:
    train_csv[87] = "岩清水"
if 88 not in train_csv:
    train_csv[88] = "乱れ牡丹"

# 3. Read EVENT_M_調教メッセージ.ERB
event_m_funcs = {}
with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932') as f:
    m_lines = f.readlines()

cur_func = None
cur_body = []
for line in m_lines:
    m = re.match(r'^@TRAIN_MESSAGE_COM(\d+)', line)
    if m:
        if cur_func is not None:
            event_m_funcs[cur_func] = '\n'.join(cur_body)
        cur_func = int(m.group(1))
        cur_body = []
    elif cur_func is not None:
        if line.startswith('@'):
            event_m_funcs[cur_func] = '\n'.join(cur_body)
            cur_func = None
            cur_body = []
        else:
            cur_body.append(line.rstrip())
if cur_func is not None:
    event_m_funcs[cur_func] = '\n'.join(cur_body)

print(f'TRAIN_MESSAGE_COM functions found: {len(event_m_funcs)}')

# 4. Check each of the 157 commands
results = []
for cid in case_ids:
    cname = train_csv.get(cid, '不明')
    msg = event_m_funcs.get(cid, '')
    has_msg = bool(msg)
    # Also check COMF file
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    import os
    has_comf = os.path.exists(comf_path)
    results.append({
        'id': cid,
        'name': cname,
        'has_msg': has_msg,
        'has_comf': has_comf,
        'msg_sample': msg.splitlines()[:3] if has_msg else []
    })

print(f'Analyzed {len(results)} commands.')
missing_msg = [r['id'] for r in results if not r['has_msg']]
print(f'Commands without @TRAIN_MESSAGE_COM (might have messages in COMF): {len(missing_msg)}')
