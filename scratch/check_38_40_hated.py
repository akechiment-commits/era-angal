# -*- coding: utf-8 -*-
import glob

for p in ['CHAR_38', 'CHAR_39', 'CHAR_40']:
    f = glob.glob(f'ERB/CHAR/{p}_*_新設.ERB')[0]
    with open(f, 'r', encoding='cp932') as fp:
        lines = fp.readlines()
    ret0_hated = []
    cur_fn = ''
    for i, line in enumerate(lines, 1):
        if line.strip().startswith('@'):
            cur_fn = line.strip().split()[0]
        if 'HATED' in cur_fn or 'NOCONSENT' in cur_fn:
            if line.strip() == 'RETURN 0':
                ret0_hated.append((i, cur_fn))
    print(f'{p}: {len(ret0_hated)} RETURN 0 in hated funcs')
    for lno, fn in ret0_hated:
        print(f'  line {lno}: {fn}')
