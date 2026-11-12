# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/CHAR/CHAR_67_日滝ましろ_COM.ERB', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

lines = text.splitlines()
print(f"Total lines in CHAR_67_COM: {len(lines)}")
# Look for sample commands, e.g. COM0 (愛撫), COM301 (会話), COM303 (スキンシップ)
targets = ['CASE 0', 'CASE 301', 'CASE 303', 'CASE 20', 'CASE 323']
for idx, l in enumerate(lines, 1):
    for t in targets:
        if t in l:
            print(f"=== Line {idx}: {l.strip()} ===")
            for j in range(idx, min(len(lines), idx+15)):
                print(f"   {lines[j-1].strip()[:90]}")
            break
