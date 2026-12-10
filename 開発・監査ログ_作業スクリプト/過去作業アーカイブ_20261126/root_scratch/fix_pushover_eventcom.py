# -*- coding: utf-8 -*-
import glob, re

tpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tpl_file, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs_to_fix = [
    'KOJO_PUSH_OVER_1',
    'KOJO_EVENT_COM_1',
]

for fn in funcs_to_fix:
    idx = text.find(f'@{fn}')
    assert idx != -1, f'Function @{fn} not found'
    next_fn = text.find('\n@', idx + len(fn))
    block = text[idx:next_fn] if next_fn != -1 else text[idx:]
    
    last_r0 = block.rfind('RETURN 0')
    assert last_r0 != -1, f'No RETURN 0 found in @{fn}'
    new_block = block[:last_r0] + 'RETURN 1' + block[last_r0+len('RETURN 0'):]
    
    text = text[:idx] + new_block + (text[next_fn:] if next_fn != -1 else '')
    print(f'Fixed template @{fn}')

text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(tpl_file, 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Template updated successfully!')
