# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('tools/output/ましろ_転校生.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in mashiro_tenkousei: {len(lines)}")
for l in lines[:50]:
    print(l, end='')
