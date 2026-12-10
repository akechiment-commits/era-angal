# -*- coding: utf-8 -*-
import glob
import os

target_chars = ['CHAR_01', 'CHAR_02', 'CHAR_03', 'CHAR_04', 'CHAR_39', 'CHAR_40', 'CHAR_70', 'CHAR_71']

for tc in target_chars:
    files = glob.glob(f'ERB/CHAR/{tc}*新設*.ERB')
    if not files:
        continue
    fpath = files[0]
    fname = os.path.basename(fpath)
    with open(fpath, 'r', encoding='cp932', errors='replace') as fp:
        lines = fp.readlines()

    print(f'==================================================')
    print(f'=== {fname} ===')
    print(f'==================================================')

    # Check Undress
    for idx, l in enumerate(lines):
        if '@KOJO_HATED_UNDRESS' in l or '@KOJO_NOCONSENT_UNDRESS' in l:
            fn = l.strip()
            # print next 20 lines
            sub = lines[idx:idx+25]
            has_1299 = any('1299' in x for x in sub)
            has_else = any(x.strip() == 'ELSE' for x in sub)
            print(f'  {fn} at line {idx+1}: has_1299={has_1299}, has_else={has_else}')

    # Check Casino gate
    for idx, l in enumerate(lines):
        if 'KOJO_CASINO_SACRIFICE' in l:
            # search up to 450 lines
            for k in range(idx, min(idx+450, len(lines))):
                if lines[k].strip() == 'RETURN 0' and k < idx+400:
                    # check if previous line has comment
                    prev = lines[k-1].strip()
                    if 'RETURN 0' in prev or '無効化' in prev or '執筆' in prev or 'M' in prev:
                        print(f'  [CASINO GATE] Early RETURN 0 at line {k+1} (prev: {prev})')

    # Check trailing returns in key funcs
    key_funcs = [
        'KOJO_CASINO_SACRIFICE',
        'KOJO_FAINT',
        'KOJO_CLUB',
        'KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE',
        'KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE',
        'KOJO_MESSAGE_REVMODE_ACTIVEPHASE',
        'KOJO_MESSAGE_REVMODE_PASSIVEPHASE',
        'KOJO_TAIKI',
        'KOJO_PUSH_OVER',
        'KOJO_EVENT_COM',
        'COUNTER_KOJO',
        'LOOK_VIDEO_KOJO',
        'KOJO_LUNCH',
        'KOJO_LUNCH_EXERCISE',
        'DATE_DATE',
        'KOJO_DECK_BATTLE',
        'COM310'
    ]
    for kf in key_funcs:
        for idx, l in enumerate(lines):
            if l.startswith(f'@{kf}'):
                # find end
                next_at = idx + 1
                while next_at < len(lines) and not lines[next_at].startswith('@'):
                    next_at += 1
                for m in range(next_at-1, idx, -1):
                    if lines[m].strip().startswith('RETURN '):
                        ret_val = lines[m].strip()
                        if ret_val == 'RETURN 0':
                            print(f'  [TRAILING RETURN 0] {l.strip().split(",")[0]} -> {ret_val} at line {m+1}')
                        break
                break
    print()
