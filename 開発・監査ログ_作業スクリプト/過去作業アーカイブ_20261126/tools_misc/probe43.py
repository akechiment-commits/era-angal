# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f or 'CHAR_' in os.path.basename(f): continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:44]
        if 'SINGLE_ENDING' in l and ('CALL' in l or l.startswith('@SINGLE')):
            out.append('SE %s @%s | %s' % (os.path.basename(f), cur, l.strip()[:80]))
        if 'エンディングコマンド' in l or ('@ENDING' in l and l.startswith('@')):
            out.append('END %s | %s' % (os.path.basename(f), l.strip()[:90]))
open(os.path.join(ROOT, 'tools', 'probe43_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
