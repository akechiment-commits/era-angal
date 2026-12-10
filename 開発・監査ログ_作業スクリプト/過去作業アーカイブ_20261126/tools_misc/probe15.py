# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if l.startswith('@CHANGE_TARGET'):
        out.append('===== @CHANGE_TARGET rest =====')
        for x in ls[i+70:i+150]: out.append(x)
        break
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:40]
        for name in ('CHAR_SESSION_END_', 'CHAR_FIRST_PARTNER_', 'CHAR_MORNING_GREETING_', 'CHAR_REST_'):
            if name in l and ('CALL' in l):
                out.append('CALLSITE %s %s:%d %s | %s' % (name, os.path.basename(f), i+1, cur, l.strip()[:90]))
open(os.path.join(ROOT, 'tools', 'probe15_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
