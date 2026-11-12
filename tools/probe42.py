# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ek = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
ls = rd(ek)
for i, l in enumerate(ls):
    if l.strip() == '@SELF_KOJO':
        out.append('===== dispatcher @SELF_KOJO (EVENT_K:%d)' % (i+1))
        j = i + 1
        while j < len(ls) and not ls[j].startswith('@'):
            out.append(ls[j]); j += 1
        break
open(os.path.join(ROOT, 'tools', 'probe42_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
