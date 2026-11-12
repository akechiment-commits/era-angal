# -*- coding: utf-8 -*-
with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'r', encoding='cp932') as fp:
    lines = fp.readlines()

cur_fn = ''
ret0_list = []
for i, line in enumerate(lines, 1):
    if line.strip().startswith('@'):
        cur_fn = line.strip().split()[0]
    if line.strip().startswith('RETURN 0'):
        ret0_list.append((i, cur_fn, line.strip()))

print(f'Total RETURN 0 in template: {len(ret0_list)}')
for lno, fn, txt in ret0_list:
    print(f'Line {lno:5d} [{fn}]: {txt}')
