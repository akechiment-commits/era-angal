# -*- coding: utf-8 -*-
import glob, os

for num in [67, 69, 72]:
    print(f"=== Character {num} ===")
    files = glob.glob(f'**/*{num}*', recursive=True)
    for f in files:
        if ('CHAR' in f or '設定' in f or 'Chara' in f) and not f.startswith('.git'):
            print(" ", f)
