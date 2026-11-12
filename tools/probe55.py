# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
f = glob.glob(os.path.join(ROOT, 'CHAR', 'CHAR_03_*_新設.ERB'))[0]
ls = open(f, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
cur = None; stats = {}
for l in ls:
    if l.startswith('@'):
        cur = l.strip().split('(')[0]; stats[cur] = [0, 0]
    s = l.strip()
    if cur:
        if '「」' in s: stats[cur][0] += 1
        if 'PRINTFORM' in s and '「' in s and '「」' not in s and '書き方' not in s: stats[cur][1] += 1
for k, v in stats.items():
    out.append('%s empty=%d filled=%d' % (k, v[0], v[1]))
out.append('total functions: %d' % len(stats))
open(r'C:\Users\guile\era-angal\tools\probe55_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done')
