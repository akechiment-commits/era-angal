
import os, glob

with open('scratch/extracted_rules_summary.txt', 'w', encoding='utf-8') as fo:
    for p in sorted(glob.glob('scratch/*.utf8.txt')):
        base = os.path.basename(p)
        fo.write(f'\n\n=== FILE: {base} ===\n')
        with open(p, 'r', encoding='utf-8') as fi:
            fo.write(fi.read())
