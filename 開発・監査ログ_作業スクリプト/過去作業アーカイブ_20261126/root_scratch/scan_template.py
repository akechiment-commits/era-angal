# -*- coding: utf-8 -*-
import glob

f_tpl = 'ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB'

with open(f_tpl, 'r', encoding='cp932') as fp:
    lines = fp.readlines()

print('=== Scanning KOUJO_TEMPLATE_新設場面編.ERB ===')
cur_func = None
func_rets = {}
for idx, l in enumerate(lines):
    if l.startswith('@'):
        cur_func = l.strip().split(',')[0].strip()
        func_rets[cur_func] = []
    elif cur_func and l.strip().startswith('RETURN '):
        func_rets[cur_func].append((idx+1, l.strip()))

for fn, rets in func_rets.items():
    if not rets:
        print(f'{fn}: NO RETURN!')
    else:
        last = rets[-1]
        print(f'{fn}: last return is {last[1]} at line {last[0]} (total returns in func: {len(rets)})')
