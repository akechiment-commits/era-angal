# -*- coding: utf-8 -*-
import glob
import os

files = sorted(glob.glob('ERB/CHAR/*新設*.ERB'))

print(f'Starting comprehensive audit for {len(files)} files...\n')

report = []

HATED_FUNCS = [
    'KOJO_HATED_REFUSAL',
    'KOJO_HATED_ORGASM',
    'KOJO_HATED_SHOOT',
    'KOJO_HATED_MILK',
    'KOJO_HATED_LEAVE',
    'KOJO_HATED_APPOINT',
    'KOJO_HATED_MORNING',
    'KOJO_HATED_REST',
    'KOJO_HATED_TAIKI',
    'KOJO_HATED_EVENTCOM',
    'KOJO_HATED_COUNTER',
    'KOJO_HATED_FAINT',
    'KOJO_HATED_NINSIN',
    'KOJO_HATED_SELF',
    'KOJO_HATED_UNDRESS',
    'KOJO_NOCONSENT_UNDRESS',
    'KOJO_HATED_CMDFAIL'
]

CHECK_TRAILING_FUNCS = [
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

for fpath in files:
    fname = os.path.basename(fpath)
    with open(fpath, 'r', encoding='cp932', errors='replace') as fp:
        lines = fp.readlines()

    # Determine if this file is actually written or mostly scaffold
    # Count PRINTFORMW lines with text
    speech_lines = [l for l in lines if 'PRINTFORMW' in l and '「」' not in l and '「……」' not in l and not l.strip().startswith(';')]
    total_speech = len(speech_lines)
    
    # Extract functions
    funcs = {}
    cur_func = None
    for idx, l in enumerate(lines):
        if l.startswith('@'):
            cur_func = l.strip().split(',')[0].strip()
            funcs[cur_func] = []
        elif cur_func:
            funcs[cur_func].append((idx + 1, l))

    file_issues = []

    # 1. Check HATED functions
    hated_written_count = 0
    hated_empty_count = 0
    hated_partial_3branch = []
    undress_missing_2nd = []

    for hf in HATED_FUNCS:
        # find matching func in funcs
        target_fn = None
        for fn in funcs:
            if hf in fn:
                target_fn = fn
                break
        
        if not target_fn:
            file_issues.append(f'Missing function: {hf}')
            continue
        
        flines = funcs[target_fn]
        code_lines = [l for _, l in flines if not l.strip().startswith(';') and l.strip() != '']
        speech_in_func = [l for _, l in flines if 'PRINTFORMW' in l and '「」' not in l and not l.strip().startswith(';')]

        if len(speech_in_func) == 0:
            hated_empty_count += 1
        else:
            hated_written_count += 1
            # Check for partial 3-branch: A = RAND:3 but has RETURN 0 inside
            for idx_in_f, (_, l) in enumerate(flines):
                if 'RETURN 0' in l and not l.strip().startswith(';'):
                    hated_partial_3branch.append((target_fn, flines[idx_in_f][0]))
                    break

            # Check undress 2nd time
            if hf in ['KOJO_HATED_UNDRESS', 'KOJO_NOCONSENT_UNDRESS']:
                func_text = ''.join([l for _, l in flines if not l.strip().startswith(';')])
                if '1299' not in func_text or 'ELSE' not in func_text:
                    undress_missing_2nd.append(target_fn)

    # 2. Check trailing returns for written functions
    trailing_return_0 = []
    for cf in CHECK_TRAILING_FUNCS:
        target_fn = None
        for fn in funcs:
            if cf in fn:
                target_fn = fn
                break
        if not target_fn:
            continue
        
        flines = funcs[target_fn]
        speech_in_func = [l for _, l in flines if 'PRINTFORMW' in l and '「」' not in l and not l.strip().startswith(';')]
        if len(speech_in_func) > 0: # only check if actually written!
            # get last return
            rets = [(line_no, l.strip()) for line_no, l in flines if l.strip().startswith('RETURN ')]
            if rets and rets[-1][1] == 'RETURN 0':
                trailing_return_0.append((target_fn, rets[-1][0]))

    # 3. Check for disabled RETURN 0 in casino
    casino_gate = []
    for fn in funcs:
        if 'KOJO_CASINO_SACRIFICE' in fn:
            flines = funcs[fn]
            for idx_in_f, (line_no, l) in enumerate(flines):
                if 'RETURN 0' in l and not l.strip().startswith(';'):
                    # check if next lines have PRINTFORMW
                    remaining_speech = [sl for _, sl in flines[idx_in_f+1:] if 'PRINTFORMW' in sl and not sl.strip().startswith(';')]
                    if remaining_speech:
                        casino_gate.append((fn, line_no))

    if total_speech > 100: # Actually written / in-progress character
        report.append({
            'file': fname,
            'total_speech': total_speech,
            'hated_written': hated_written_count,
            'hated_empty': hated_empty_count,
            'hated_partial_3branch': hated_partial_3branch,
            'undress_missing_2nd': undress_missing_2nd,
            'trailing_return_0': trailing_return_0,
            'casino_gate': casino_gate,
            'other_issues': file_issues
        })

print(f'Audited {len(report)} written/active character files.\n')
for r in report:
    print(f"=== {r['file']} (Speech lines: {r['total_speech']}) ===")
    print(f"  Hated: {r['hated_written']} written, {r['hated_empty']} empty")
    if r['hated_empty'] > 0:
        print(f"  [!] HATED FUNCTIONS COMPLETELY EMPTY: {r['hated_empty']} functions")
    if r['hated_partial_3branch']:
        print(f"  [!] HATED PARTIAL 3-BRANCH (RETURN 0 inside): {r['hated_partial_3branch']}")
    if r['undress_missing_2nd']:
        print(f"  [!] UNDRESS MISSING 2ND TIME (CFLAG:1299): {r['undress_missing_2nd']}")
    if r['trailing_return_0']:
        print(f"  [!] TRAILING RETURN 0 IN WRITTEN FUNCS: {r['trailing_return_0']}")
    if r['casino_gate']:
        print(f"  [!] CASINO GATED BY EARLY RETURN 0: {r['casino_gate']}")
    if r['other_issues']:
        print(f"  [!] OTHER: {r['other_issues']}")
    print()
