# -*- coding: utf-8 -*-
import glob, sys

files = glob.glob('ERB/CHAR/CHAR_*.ERB')
hits = []
for f in files:
    with open(f, 'rb') as fp:
        raw = fp.read().decode('cp932', errors='replace')
    if 'KOJO_NINSIN' in raw:
        hits.append(f)

print(f"Files defining KOJO_NINSIN: {len(hits)}")
for h in hits[:15]:
    print(" ", h)
