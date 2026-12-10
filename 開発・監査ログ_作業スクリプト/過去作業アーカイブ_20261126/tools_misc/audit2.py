# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
def body(fpat, name, n=40):
    for f in glob.glob(os.path.join(ROOT, 'ERB', fpat)):
        ls = rd(f)
        for i, l in enumerate(ls):
            if l.strip().startswith(name):
                out.append('===== %s (%s:%d)' % (name, os.path.basename(f), i+1))
                for x in ls[i:i+n]: out.append(x)
                return
    out.append('NOT FOUND ' + name)
body('SCHOOL_EVENT_*.ERB', '@SPORTS_FESTIVAL', 22)
body('STAGE_*.ERB', '@TAKE_EXAM', 22)
body('COMF310.ERB', '@COM310', 26)
body('COMF310.ERB', '@COM_ABLE310', 12)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if 'CHAR_' in os.path.basename(f) or '_新設' in f: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        s = l.strip()
        if s.startswith(';'): continue
        for nm in ('COSTUME_SHOW', 'COSTUME_PLAY_SHOW', 'DATE_DATE', 'PUSH_OVER', 'KOJO_TAIKI_CHECK'):
            if ('CALL ' + nm) in s or s.startswith('CALL ' + nm) or ('CALLFORM ' + nm) in s:
                out.append('CALLER %s @%s | %s' % (os.path.basename(f), cur, s[:80]))
body('COMMON_*.ERB', '@PUSH_OVER', 46)
body('SYSTEM_*.ERB', '@KOJO_TAIKI_CHECK', 30)
open(os.path.join(ROOT, 'tools', 'audit2_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
