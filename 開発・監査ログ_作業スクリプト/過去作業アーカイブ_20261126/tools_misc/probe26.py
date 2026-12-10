# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f: continue
    base = os.path.basename(f); ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        if l.startswith('@KOJO_EVENT_COM'):
            out.append('===== @KOJO_EVENT_COM (%s:%d)' % (base, i+1))
            for x in ls[i:i+14]: out.append(x)
        if 'KOJO_FAINT_K' in l and 'CALL' in l:
            out.append('FAINTSITE %s @%s | %s' % (base, cur, l.strip()[:100]))
        if 'CHAR_UNDRESS_' in l and 'CALL' in l:
            out.append('--- UNDRESS %s @%s' % (base, cur))
            for x in ls[max(0,i-5):i+3]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe26_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('lines:', len(out))
