# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/CHAR/CHAR_67_日滝ましろ.ERB', 'rb') as f:
    text = f.read().decode('cp932')

for l in text.splitlines()[:35]:
    print(l)
