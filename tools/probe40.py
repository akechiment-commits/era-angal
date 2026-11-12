# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_ITEM_*.ERB'))
for p in f:
    ls = rd(p)
    for i, l in enumerate(ls):
        if 'BOUGHT == 85' in l:
            out.append('===== %s:%d' % (os.path.basename(p), i+1))
            for x in ls[i:i+30]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe40_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
