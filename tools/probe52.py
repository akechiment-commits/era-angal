# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
CANDS = ['NEXT_PLAY_EVENTTRAIN', 'NEXT_PLAY_EVENTCOM', 'NEXT_PLAY_EVENTCOMEND', 'NEXTCOM_TYPE', 'NEXT_COM_ORDER', 'NEXT_COM_ABLE', 'KOJO_NEXT_PLAY', 'ABNOMALCOMABLE', 'SELECTCOM_TYPE']
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:38]
        s = l.strip()
        if s.startswith(';'): continue
        for c in CANDS:
            if ('CALL ' + c) in s or ('CALLFORM ' + c) in s:
                out.append('CALL %s <- %s @%s :%d | %s' % (c, os.path.basename(f), cur, i+1, s[:80]))
# section context around @KOJO_NEXT_PLAY_3 in a scaffold char file
f3 = glob.glob(os.path.join(ROOT, '**', 'CHAR_03_*_新設.ERB'), recursive=True)[0]
ls = rd(f3)
for i, l in enumerate(ls):
    if l.strip().startswith('@KOJO_NEXT_PLAY'):
        out.append('===== CHAR03 NEXT_PLAY context')
        for x in ls[max(0,i-6):i+14]: out.append(x)
        break
open(r'C:\Users\guile\era-angal\tools\probe52_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done', len(out))
