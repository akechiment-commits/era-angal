# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/COMF/COMF89.ERB', 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()

print("=== COMF89.ERB ===")
for l in text.splitlines()[:30]:
    if any(k in l for k in ['PRINT', ';', 'STR:0']):
        print(l.strip()[:80])
