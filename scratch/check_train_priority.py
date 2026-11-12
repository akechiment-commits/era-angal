# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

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

# Merge: active overwrites commented
final_train = {}
final_train.update(train_csv_commented)
final_train.update(train_csv_active) # active takes precedence!

print(f'Active commands count: {len(train_csv_active)}')
print(f'Total merged commands: {len(final_train)}')
print(f'76: {final_train.get(76)}')
print(f'78: {final_train.get(78)}')
print(f'79: {final_train.get(79)}')
