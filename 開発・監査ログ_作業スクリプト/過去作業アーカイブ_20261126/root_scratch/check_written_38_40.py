# -*- coding: utf-8 -*-
import glob, re

for p in ['CHAR_38', 'CHAR_39', 'CHAR_40']:
    f = glob.glob(f'ERB/CHAR/{p}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        text = fp.read()
    # Check dialogs in each function
    funcs = re.split(r'(?m)^(?=@)', text)
    written_funcs = []
    for fn in funcs:
        lines = fn.strip().splitlines()
        if not lines: continue
        fn_name = lines[0].strip()
        # Find PRINTFORMW 「(not empty)」
        non_empty = [l for l in lines if re.search(r'PRINTFORMW?\s+[「\"][^」\"]+[」\"]', l)]
        if non_empty:
            written_funcs.append((fn_name, len(non_empty)))
    print(f'=== {p} written funcs ({len(written_funcs)}) ===')
    for fn_name, cnt in written_funcs:
        print(f'  {fn_name}: {cnt} dialogs')
