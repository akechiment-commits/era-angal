# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@SELF_KOJO') and 'ADD' not in l and 'MAEKOJO' not in l:
            out.append('===== @SELF_KOJO (%s:%d)' % (os.path.basename(f), i+1))
            for x in ls[i:i+80]: out.append(x)
            break
open(os.path.join(ROOT, 'tools', 'probe41_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
