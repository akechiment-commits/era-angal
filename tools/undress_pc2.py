# -*- coding: utf-8 -*-
# USERCOM-only redo: collect all edits, validate, apply in descending position order, save once.
# AUTO_TRAIN / COMF391 were already applied by undress_pc.py (verified separately).
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'undress_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
def rd(p): return open(p, 'rb').read().decode('cp932')
def find_seq(ls, seq, start=0):
    n = len(seq)
    return [i for i in range(start, len(ls) - n + 1) if ls[i:i + n] == seq]
def wrap(I):
    return [I + 'IF CFLAG:TARGET:2 <= -100',
            I + '\tTRYCALLFORM KOJO_HATED_UNDRESS_K{NO:TARGET}',
            I + '\tSIF RESULT == 0',
            I + '\t\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
            I + 'ELSE',
            I + '\tTRYCALLFORM CHAR_UNDRESS_{NO:TARGET}',
            I + 'ENDIF',
            I + 'CFLAG:TARGET:1299 = 1\t; 【[脱がされた経験]】']
hits_f = [f for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')) if any(l == '@USERCOM' for l in rd(f).replace('\r\n', '\n').split('\n'))]
assert len(hits_f) == 1, hits_f
p = hits_f[0]; ls = rd(p).replace('\r\n', '\n').split('\n')
if any('KOJO_HATED_UNDRESS_K' in l for l in ls):
    print('USERCOM already contains undress wraps - abort'); sys.exit(1)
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
edits = []  # (pos, anchor_len, repl, label, expect)
h = find_seq(ls, fail_anchor); print('fail-branch x%d (expect 1)' % len(h))
edits.append((h[0] if h else -1, len(fail_anchor), fail_repl, 'fail', 1))
for indent, expect in (('\t\t\t', 1), ('\t\t\t\t', 2)):
    anchor = [indent + 'TRYCALLFORM CHAR_UNDRESS_{NO:TARGET}']
    hh = find_seq(ls, anchor)
    print('wrap %dtab x%d (expect %d)' % (len(indent), len(hh), expect))
    for pos in hh: edits.append((pos, 1, wrap(indent), 'wrap%d' % len(indent), expect))
ok = len(find_seq(ls, fail_anchor)) == 1
for indent, expect in (('\t\t\t', 1), ('\t\t\t\t', 2)):
    ok &= len(find_seq(ls, [indent + 'TRYCALLFORM CHAR_UNDRESS_{NO:TARGET}'])) == expect
print('ALL OK' if ok else 'PROBLEMS')
if MODE == 'apply' and ok:
    for pos, alen, repl, label, _ in sorted(edits, key=lambda e: -e[0]):
        ls[pos:pos + alen] = repl
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
    print('APPLIED')
