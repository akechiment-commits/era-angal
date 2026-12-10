# -*- coding: utf-8 -*-
import glob

erb_files = [f for f in glob.glob('ERB/**/*.ERB', recursive=True) if 'CHAR_' not in f and 'KOUJO_TEMPLATE' not in f]

funcs_to_investigate = [
    'KOJO_CASINO_SACRIFICE',
    'KOJO_FAINT',
    'KOJO_CLUB',
    'KOJO_MESSAGE_PASSIVEMODE',
    'KOJO_MESSAGE_REVMODE',
    'KOJO_TAIKI',
    'KOJO_PUSH_OVER',
    'KOJO_EVENT_COM',
    'COUNTER_KOJO',
    'LOOK_VIDEO_KOJO',
    'KOJO_LUNCH',
    'DATE_DATE',
    'COSTUME_SHOW',
    'KOJO_DECK_BATTLE',
    'COM310',
    'KOJO_HATED_UNDRESS',
    'KOJO_NOCONSENT_UNDRESS',
    'KOJO_HATED_REFUSAL',
    'KOJO_HATED_END',
    'KOJO_HATED_COUNTER',
    'KOJO_HATED_CMDFAIL'
]

results = {fn: [] for fn in funcs_to_investigate}

for f in erb_files:
    with open(f, 'r', encoding='cp932', errors='replace') as fp:
        lines = fp.readlines()
    for idx, l in enumerate(lines):
        for fn in funcs_to_investigate:
            if fn in l and ('CALL' in l or 'TRYCALL' in l):
                context = [f'{k+1}: {lines[k].strip()}' for k in range(max(0, idx-2), min(len(lines), idx+8))]
                results[fn].append((f, idx+1, context))

for fn, occurrences in results.items():
    print(f'==================================================')
    print(f'Function: {fn} (Occurrences: {len(occurrences)})')
    print(f'==================================================')
    for f, line_no, ctx in occurrences[:3]: # show first 3
        print(f'File: {f}:{line_no}')
        for c in ctx:
            print('  ', c)
        print()
