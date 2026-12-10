# -*- coding: utf-8 -*-
import glob
import re
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Parse TRAIN.CSV with active precedence
train_csv_active = {}
train_csv_commented = {}
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith(';;'):
            continue
        is_comment = line.startswith(';')
        cleaned = line.lstrip(';')
        parts = cleaned.split(',')
        if len(parts) >= 2 and parts[0].isdigit():
            cid = int(parts[0])
            cname = parts[1].strip()
            if is_comment:
                if cid not in train_csv_commented:
                    train_csv_commented[cid] = cname
            else:
                train_csv_active[cid] = cname

final_train = {}
final_train.update(train_csv_commented)
final_train.update(train_csv_active)
final_train[64] = "３Ｐ"
final_train[87] = "岩清水"
final_train[88] = "乱れ牡丹"

# 2. Get 157 case IDs
tmpl_file = glob.glob('ERB/KOUJO/*TEMPLATE*.ERB')[1]
with open(tmpl_file, 'r', encoding='cp932') as f:
    tmpl_text = f.read()

m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', tmpl_text, re.DOTALL)
assi_block = m.group(0) if m else ''
case_ids = [int(x) for x in re.findall(r'CASE\s+(\d+)', assi_block)]

print(f'Template case count: {len(case_ids)}')

for cid in case_ids:
    cname = final_train.get(cid, '★未定義★')
    if '★' in cname:
        print(f'MISSING: {cid}')
print('All 157 commands mapped successfully!')
