# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

cur_func = None
func_info = {}
for i, line in enumerate(lines):
    if line.startswith('@'):
        cur_func = line.split()[0].rstrip(',')
        func_info[cur_func] = {'start': i, 'cases': [], 'blanks': 0}
    elif cur_func and ('KOJO_HATED' in cur_func or cur_func in ['@KOJO_NOCONSENT_UNDRESS_K67', '@KOJO_MEMORY_ERASE_K67']):
        if line.strip().startswith('CASE '):
            func_info[cur_func]['cases'].append(line.strip())
        if '「」' in line:
            func_info[cur_func]['blanks'] += 1

for fn, d in func_info.items():
    if d['blanks'] > 0:
        print(f"{fn} (line {d['start']}): {d['blanks']} blanks, cases: {d['cases']}")
