# -*- coding: utf-8 -*-
import glob

targets = ['CHAR_38', 'CHAR_39', 'CHAR_40']
for prefix in targets:
    fpath = glob.glob(f'ERB/CHAR/{prefix}_*_新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    print(f'=== {fpath} ===')
    cur_fn = ''
    for line in lines:
        if line.strip().startswith('@'):
            cur_fn = line.strip()
        if 'RETURN 0' in line and any(x in cur_fn for x in ['REFUSAL', 'ORGASM', 'EVENTCOM', 'FAINT', 'SELF', 'UNDRESS']):
            print(f'{cur_fn}: {line.strip()}')
