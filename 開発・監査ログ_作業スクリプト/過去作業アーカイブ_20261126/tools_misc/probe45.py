# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ef = glob.glob(os.path.join(ROOT, 'ERB', 'ENDING_*.ERB'))[0]
ls = rd(ef)
for name in ('@EXECUTE_PARTNER_ENDING', '@EXECUTE_HAREM_ENDING'):
    for i, l in enumerate(ls):
        if l.strip().startswith(name):
            out.append('===== %s (ENDING:%d)' % (name, i+1))
            j = i + 1
            while j < len(ls) and not ls[j].startswith('@'):
                out.append(ls[j]); j += 1
            break
open(os.path.join(ROOT, 'tools', 'probe45_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
