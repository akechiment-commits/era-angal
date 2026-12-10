# -*- coding: utf-8 -*-
with open('CSV/Tequip.csv', 'rb') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    # 行番号
    print(f"{i+1:3d}: {l}")
