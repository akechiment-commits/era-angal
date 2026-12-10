# -*- coding: utf-8 -*-
import glob, re

tpl_file = glob.glob('ERB/KOUJO/KOUJO_TEMPLATE_*場面編.ERB')[0]
with open(tpl_file, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs = [
    'KOJO_HATED_COM_K1',
    'KOJO_HATED_PARTNER_K1',
    'KOJO_HATED_START_K1',
    'KOJO_HATED_END_K1',
]

for fn in funcs:
    idx = text.find(f'@{fn}')
    assert idx != -1
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at] if next_at != -1 else text[idx:]
    
    # Remove leading RETURN 1 (occurring before A = RAND:3 or SELECTCASE)
    # i.e., lines that match ^RETURN 1\r?\n before the body
    m = re.search(r'(?m)^RETURN 1\r?\n', blk)
    if m:
        # Check if there is another RETURN 1 later
        m2 = re.search(r'(?m)^RETURN 1\r?\n', blk[m.end():])
        if m2 or fn == 'KOJO_HATED_COM_K1': # KOJO_HATED_COM ends with RETURN 1 at the end of function
            new_blk = blk[:m.start()] + blk[m.end():]
            text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
            print(f'Removed leading RETURN from @{fn}')

text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(tpl_file, 'wb') as fp:
    fp.write(text.encode('cp932'))

print('Template cleaned up!')
