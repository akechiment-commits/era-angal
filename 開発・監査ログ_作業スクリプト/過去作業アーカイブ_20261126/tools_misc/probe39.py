# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ek = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
ls = rd(ek)
for i, l in enumerate(ls):
    if l.startswith('@KOJO_MESSAGE_PLAYERCHANGE'):
        out.append('===== EVENT_K @KOJO_MESSAGE_PLAYERCHANGE (%d)' % (i+1))
        for x in ls[i:i+14]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        if 'TFLAG:13 = 99' in l:
            out.append('SET99 %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:70]))
        if 'CHAR_ENGAGE_RING_' in l and 'CALL' in l:
            out.append('--- ENGAGE %s @%s' % (os.path.basename(f), cur))
            for x in ls[max(0,i-10):i+2]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe39_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
