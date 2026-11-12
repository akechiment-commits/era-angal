# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
grant = re.compile(r'TALENT:(?:[A-Z0-9]+:)?(85|88|89|153)\s*=\s*1')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    b = os.path.basename(f)
    if b.startswith('CHAR_') or '_新設' in b: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:38]
        s = l.strip()
        if s.startswith(';'): continue
        if grant.search(s):
            win = '\n'.join(ls[max(0, i-10):i+1])
            prot = ('<= -100' in win) or ('> -100' in win)
            out.append('GRANT %s @%s :%d %s | %s' % (b, cur, i+1, 'PROT' if prot else 'UNPROT', s[:76]))
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', 'COMF310.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls[:30]): out.append('C310 %d %s' % (i+1, l))
open(os.path.join(ROOT, 'tools', 'audit3_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
