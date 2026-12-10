# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    base = os.path.basename(f); ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@EVENTEND'):
            out.append('===== @EVENTEND (%s:%d)' % (base, i+1))
            for x in ls[i:i+50]: out.append(x)
        if 'KOJO_USERCOM_' in l and 'CALL' in l:
            out.append('--- USERCOM call (%s:%d)' % (base, i+1))
            for x in ls[max(0,i-10):i+3]: out.append(x)
        if l.startswith('@KOJO_USERCOM'):
            out.append('===== %s (%s:%d)' % (l.strip()[:36], base, i+1))
            for x in ls[i:i+12]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe25_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('lines:', len(out))
