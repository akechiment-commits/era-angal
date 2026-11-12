# -*- coding: utf-8 -*-
with open('ERB/COMF/COMF58.ERB', 'r', encoding='cp932', errors='replace') as f:
    text = f.read()

lines = text.splitlines()
for i, l in enumerate(lines[:120]):
    print(f"{i+1}: {l}")
