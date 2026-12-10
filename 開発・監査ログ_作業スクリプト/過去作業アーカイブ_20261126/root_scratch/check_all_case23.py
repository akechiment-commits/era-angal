# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/perspective_check_23_195.txt', 'r', encoding='utf-8') as f:
    text = f.read()

chars = text.split('=== K')
for c in chars[1:]:
    lines = c.splitlines()
    cno = lines[0].split()[0]
    c23_lines = []
    in_23 = False
    for l in lines[1:]:
        if 'CASE 23 ' in l:
            in_23 = True
            continue
        elif in_23 and 'CASE ' in l:
            break
        elif in_23 and l.strip().startswith('-'):
            c23_lines.append(l.strip().lstrip('- '))
    print(f"K{cno} CASE 23 ({len(c23_lines)} lines):")
    for l in c23_lines[:3]:
        print(" ", l[:60])
