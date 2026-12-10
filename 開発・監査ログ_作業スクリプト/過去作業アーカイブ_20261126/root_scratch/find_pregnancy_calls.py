# -*- coding: utf-8 -*-
import glob, os, re, sys

files = glob.glob('ERB/**/*.ERB', recursive=True)
results = []

patterns = [
    r'TRYCALL.*NINSIN',
    r'TRYCCALL.*NINSIN',
    r'CALL.*NINSIN',
    r'KOJO_.*NINSIN',
    r'KOJO_FAINT.*4',
    r'PREGNAN'
]

for f in files:
    if 'CHAR_' in f or 'TEMPLATE' in f:
        continue
    with open(f, 'rb') as fp:
        raw = fp.read().decode('cp932', errors='replace')
    lines = raw.splitlines()
    for idx, line in enumerate(lines, 1):
        for pat in patterns:
            if re.search(pat, line, re.IGNORECASE):
                results.append((f, idx, line.strip()))
                break

print(f'Total occurrences: {len(results)}')
for f, idx, line in results[:40]:
    print(f'{f}:{idx} -> {line[:90]}')
