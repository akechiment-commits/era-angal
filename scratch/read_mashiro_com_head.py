# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/CHAR/CHAR_67_日滝ましろ_COM.ERB', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

for l in text.splitlines()[:50]:
    print(l)
