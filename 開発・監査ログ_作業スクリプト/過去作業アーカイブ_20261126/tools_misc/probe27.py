# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f: continue
    base = os.path.basename(f); ls = rd(f)
    for i, l in enumerate(ls):
        if 'KOJO_FAINT_K' in l and 'CALL' in l and 'AFTERTRA' not in base:
            out.append('--- %s:%d' % (base, i+1))
            for x in ls[max(0,i-3):i+2]: out.append(repr(x))
open(os.path.join(ROOT, 'tools', 'probe27_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
