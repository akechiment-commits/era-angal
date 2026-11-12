# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ek = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
ls = rd(ek)
for i, l in enumerate(ls):
    if l.startswith('@KOJO_JUN'):
        out.append('===== @KOJO_JUN (%d) =====' % (i+1))
        for x in ls[i:i+16]: out.append(x)
    if l.startswith('@KOJO_TEQUIP_ABLE'):
        out.append('===== @KOJO_TEQUIP_ABLE (%d) =====' % (i+1))
        for x in ls[i:i+14]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:38]
        if ('CALL LOOK_VIDEO' in l or 'TRYCALL LOOK_VIDEO' in l) and 'KOJO' not in l:
            out.append('LOOK_VIDEO caller: %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:70]))
        if 'CALL KOJO_JUN' in l and 'SHOP_ITEM' in f:
            out.append('USE_ITEM JUN call @%s | prev: %s' % (cur, ls[i-1].strip()[:60]))
open(os.path.join(ROOT, 'tools', 'probe21_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
