# -*- coding: utf-8 -*-
import glob
import re
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Get 157 case IDs
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932') as f:
    tmpl_text = f.read()

m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', tmpl_text, re.DOTALL)
assi_block = m.group(0) if m else ''
case_ids = [int(x) for x in re.findall(r'CASE\s+(\d+)', assi_block)]
print(f'Found {len(case_ids)} case IDs in template.')

# 2. Get TRAIN.CSV map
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

# 3. For each case ID, get COMF details
verified_info = []
for cid in case_ids:
    csv_name = train_csv.get(cid, '')
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    comf_name = ''
    comf_comment = ''
    if os.path.exists(comf_path):
        with open(comf_path, 'r', encoding='cp932', errors='replace') as f:
            lines = f.readlines()
        for l in lines[:25]:
            l = l.strip()
            if l.startswith('PRINTL '):
                comf_name = l.replace('PRINTL ', '').strip()
                break
            elif l.startswith('STR:0 = '):
                comf_name = l.replace('STR:0 = ', '').replace('"', '').strip()
                break
        for l in lines[:25]:
            l = l.strip()
            if l.startswith(';') and not any(k in l for k in ['====', '【重要】', '成人', '判定', '共通', 'ウフフ']):
                comf_comment = l.lstrip(';').strip()
                break
    verified_info.append({
        'cid': cid,
        'csv_name': csv_name,
        'comf_name': comf_name,
        'comf_comment': comf_comment
    })

print(f'Checked all {len(verified_info)} commands.')
with open('scratch/com_verification_table.txt', 'w', encoding='utf-8') as f:
    for v in verified_info:
        f.write(f"ID {v['cid']:3d}: CSV='{v['csv_name']}', COMF_NAME='{v['comf_name']}', COMMENT='{v['comf_comment']}'\n")

print('Wrote scratch/com_verification_table.txt')
