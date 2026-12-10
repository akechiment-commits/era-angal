# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', 'USERCOM_*.ERB')):
    ls = rd(f)
    out.append('===== USERCOM 430-560 =====')
    for x in ls[429:560]: out.append(x)
used = set()
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    for l in rd(f):
        for m in re.finditer(r'CFLAG:(?:TARGET:|ASSI:|MASTER:|COUNT:|A:|MOM:)?(\d{3,})', l):
            used.add(int(m.group(1)))
hi = sorted(n for n in used if n >= 900)
out.append('CFLAG indices >=900 used: %s' % hi)
open(os.path.join(ROOT, 'tools', 'probe34_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
