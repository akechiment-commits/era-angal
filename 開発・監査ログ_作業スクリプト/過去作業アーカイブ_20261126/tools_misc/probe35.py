# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', 'USERCOM_*.ERB')):
    ls = rd(f)
    out.append('===== USERCOM 340-432 =====')
    for x in ls[339:432]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    for i, l in enumerate(rd(f)):
        if '1299' in l and 'CFLAG' in l:
            out.append('CFLAG1299 %s:%d | %s' % (os.path.basename(f), i+1, l.strip()[:80]))
open(os.path.join(ROOT, 'tools', 'probe35_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
