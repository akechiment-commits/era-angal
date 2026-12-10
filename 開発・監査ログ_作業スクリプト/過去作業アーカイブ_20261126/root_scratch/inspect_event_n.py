# -*- coding: utf-8 -*-
import sys

with open('ERB/EVENT_N_妊娠イベント.ERB', 'rb') as f:
    text = f.read().decode('cp932', errors='replace')

lines = text.splitlines()
print(f"Total lines in EVENT_N: {len(lines)}")

targets = ['TFLAG:13 =', 'KOJO', 'SELF_KOJO']
for idx, l in enumerate(lines, 1):
    for t in targets:
        if t in l:
            print(f"{idx}: {l.strip()[:100]}")
            break
