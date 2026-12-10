# -*- coding: utf-8 -*-
import glob, re

for cid in ['01', '02']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    fn = f'KOJO_HATED_NINSIN_K{cnum}'
    idx = text.find(f'@{fn}')
    assert idx != -1
    next_at = text.find('\n@', idx + 10)
    blk = text[idx:next_at]
    # Replace ELSE\nRETURN 0 with ELSE\nRETURN 1
    new_blk = re.sub(r'ELSE\s*\r?\n\s*RETURN\s+0\b', 'ELSE\r\nRETURN 1', blk)
    text = text[:idx] + new_blk + text[next_at:]
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(text.encode('cp932'))
    print(f'Fixed RETURN 0 in CHAR_{cid} {fn}')

print('Done!')
