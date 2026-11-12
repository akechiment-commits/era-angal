# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
n = sum(1 for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True) if any(l.startswith('@KOJO_HATED_CMDFAIL_K') for l in rd(f)))
print('files with CMDFAIL def:', n, '(expect 73)')
for f in glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB')):
    ls = rd(f); di = ds = neg = 0
    import re
    for l in ls:
        s = l.strip()
        if re.match(r'IF\s', s): di += 1
        elif s.startswith('ENDIF'): di -= 1
        elif s.startswith('SELECTCASE'): ds += 1
        elif s.startswith('ENDSELECT'): ds -= 1
        if di < 0 or ds < 0: neg += 1; di = max(0, di); ds = max(0, ds)
    print('balance EVENT_K IF', di, 'SELECT', ds, 'neg', neg)
