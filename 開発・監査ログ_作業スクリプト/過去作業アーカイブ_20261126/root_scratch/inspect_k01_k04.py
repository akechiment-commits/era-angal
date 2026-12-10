# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/role_inspection_all_chars.txt', 'r', encoding='utf-8') as f:
    text = f.read()

chars_data = text.split('=== K')

for c_block in chars_data[1:]:
    lines = c_block.splitlines()
    cno = int(lines[0].split()[0])
    if cno in [1, 2, 3, 4, 38, 40, 71]:
        print(f"=== K{cno:02d} Sample Checks ===")
        for l in lines:
            if any(f'CASE  {cid}' in l or f'CASE {cid}' in l for cid in [23, 66, 67, 78, 79]):
                print(l)
            elif l.strip().startswith('-') and any(keyword in l for keyword in ['搾', '出ない', '足', '二本', '二人', '逆']):
                print(' ', l[:70])
