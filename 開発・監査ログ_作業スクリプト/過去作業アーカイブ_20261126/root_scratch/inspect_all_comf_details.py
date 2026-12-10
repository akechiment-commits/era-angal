# -*- coding: utf-8 -*-
import glob
import re
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

investigate_cids = [
    20, 21, 22, 23, 24, 25, 26, 27, 28, 29,
    30, 31, 32, 33, 34, 35, 36, 37, 38, 39,
    4, 62, 64, 66, 67, 68, 69,
    57, 70, 71, 72, 73, 74, 78, 79,
    81, 82, 83, 87, 88, 89, 93,
    110, 160, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205,
    255, 256, 257, 381
]

for cid in investigate_cids:
    comf_path = f'ERB/COMF/COMF{cid}.ERB'
    if not os.path.exists(comf_path):
        print(f'COMF{cid}.ERB NOT FOUND')
        continue
    with open(comf_path, 'r', encoding='cp932', errors='replace') as f:
        content = f.read()
    
    # Extract comment lines near top
    top_comments = []
    for line in content.splitlines()[:25]:
        line = line.strip()
        if line.startswith(';') and not '====' in line and not '【重要】' in line and not '成人' in line:
            top_comments.append(line)
        elif line.startswith('PRINTL ') or line.startswith('STR:0 ='):
            top_comments.append(line)
            
    # Also check TRAIN_MESSAGE_COM in EVENT_M
    # We will print summary
    print(f'=== COMF {cid} ===')
    for c in top_comments[:5]:
        print('  ', c)
