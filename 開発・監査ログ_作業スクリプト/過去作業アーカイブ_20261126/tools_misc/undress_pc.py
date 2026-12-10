# -*- coding: utf-8 -*-
# Undress rework: (A) abolish the [850] failure branch -> always succeed without consent when A<W
#                (B) wrap all CHAR_UNDRESS_ call sites with the hated branch + lifetime flag CFLAG:1299
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'undress_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def save(p, ls):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
def find_seq(ls, seq, start=0):
    n = len(seq)
    return [i for i in range(start, len(ls) - n + 1) if ls[i:i + n] == seq]
def load_unique(pred):
    hits = []
    for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
        ls = rd(f).replace('\r\n', '\n').split('\n')
        if any(pred(l) for l in ls): hits.append((f, ls))
    assert len(hits) == 1, [h[0] for h in hits]
    return hits[0]

def wrap(I):
    return [I + 'IF CFLAG:TARGET:2 <= -100',
            I + '\tTRYCALLFORM KOJO_HATED_UNDRESS_K{NO:TARGET}',
            I + '\tSIF RESULT == 0',
            I + '\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
            I + 'ELSE',
            I + '\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
            I + 'ENDIF',
            I + 'CFLAG:TARGET:1299 = 1\t; 【[脱がされた経験]】']

ok = True
# --- USERCOM file: edit A + wraps x3 ---
p, ls = load_unique(lambda l: l == '@USERCOM')
fail_anchor = ['\t\t;実行できない場合',
    '\t\tIF A < V',
    '\t\t\tTFLAG:600 = 6',
    '\t\t\tCALL KOJO_JUN',
    '\t\t\tIF TALENT:85 == 0\t; 【[恋慕]なし】',
    '\t\t\t\tPRINTFORMW %CALLNAME:TARGET%の好感度が50下がりました',
    '\t\t\t\tCFLAG:2 -= 50',
    '\t\t\tENDIF',
    '\t\t\tRETURN 1',
    '\t\tELSEIF A < W']
fail_repl = ['\t\t;実行値不足でも失敗にはならない（合意無しで押し倒せる）。無理やり脱がせた場合は好感度が下がる',
    '\t\tIF A < W',
    '\t\t\tIF A < V && TALENT:85 == 0\t; 【[恋慕]なし】',
    '\t\t\t\tPRINTFORMW %CALLNAME:TARGET%の好感度が50下がりました',
    '\t\t\t\tCFLAG:2 -= 50',
    '\t\t\tENDIF']
h = find_seq(ls, fail_anchor)
print('fail-branch anchor x%d (expect 1)' % len(h)); ok &= len(h) == 1
if MODE == 'apply' and h: ls[h[0]:h[0] + len(fail_anchor)] = fail_repl
for indent, expect in (('\t\t\t', 1), ('\t\t\t\t', 2)):
    anchor = [indent + 'TRYCALLFORM CHAR_UNDRESS_{NO:TARGET}']
    h = find_seq(ls, anchor)
    print('USERCOM undress wrap %dtab x%d (expect %d)' % (len(indent), len(h), expect)); ok &= len(h) == expect
    if MODE == 'apply':
        for i in reversed(h): ls[i:i + 1] = wrap(indent)
if MODE == 'apply': save(p, ls)
# --- AUTO_TRAIN file: wrap x1 ---
p, ls = load_unique(lambda l: l.startswith('@AUTO_TRAIN_EVENTCOMEND'))
anchor = ['\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}']
h = find_seq(ls, anchor)
print('AUTO_TRAIN undress wrap x%d (expect 1)' % len(h)); ok &= len(h) == 1
if MODE == 'apply' and h:
    ls[h[0]:h[0] + 1] = wrap('\t'); save(p, ls)
# --- COMF391 file: wrap x1 ---
_f = glob.glob(os.path.join(ROOT, 'ERB', '**', 'COMF391*.ERB'), recursive=True)
assert len(_f) == 1
p = _f[0]; ls = rd(p).replace('\r\n', '\n').split('\n')
anchor = ['\t\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}']
h = find_seq(ls, anchor)
print('COMF391 undress wrap x%d (expect 1)' % len(h)); ok &= len(h) == 1
if MODE == 'apply' and h:
    ls[h[0]:h[0] + 1] = wrap('\t\t\t'); save(p, ls)
print('ALL OK' if ok else 'PROBLEMS')
if MODE == 'apply' and ok: print('APPLIED')
