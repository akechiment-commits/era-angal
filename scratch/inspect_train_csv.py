# -*- coding: utf-8 -*-
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for idx, line in enumerate(f):
        line = line.strip()
        if any(line.startswith(prefix) or line.startswith(';' + prefix) for prefix in ['6', '8']):
            print(f'{idx+1}: {repr(line)}')
