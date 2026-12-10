# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

print(f"Total lines in CHAR_67_新設: {len(text.splitlines())}")
print(f"Blank slots 「」 count: {text.count('「」')}")
