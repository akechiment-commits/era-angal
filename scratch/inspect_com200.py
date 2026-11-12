# -*- coding: utf-8 -*-
with open('ERB/COMF/COMF200.ERB', 'rb') as f:
    text = f.read()

lines = text.splitlines()
for i, l in enumerate(lines):
    if b'EXP:40' in l or b'TALENT:MASTER' in l:
        for j in range(max(0, i-4), min(len(lines), i+6)):
            print(f"{j+1}: {lines[j].decode('cp932', errors='replace').rstrip()}")
        print("---")
