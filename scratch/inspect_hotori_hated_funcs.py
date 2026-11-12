# -*- coding: utf-8 -*-
import glob

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs_to_print = [
    'KOJO_HATED_COM_K70',
    'KOJO_HATED_SHOOT_K70',
    'KOJO_HATED_ORGASM_K70',
    'KOJO_HATED_LEAVE_K70',
    'KOJO_HATED_APPOINT_K70',
    'KOJO_HATED_REST_K70',
    'KOJO_HATED_TAIKI_K70',
    'KOJO_HATED_COUNTER_K70',
    'KOJO_HATED_SELF_K70',
    'KOJO_HATED_CMDFAIL_K70'
]

for fn in funcs_to_print:
    idx = text.find(f'@{fn}')
    if idx == -1:
        print(f'=== @{fn}: NOT FOUND ===')
        continue
    next_at = text.find('\n@', idx + 10)
    print(f'=== @{fn} ===')
    print(text[idx:next_at].strip())
