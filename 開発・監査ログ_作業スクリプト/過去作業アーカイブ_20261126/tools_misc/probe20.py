# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_*.ERB'))
for ff in f:
    ls = rd(ff)
    for i, l in enumerate(ls):
        if l.startswith('@SELECT_ASSI'):
            out.append('===== @SELECT_ASSI (%s:%d) =====' % (os.path.basename(ff), i+1))
            j = i + 1
            while j < len(ls) and not (ls[j].startswith('@') and len(ls[j]) > 1):
                out.append(ls[j]); j += 1
            break
open(os.path.join(ROOT, 'tools', 'probe20_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('lines:', len(out))
