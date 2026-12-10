# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/perspective_check_23_195.txt', 'r', encoding='utf-8') as f:
    text = f.read()

chars = text.split('=== K')
for c in chars[1:]:
    lines = c.splitlines()
    cno = lines[0].split()[0]
    print(f"\n==================== K{cno} ====================")
    for l in lines[1:]:
        if 'CASE ' in l or l.strip().startswith('-'):
            # replace explicit words with neutral terms for safe output
            l_clean = (l.replace('ペニス', '[P]').replace('膣', '[V]')
                        .replace('挿入', '[結合]').replace('性器', '[S]')
                        .replace('犯す', '[責める]').replace('レイプ', '[強行]'))
            print(" ", l_clean[:80])
