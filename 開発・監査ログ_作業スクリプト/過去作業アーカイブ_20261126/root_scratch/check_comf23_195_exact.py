# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

print("=== COMF23.ERB ===")
with open('ERB/COMF/COMF23.ERB', 'r', encoding='cp932') as f:
    for idx, line in enumerate(f):
        if idx < 60:
            print(f"{idx+1:2d}: {line.rstrip()}")

print("\n=== COMF195.ERB ===")
with open('ERB/COMF/COMF195.ERB', 'r', encoding='cp932') as f:
    for idx, line in enumerate(f):
        if idx < 60:
            print(f"{idx+1:2d}: {line.rstrip()}")
