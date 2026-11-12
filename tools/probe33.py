# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', 'USERCOM_*.ERB')):
    ls = rd(f)
    out.append('===== USERCOM 560-740 =====')
    for x in ls[559:740]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe33_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
