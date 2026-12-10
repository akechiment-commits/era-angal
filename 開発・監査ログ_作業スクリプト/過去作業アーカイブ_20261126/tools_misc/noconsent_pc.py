# -*- coding: utf-8 -*-
# At the [850] A<W site only: insert the NOCONSENT undress branch between HATED and normal.
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'noconsent_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
hits = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')) if any(l == '@USERCOM' for l in rd(f).replace('\r\n', '\n').split('\n'))]
assert len(hits) == 1
p = hits[0]; ls = rd(p).replace('\r\n', '\n').split('\n')
I = '\t\t\t\t'
anchor = [I + 'CALL GET_OUT_MOVIE',
    I + 'IF CFLAG:TARGET:2 <= -100',
    I + '\tTRYCALLFORM KOJO_HATED_UNDRESS_K{NO:TARGET}',
    I + '\tSIF RESULT == 0',
    I + '\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
    I + 'ELSE',
    I + '\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
    I + 'ENDIF',
    I + 'CFLAG:TARGET:1299 = 1\t; 【[脱がされた経験]】']
repl = [I + 'CALL GET_OUT_MOVIE',
    I + 'IF CFLAG:TARGET:2 <= -100',
    I + '\tTRYCALLFORM KOJO_HATED_UNDRESS_K{NO:TARGET}',
    I + '\tSIF RESULT == 0',
    I + '\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
    I + 'ELSE',
    I + '\tTRYCALLFORM KOJO_NOCONSENT_UNDRESS_K{NO:TARGET}',
    I + '\tSIF RESULT == 0',
    I + '\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
    I + 'ENDIF',
    I + 'CFLAG:TARGET:1299 = 1\t; 【[脱がされた経験]】']
h = find_seq(ls, anchor)
print('noconsent site anchor x%d (expect 1)' % len(h))
if MODE == 'apply' and len(h) == 1:
    ls[h[0]:h[0] + len(anchor)] = repl
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
    print('APPLIED')
