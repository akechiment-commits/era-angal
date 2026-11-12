# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('tools/era_angal_work/misc/CHAR_67_日滝ましろ_設定.txt', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

lines = text.splitlines()
print(f"Total lines in CHAR_67 settings: {len(lines)}")
for l in lines[:45]:
    print(l)
