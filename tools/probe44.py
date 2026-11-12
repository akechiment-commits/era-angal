# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
ef = glob.glob(os.path.join(ROOT, 'ERB', 'ENDING_*.ERB'))[0]
ls = rd(ef)
for name in ('@ENDING_CHECK', '@ENDING_PLAYER', '@ENDING_MARRIAGE_DEFAULT', '@ENDING_GRADUATE_DEFAULT'):
    for i, l in enumerate(ls):
        if l.strip() == name:
            out.append('===== %s (ENDING:%d)' % (name, i+1))
            j = i + 1
            while j < len(ls) and not ls[j].startswith('@'):
                out.append(ls[j]); j += 1
            break
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if '_新設' in f or 'CHAR_' in os.path.basename(f): continue
    ls2 = rd(f); cur = ''
    for i, l in enumerate(ls2):
        if l.startswith('@'): cur = l.strip()[:40]
        s = l.strip()
        if s.startswith(';'): continue
        if 'CALL ENDING_CHECK' in s or 'CALL SINGLE_ENDING' in s or 'CALL ENDING_STORY' in s:
            out.append('CALLER %s @%s | %s' % (os.path.basename(f), cur, s[:80]))
open(os.path.join(ROOT, 'tools', 'probe44_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
