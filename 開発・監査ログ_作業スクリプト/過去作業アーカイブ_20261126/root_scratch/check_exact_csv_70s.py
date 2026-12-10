# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    for idx, l in enumerate(f):
        for cid in [70, 71, 72, 73, 74, 75, 76, 89, 203, 204, 205]:
            cleaned = l.lstrip(';').strip()
            if cleaned.startswith(f"{cid},"):
                print(f"Line {idx+1:3d}: {repr(l.strip())}")
