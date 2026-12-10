# -*- coding: utf-8 -*-
with open('ERB/COMF/COMF6.ERB', 'rb') as f:
    lines = f.readlines()

for i in range(200, 270):
    if i < len(lines):
        print(f"{i+1}: {lines[i].decode('cp932', errors='replace').rstrip()}")
