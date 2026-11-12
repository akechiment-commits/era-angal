# -*- coding: utf-8 -*-
import os

for root, dirs, files in os.walk('ERB'):
    for f in files:
        if f.endswith('.ERB'):
            p = os.path.join(root, f)
            with open(p, 'rb') as fp:
                txt = fp.read()
                if b'TEQUIP:92' in txt:
                    print(f"=== {p} ===")
                    lines = txt.splitlines()
                    for i, l in enumerate(lines):
                        if b'TEQUIP:92' in l:
                            for j in range(max(0, i-2), min(len(lines), i+3)):
                                try:
                                    print(f"  {j+1}: {lines[j].decode('cp932').strip()}")
                                except:
                                    print(f"  {j+1}: {lines[j]}")
                            print("  ---")
