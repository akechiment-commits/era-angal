# -*- coding: utf-8 -*-
import glob
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

char_files = sorted(glob.glob('ERB/CHAR/CHAR_*.ERB'))
print(f'Total CHAR_*.ERB files: {len(char_files)}')

assi_chars = []
for fpath in char_files:
    with open(fpath, 'r', encoding='cp932', errors='ignore') as f:
        content = f.read()
    if '@KOJO_ASSI_COM' in content:
        # count cases
        m = re.search(r'@KOJO_ASSI_COM.*?(?=@KOJO_|\Z)', content, re.DOTALL)
        if m:
            block = m.group(0)
            cases = re.findall(r'CASE\s+(\d+)', block)
            # count empty slots 「」
            empty = len(re.findall(r'「」', block))
            assi_chars.append((fpath, len(cases), empty))

print(f'Files with @KOJO_ASSI_COM: {len(assi_chars)}')
for fpath, cnt, empty in assi_chars:
    print(f'  {fpath}: {cnt} cases, {empty} empty slots')
