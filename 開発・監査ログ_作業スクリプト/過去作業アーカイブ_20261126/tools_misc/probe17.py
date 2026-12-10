# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# 1) find the farewell line's home: search for 交代 in CHAR_28 files and any file defining it
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()
        if '交代なんやね' in l or ('パートナー、交代' in l and 'PRINT' in l):
            out.append('FAREWELL-LINE %s:%d in %s | %s' % (os.path.basename(f), i+1, cur, l.strip()[:80]))
# 2) full @CHANGE_TARGET (to next @)
for f in glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_*.ERB')):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@CHANGE_TARGET'):
            out.append('===== @CHANGE_TARGET FULL (%s:%d) =====' % (os.path.basename(f), i+1))
            for x in ls[i:]:
                out.append(x)
                if x.startswith('@') and x is not l and len(out) > 3 and x != l:
                    break
            out.pop()  # drop the next function's header if appended
            break
open(os.path.join(ROOT, 'tools', 'probe17_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
