# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# 1) MEMORY_ERASE defs
n = 0; sample = []
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.strip().startswith('@KOJO_MEMORY_ERASE_K'):
            n += 1
            if 'K1' in l and not sample:
                sample = ls[i:i+10]
out.append('MEMORY_ERASE defs: %d' % n)
out += sample
# 2) HATED defs outside _new files
seen = set()
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    if '_新設' in f: continue
    for l in rd(f):
        m = re.match(r'^@([A-Z_0-9]*HATED[A-Z_0-9]*)', l.strip())
        if m: seen.add(m.group(1))
out.append('HATED defs outside new files: %s' % sorted(seen)[:20])
# 3) char3 HATED_COM structure
f3 = glob.glob(os.path.join(ROOT, 'CHAR', 'CHAR_03_*_新設.ERB'))
if not f3: f3 = glob.glob(os.path.join(ROOT, '**', 'CHAR_03_*_新設.ERB'), recursive=True)
ls = rd(f3[0])
for i, l in enumerate(ls):
    if l.strip().startswith('@KOJO_HATED_COM_K3'):
        out.append('===== CHAR03 @KOJO_HATED_COM_K3 (:%d)' % (i+1))
        for x in ls[i:i+40]: out.append(x)
        break
open(r'C:\Users\guile\era-angal\tools\probe46_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done', len(out))
