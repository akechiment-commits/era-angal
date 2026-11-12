# -*- coding: utf-8 -*-
import glob, os, sys

patterns = [
    '**/*67*.txt',
    '**/*ましろ*.txt',
    '**/*mashiro*.txt',
    'ERB/CHAR/*67*.ERB'
]

hits = set()
for pat in patterns:
    for f in glob.glob(pat, recursive=True):
        if not f.startswith('.git'):
            hits.add(f)

print(f"Total matching files for CHAR_67: {len(hits)}")
for h in sorted(hits):
    print(" ", h)
