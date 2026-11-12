# -*- coding: utf-8 -*-
import glob

tpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tpl_file, 'r', encoding='cp932') as fp:
    tmpl = fp.read()

funcs = [
    'KOJO_HATED_COM_K1',
    'KOJO_HATED_SHOOT_K1',
    'KOJO_HATED_ORGASM_K1',
    'KOJO_HATED_LEAVE_K1',
    'KOJO_HATED_APPOINT_K1',
    'KOJO_HATED_REST_K1',
    'KOJO_HATED_TAIKI_K1',
    'KOJO_HATED_COUNTER_K1',
    'KOJO_HATED_SELF_K1',
    'KOJO_HATED_CMDFAIL_K1'
]

for fn in funcs:
    idx = tmpl.find(f'@{fn}')
    if idx == -1:
        print(f'=== @{fn}: NOT FOUND ===')
        continue
    next_at = tmpl.find('\n@', idx + 10)
    print(f'=== @{fn} in Template ===')
    print(tmpl[idx:next_at].strip()[:300])
