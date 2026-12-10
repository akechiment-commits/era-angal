# -*- coding: utf-8 -*-
# Ending partner selection: hated chars cannot be chosen (list exclusion + input guard + auto-path guard).
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'ending_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
hits = glob.glob(os.path.join(ROOT, 'ERB', 'ENDING_*.ERB'))
assert len(hits) == 1
p = hits[0]
ls = open(p, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')
edits = []
# 1) selection list: skip hated chars
a = ['FOR A, 1, CHARANUM', '\tLOCALS = ']
r = ['FOR A, 1, CHARANUM', '\tSIF CFLAG:A:2 <= -100\t; 【A:[好感度]<=-100（嫌悪中は選べない）】', '\t\tCONTINUE', '\tLOCALS = ']
edits.append(('list', a, r))
# 2) input guard: hated number typed directly is rejected
a = ['ELSEIF RESULT >= 1 && RESULT < CHARANUM', '\tA = RESULT']
r = ['ELSEIF RESULT >= 1 && RESULT < CHARANUM && CFLAG:RESULT:2 > -100', '\tA = RESULT']
edits.append(('input', a, r))
# 3) graduation auto-path: hated TARGET falls back to manual selection
a = ['\t\t\tIF TARGET >= 1 && TARGET < CHARANUM', '\t\t\t\tCALL EXECUTE_PARTNER_ENDING, TARGET']
r = ['\t\t\tIF TARGET >= 1 && TARGET < CHARANUM && CFLAG:TARGET:2 > -100', '\t\t\t\tCALL EXECUTE_PARTNER_ENDING, TARGET']
edits.append(('auto', a, r))
ok = True
plan = []
for name, a, r in edits:
    h = find_seq(ls, a)
    print('%s anchor x%d (expect 1)' % (name, len(h)))
    if len(h) != 1: ok = False
    else: plan.append((h[0], a, r))
if MODE == 'apply' and ok:
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    for i, a, r in sorted(plan, reverse=True):
        ls[i:i + len(a)] = r
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
    print('APPLIED 3 edits')
