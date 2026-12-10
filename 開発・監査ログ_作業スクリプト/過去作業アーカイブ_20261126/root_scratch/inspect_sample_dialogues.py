# -*- coding: utf-8 -*-
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

for cno in [1, 2, 3, 4, 38, 39, 40, 68, 69, 70, 71]:
    with open(f'scratch/sample_k{cno:02d}.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    
    dialogues = re.findall(r'PRINTFORMW 「(.*?)」', text)
    print(f"K{cno:02d}: sampled {len(dialogues)} dialogues.")
    for i, d in enumerate(dialogues[:3]):
        if not d.strip():
            print(f"  [{i}] EMPTY!")
        else:
            print(f"  [{i}] len={len(d)}, prefix={repr(d[:20])}")
