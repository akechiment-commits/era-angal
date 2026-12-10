# -*- coding: utf-8 -*-
import glob, os, re, collections
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
names = collections.Counter()
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@CHANGE_TARGET'):
            out.append('===== @CHANGE_TARGET (%s:%d) =====' % (os.path.basename(f), i+1))
            for x in ls[i:i+70]: out.append(x)
        for m in re.finditer(r'(?:TRYCALLFORM|CALLFORM|TRYCCALLFORM)\s+(CHAR_[A-Z_]+)', l):
            names[m.group(1)] += 1
out.append('=== CHAR_* dialog families ===')
for n, c in sorted(names.items()): out.append('%s x%d' % (n, c))
open(os.path.join(ROOT, 'tools', 'probe14_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
