# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    lines = f.read().decode('cp932').splitlines()

# Let's count empty slots in each function block
funcs = []
cur_func = "(header)"
cur_blanks = 0

for idx, l in enumerate(lines, 1):
    if l.startswith('@'):
        funcs.append((cur_func, cur_blanks))
        cur_func = l.split()[0]
        cur_blanks = 0
    if '「」' in l:
        cur_blanks += 1

funcs.append((cur_func, cur_blanks))

print(f"{'Function':<45} {'Empty Slots':<10}")
print("-" * 55)
for f_name, b_cnt in funcs:
    if b_cnt > 0:
        print(f"{f_name:<45} {b_cnt:<10}")
