# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f or 'CHAR_' in f: continue
    base = os.path.basename(f); ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        if 'UNDRESS' in l:
            out.append('UND %s @%s | %s' % (base, cur, l.strip()[:100]))
open(os.path.join(ROOT, 'tools', 'probe29_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
