# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
f = glob.glob(os.path.join(ROOT, 'YU-SYS_*.ERB'))[0]
ls = rd(f)
out.append('YU-SYS functions:')
for l in ls:
    if l.startswith('@'): out.append('  ' + l.strip()[:50])
for ff in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    if ff == f: continue
    l2 = rd(ff); cur = ''
    for i, l in enumerate(l2):
        if l.startswith('@'): cur = l.strip()[:36]
        s = l.strip()
        if s.startswith(';'): continue
        if re.search(r'NEXTCOM(:1|:998)?\s*=', s) or 'CALL NEXT_PLAY' in s or 'CALL NEXTCOM' in s:
            out.append('REF %s @%s :%d | %s' % (os.path.basename(ff), cur, i+1, s[:90]))
open(r'C:\Users\guile\era-angal\tools\probe48_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
