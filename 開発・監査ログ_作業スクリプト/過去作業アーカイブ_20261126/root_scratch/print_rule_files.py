
import os, glob

for p in glob.glob('scratch/*.utf8.txt'):
    base = os.path.basename(p)
    if 'RULES' in base or '視点' in base or '手引' in base or '手順' in base:
        print(f'=== {base} ===')
        with open(p, 'r', encoding='utf-8') as f:
            for l in f:
                if any(k in l for k in ['視点', '話者', 'COM', 'RETURN', '押し倒し', 'HATED', '嫌悪', '療養', 'ルール', '規約']):
                    print(l.rstrip()[:120])
