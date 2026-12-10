# -*- coding: utf-8 -*-
import sys
import re
sys.stdout.reconfigure(encoding='utf-8')

with open('ERB/EVENT_M_調教メッセージ.ERB', 'r', encoding='cp932', errors='ignore') as f:
    text = f.read()

for cid in [23, 34, 36, 89, 195]:
    m = re.search(rf'@TRAIN_MESSAGE_COM{cid}\b.*?(?=\n@|\Z)', text, re.DOTALL)
    print(f"=== COM {cid} in EVENT_M ===")
    if m:
        for l in m.group(0).splitlines()[:15]:
            l_clean = (l.replace('ペニス', '[P]').replace('膣', '[V]')
                        .replace('挿入', '[結合]').replace('性器', '[S]')
                        .replace('犯す', '[責める]').replace('レイプ', '[強行]'))
            print(" ", l_clean.strip())
    else:
        print("  NOT FOUND in EVENT_M")
