# -*- coding: utf-8 -*-
import re

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    text = fp.read()

funcs_to_fix = [
    'KOJO_CASINO_SACRIFICE_K1',
    'KOJO_CLUB_K1',
    'KOJO_TAIKI_K1',
    'COUNTER_KOJO_K1',
    'LOOK_VIDEO_KOJO_K1',
    'KOJO_LUNCH_EXERCISE_K1',
    'KOJO_DECK_BATTLE_K1',
    'KOJO_HATED_COM_K1',
    'KOJO_HATED_PARTNER_K1',
    'KOJO_HATED_START_K1',
    'KOJO_HATED_END_K1',
]

for fn in funcs_to_fix:
    idx = text.find(f'@{fn}')
    assert idx != -1, f'Function @{fn} not found'
    next_fn = text.find('\n@', idx + len(fn))
    block = text[idx:next_fn] if next_fn != -1 else text[idx:]
    
    # Replace trailing RETURN 0 with RETURN 1 in block
    # Find the last RETURN 0 in block
    last_r0 = block.rfind('RETURN 0')
    assert last_r0 != -1, f'No RETURN 0 found in @{fn}'
    new_block = block[:last_r0] + 'RETURN 1' + block[last_r0+len('RETURN 0'):]
    
    text = text[:idx] + new_block + (text[next_fn:] if next_fn != -1 else '')
    print(f'Fixed template @{fn}')

# Normalize CRLF
text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Template successfully updated!')
