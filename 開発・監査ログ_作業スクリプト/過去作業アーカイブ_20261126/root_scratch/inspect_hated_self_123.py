# -*- coding: utf-8 -*-
import glob

def find_file(prefix):
    matches = glob.glob(f'ERB/CHAR/{prefix}_*_新設.ERB')
    return matches[0] if matches else None

targets = [
    ('CHAR_01', 'KOJO_HATED_SELF_K1'),
    ('CHAR_02', 'KOJO_HATED_SELF_K2'),
    ('CHAR_03', 'KOJO_HATED_SELF_K3'),
]

for prefix, fn in targets:
    fpath = find_file(prefix)
    with open(fpath, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    print(f'=== {fpath} {fn} ===')
    in_fn = False
    for line in lines:
        if line.strip().startswith('@' + fn):
            in_fn = True
        elif in_fn and line.strip().startswith('@'):
            break
        if in_fn:
            print(line, end='')
