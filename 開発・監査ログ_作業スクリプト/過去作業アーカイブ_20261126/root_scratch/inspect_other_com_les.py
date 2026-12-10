# -*- coding: utf-8 -*-
import glob

def check_com(path):
    with open(path, 'rb') as f:
        text = f.read()
    print(f"=== {path} ===")
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if b'EXP:40' in l or b'EXPNAME:40' in l or b'EXP:41' in l:
            for j in range(max(0, i-3), min(len(lines), i+6)):
                try:
                    print(f"  {j+1}: {lines[j].decode('cp932').strip()}")
                except:
                    print(f"  {j+1}: {lines[j]}")
            print("  ---")

for p in ['ERB/COMF/COMF0.ERB', 'ERB/COMF/COMF1.ERB', 'ERB/COMF/COMF2.ERB', 'ERB/COMF/COMF5.ERB', 'ERB/COMF/COMF60.ERB', 'ERB/COMF/COMF120.ERB']:
    check_com(p)
