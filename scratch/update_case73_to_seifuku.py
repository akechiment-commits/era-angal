# -*- coding: utf-8 -*-
"""
Update CASE 73 definition to '制服プレイ'.
1. CSV/TRAIN.CSV
2. ERB/COMF/COMF73.ERB
3. All CHAR and KOUJO template headers for CASE 73
"""
import glob
import re

# 1. Update CSV/TRAIN.CSV
with open('CSV/TRAIN.CSV', 'r', encoding='cp932') as f:
    lines = f.readlines()
new_lines = []
for l in lines:
    if l.strip().startswith(';73,') or l.strip().startswith('73,'):
        new_lines.append('73,制服プレイ\r\n')
    else:
        new_lines.append(l if l.endswith('\r\n') else l.rstrip('\r\n') + '\r\n')
with open('CSV/TRAIN.CSV', 'wb') as f:
    f.writelines([l.encode('cp932') for l in new_lines])

# 2. Update ERB/COMF/COMF73.ERB
with open('ERB/COMF/COMF73.ERB', 'r', encoding='cp932') as f:
    text = f.read()
text = text.replace('スク水プレイ', '制服プレイ')
text = text.replace('スク水', '制服')
text = text.replace('スクール水着', '制服')
with open('ERB/COMF/COMF73.ERB', 'wb') as f:
    f.write(text.encode('cp932'))

# 3. Update headers in all CHAR and KOUJO files
pattern = re.compile(r'(\tCASE 73\t;)[^\r\n]*')
def update_headers(fpath):
    with open(fpath, 'r', encoding='cp932') as f:
        c = f.read()
    c = pattern.sub(r'\1制服プレイ', c)
    with open(fpath, 'wb') as f:
        f.write(c.encode('cp932'))

for fp in glob.glob('ERB/CHAR/CHAR_*_新設.ERB') + glob.glob('ERB/KOUJO/*TEMPLATE*.ERB'):
    update_headers(fp)

print("OK")
