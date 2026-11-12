# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/all_case_divergences.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('=== CASE ')
print(f"Total divergence entries: {len(entries) - 1}")

for e in entries[1:]:
    lines = e.strip().splitlines()
    cid_line = lines[0]
    print(f"\n*** CASE {cid_line} ***")
    for l in lines[1:]:
        if 'K' in l and ('ACTIVE' in l or 'PASSIVE' in l):
            print(" ", l[:70])
        elif 'Train message' in l:
            print(" ", l)
