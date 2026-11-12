# -*- coding: utf-8 -*-
with open('ERB/TRACHECK_調教チェック.ERB', 'rb') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if b'TEQUIP:92' in l:
        for j in range(max(0, i-3), min(len(lines), i+8)):
            try:
                print(f"{j+1}: {lines[j].decode('cp932').strip()}")
            except:
                print(f"{j+1}: {lines[j]}")
        print("---")
