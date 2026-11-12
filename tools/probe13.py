# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# (1) Kanae PALAMCNG head
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@KOJO_MESSAGE_PALAMCNG_1') or l.startswith('@KOJO_MESSAGE_PALAMCNG_K1'):
            out.append('===== PALAMCNG_K1 (%s:%d) =====' % (os.path.basename(f), i+1))
            for x in ls[i:i+26]: out.append(x)
            break
# (2) SHOOT: TFLAG:13 = E context
f = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_SHOOT_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if 'TFLAG:13 = E' in l:
        out.append('===== SHOOT TFLAG:13=E (%d) =====' % (i+1))
        for x in ls[max(0,i-30):i+8]: out.append(x)
# (3) funyu dispatch
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:40]
        if '噴乳' in l and ('NOWEX' in l or 'TFLAG' in l or 'KOJO' in l):
            out.append('FUNYU %s:%d %s | %s' % (os.path.basename(f), i+1, cur, l.strip()[:95]))
open(os.path.join(ROOT, 'tools', 'probe13_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
