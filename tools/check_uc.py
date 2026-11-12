# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
n = 0
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    if any(l.startswith('@KOJO_HATED_UNDRESS_K') for l in rd(f)): n += 1
print('files with HATED_UNDRESS def:', n, '(expect 73)')
for pat in ('USERCOM_*.ERB', 'AUTO_TRAIN_*.ERB', 'COMF391.ERB'):
    for f in glob.glob(os.path.join(ROOT, 'ERB', '**', pat), recursive=True):
        ls = rd(f); di = ds = neg = 0
        for l in ls:
            s = l.strip()
            if re.match(r'IF\s', s): di += 1
            elif s.startswith('ENDIF'): di -= 1
            elif s.startswith('SELECTCASE'): ds += 1
            elif s.startswith('ENDSELECT'): ds -= 1
            if di < 0 or ds < 0: neg += 1; di = max(0, di); ds = max(0, ds)
        print('balance', os.path.basename(f), 'IF', di, 'SELECT', ds, 'neg', neg)
