# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/COMF/COMF73.ERB', 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()

for l in text.splitlines():
    if any(k in l for k in ['PRINT', 'STR:0', 'TEQUIP', '@TRAIN_MESSAGE', 'スク水', '制服']):
        print(" ", l.strip()[:80])
