# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    rel = os.path.relpath(f, ROOT)
    if rel.startswith('ERB\\CHAR') or 'KOUJO' in rel: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:38]
        if 'LOOK_VIDEO' in l:
            out.append('LV %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:90]))
        if 'ビデオ' in l and ('CALL' in l or 'PRINTL [' in l or 'PRINTFORML [' in l) and 'EVENT_K' not in rel:
            out.append('VIDEO %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:90]))
open(os.path.join(ROOT, 'tools', 'probe23_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
