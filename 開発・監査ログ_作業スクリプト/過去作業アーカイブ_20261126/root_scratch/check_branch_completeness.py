# -*- coding: utf-8 -*-
import glob, re

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs = re.split(r'(?m)^(?=@)', text)

for fn in funcs:
    lines = fn.strip().splitlines()
    if not lines: continue
    fn_name = lines[0].strip()
    
    # Analyze blocks inside function
    # Check each CASE or IF block
    cur_case = None
    case_dialogs = {}
    
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('CASE ') or stripped.startswith('IF ') or stripped.startswith('ELSEIF ') or stripped.startswith('ELSE'):
            cur_case = stripped
            case_dialogs[cur_case] = []
        elif 'PRINTFORM' in stripped:
            if cur_case:
                case_dialogs[cur_case].append(stripped)
            else:
                case_dialogs['(root)'] = case_dialogs.get('(root)', []) + [stripped]
    
    for case_name, d_list in case_dialogs.items():
        # If a case has 1 or 2 dialogs instead of 3
        if 0 < len(d_list) < 3 and 'RAND' not in case_name:
            # Check if it has A = RAND:3 inside
            # E.g. len(d_list) == 1 means single dialog in that branch!
            print(f'{fn_name} -> {case_name}: {len(d_list)} dialogs')
            for d in d_list:
                print(f'    {d[:60]}')
