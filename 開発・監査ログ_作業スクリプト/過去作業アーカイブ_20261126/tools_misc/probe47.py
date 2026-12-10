# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:40]
        s = l.strip()
        if s.startswith(';'): continue
        if 'NEXTCOM:998 = ' in s and not s.endswith('= -1') and '= 0' not in s:
            out.append('SET %s @%s :%d | %s' % (os.path.basename(f), cur, i+1, s[:90]))
        if '予約' in s and ('PRINT' in s):
            out.append('UI %s @%s :%d | %s' % (os.path.basename(f), cur, i+1, s[:90]))
open(r'C:\Users\guile\era-angal\tools\probe47_out.txt', 'w', encoding='utf-8').write('\n'.join(out[:60]))
print('n:', len(out))
