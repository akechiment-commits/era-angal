# -*- coding: utf-8 -*-
import glob, re

tpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tpl_file, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs_to_check = [
    'KOJO_HATED_COM_K1',
    'KOJO_HATED_PARTNER_K1',
    'KOJO_HATED_START_K1',
    'KOJO_HATED_END_K1',
]

for fn in funcs_to_check:
    idx = text.find(f'@{fn}')
    assert idx != -1
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at] if next_at != -1 else text[idx:]
    print(f'=== {fn} ===')
    print(blk[:300])
