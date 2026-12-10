# -*- coding: utf-8 -*-
import glob, re

written_chars = ['01', '02', '03', '04', '39', '40', '69', '70', '71']

funcs_to_fix = [
    'KOJO_CASINO_SACRIFICE_K{cnum}',
    'KOJO_CLUB_K{cnum}',
    'KOJO_TAIKI_K{cnum}',
    'KOJO_PUSH_OVER_{cnum}',
    'KOJO_EVENT_COM_{cnum}',
    'COUNTER_KOJO_K{cnum}',
    'LOOK_VIDEO_KOJO_K{cnum}',
    'KOJO_LUNCH_EXERCISE_K{cnum}',
    'KOJO_DECK_BATTLE_K{cnum}',
    'KOJO_HATED_COM_K{cnum}',
    'KOJO_HATED_PARTNER_K{cnum}',
    'KOJO_HATED_START_K{cnum}',
    'KOJO_HATED_END_K{cnum}',
]

for cid in written_chars:
    cnum = str(int(cid))
    fpath = glob.glob(f'ERB/CHAR/CHAR_{cid}_*_新設.ERB')[0]
    with open(fpath, 'r', encoding='cp932') as fp:
        text = fp.read()
    
    modified = False
    for fn_pat in funcs_to_fix:
        fn = fn_pat.format(cnum=cnum)
        # Search for function
        idx = text.find(f'@{fn}')
        if idx == -1:
            continue
        next_fn = text.find('\n@', idx + len(fn))
        block = text[idx:next_fn] if next_fn != -1 else text[idx:]
        
        # Check if last RETURN 0 exists in this block
        last_r0 = block.rfind('RETURN 0')
        if last_r0 != -1:
            # Check if this RETURN 0 is at the end of function (trailing return)
            # or outside an IF
            after_r0 = block[last_r0+len('RETURN 0'):].strip()
            # If after_r0 has no more code (only comments or whitespace)
            lines_after = [l.strip() for l in after_r0.splitlines() if l.strip() and not l.strip().startswith(';')]
            if len(lines_after) == 0:
                new_block = block[:last_r0] + 'RETURN 1' + block[last_r0+len('RETURN 0'):]
                text = text[:idx] + new_block + (text[next_fn:] if next_fn != -1 else '')
                modified = True
                print(f'Fixed {fpath}: @{fn} trailing RETURN 0 -> RETURN 1')
    
    if modified:
        text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
        with open(fpath, 'wb') as fp:
            fp.write(text.encode('cp932'))

print('All written chars updated successfully!')
