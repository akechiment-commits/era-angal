# -*- coding: utf-8 -*-
import glob, re

for cid in ['04', '39', '40', '69']:
    f = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    cnum = str(int(cid))
    
    # In COSTUME_SHOW_K* and COSTUME_PLAY_SHOW_K*, replace RETURN 0\nPRINTFORM... with PRINTFORMW 「」\nRETURN 1
    for prefix in ['COSTUME_SHOW_K', 'COSTUME_PLAY_SHOW_K']:
        fn = f'{prefix}{cnum}'
        idx = text.find(f'@{fn}')
        if idx == -1: continue
        next_at = text.find('\n@', idx + 10)
        blk = text[idx:next_at] if next_at != -1 else text[idx:]
        
        # Remove any RETURN 0 from blk and ensure PRINTFORMW 「」\nRETURN 1
        new_blk = re.sub(r'RETURN\s+0\s*\r?\n', '', blk)
        new_blk = re.sub(r'PRINTFORML?\s*\r?\n', 'PRINTFORMW 「」\r\n', new_blk)
        text = text[:idx] + new_blk + (text[next_at:] if next_at != -1 else '')
    
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
    with open(f, 'wb') as fp:
        fp.write(text.encode('cp932'))
    print(f'Fixed COSTUME in CHAR_{cid}')

print('Done!')
