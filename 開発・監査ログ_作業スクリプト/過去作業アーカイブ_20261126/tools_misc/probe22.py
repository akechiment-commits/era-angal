# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ek = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
ls = rd(ek)
for i, l in enumerate(ls):
    if l.startswith('@KOJO_JUN'):
        out.append('===== @KOJO_JUN full =====')
        for x in ls[i:i+30]: out.append(x)
    if 'TEQUIP_ABLE' in l:
        out.append('TEQUIP line %d: %s' % (i+1, l.strip()[:100]))
        for x in ls[max(0,i-6):i+3]: out.append('   ' + x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:38]
        if 'LOOK_VIDEO' in l and not l.startswith('@LOOK_VIDEO') and 'KOJO_K' not in l and 'LOOK_VIDEO_KOJO関係' not in l:
            out.append('LOOK_VIDEO %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:90]))
open(os.path.join(ROOT, 'tools', 'probe22_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
