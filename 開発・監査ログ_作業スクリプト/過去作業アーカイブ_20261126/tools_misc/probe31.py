# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# COM391 full head + name
for f in glob.glob(os.path.join(ROOT, 'ERB', 'COMF391.ERB')):
    ls = rd(f)
    out.append('===== COMF391 (first 60) =====')
    for x in ls[:60]: out.append(x)
# command name source: search COMNAME / name assignments mentioning 391 or 脱
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) + glob.glob(os.path.join(ROOT, 'CSV', '*.csv')):
    ls = rd(f)
    for i, l in enumerate(ls):
        if ('391' in l and ('NAME' in l or '名前' in l)) or ('脱がす' in l) or ('脱衣' in l and 'CALL' not in l):
            out.append('NAME? %s:%d | %s' % (os.path.basename(f), i+1, l.strip()[:90]))
open(os.path.join(ROOT, 'tools', 'probe31_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
