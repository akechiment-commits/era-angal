# -*- coding: utf-8 -*-
import glob, re

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    text = fp.read()

funcs = re.split(r'(?m)^(?=@)', text)
print(f'Total functions in CHAR_70: {len(funcs)}')

for fn in funcs:
    lines = fn.strip().splitlines()
    if not lines: continue
    fn_name = lines[0].strip()
    
    # Ignore helper / passive / unaware functions
    if any(k in fn_name for k in ['TEQUIP', 'MESSAGE_COM', 'UNAWARE', 'TRAIN_MESSAGE']):
        continue
    
    # Check dialogs
    dialog_lines = [l for l in lines if re.search(r'PRINTFORMW?\s+[「\"]', l)]
    
    # Check if there are single-line dialogs without A = RAND:3 or without IF
    # E.g. PRINTFORMW directly without A = RAND:3
    has_rand3 = any('A = RAND:3' in l or 'RAND:3' in l for l in lines)
    has_select = any(l.strip().startswith('SELECTCASE') for l in lines)
    has_if = any(l.strip().startswith('IF ') for l in lines)
    
    # If function has dialogs but no RAND:3, or has only 1-2 dialogs
    if dialog_lines and len(dialog_lines) < 3:
        print(f'--- {fn_name} ---')
        print(f'  dialog count: {len(dialog_lines)}, has_rand3={has_rand3}, has_if={has_if}')
        for d in dialog_lines:
            print(f'    {d.strip()[:70]}')
