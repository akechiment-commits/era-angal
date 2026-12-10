# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    base = os.path.basename(f); ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@KOJO_MESSAGE_PLAYERCHANGE'):
            out.append('===== @KOJO_MESSAGE_PLAYERCHANGE (%s:%d)' % (base, i+1))
            for x in ls[i:i+16]: out.append(x)
        if l.startswith('@SELF_KOJO') and 'ADD' not in l and 'NAME' not in l:
            out.append('===== @SELF_KOJO (%s:%d)' % (base, i+1))
            for x in ls[i:i+40]: out.append(x)
        if 'CHAR_ENGAGE_RING_' in l and 'CALL' in l:
            out.append('--- ENGAGE %s:%d' % (base, i+1))
            for x in ls[max(0,i-12):i+2]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe38_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
