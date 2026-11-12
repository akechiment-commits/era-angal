# -*- coding: utf-8 -*-
import sys

with open('ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

lines = text.splitlines()
for idx, l in enumerate(lines, 1):
    if 'KOJO_NINSIN' in l or 'KOJO_HATED_NINSIN' in l:
        print(f"Template line {idx}: {l}")
        for j in range(idx, min(len(lines), idx+30)):
            print(f"   {j}: {lines[j-1]}")
        break
