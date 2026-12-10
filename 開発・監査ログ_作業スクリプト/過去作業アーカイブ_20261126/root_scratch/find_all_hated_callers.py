# -*- coding: utf-8 -*-
import glob, re, sys

files = glob.glob('ERB/**/*.ERB', recursive=True)
hated_calls = {}

for f in files:
    if 'TEMPLATE' in f or 'CHAR_' in f:
        continue
    with open(f, 'rb') as fp:
        raw = fp.read().decode('cp932', errors='replace')
    lines = raw.splitlines()
    for idx, line in enumerate(lines, 1):
        m = re.findall(r'KOJO_HATED_[A-Z0-9_]+', line)
        for h in m:
            if h not in hated_calls:
                hated_calls[h] = []
            hated_calls[h].append((f, idx, line.strip()))

print(f"Total distinct KOJO_HATED caller functions: {len(hated_calls)}")
for k, callers in sorted(hated_calls.items()):
    print(f"\n[{k}] ({len(callers)} calls):")
    for c in callers[:3]:
        print(f"   {c[0]}:{c[1]} -> {c[2][:80]}")
