# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/inspect_suspicious_blocks.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('\n\n')

for e in entries:
    lines = e.strip().splitlines()
    if not lines:
        continue
    header = lines[0]
    samples = lines[1:]
    sample_str = samples[0] if samples else 'NO_SAMPLE'
    print(f"{header} -> {sample_str[:50]}")
