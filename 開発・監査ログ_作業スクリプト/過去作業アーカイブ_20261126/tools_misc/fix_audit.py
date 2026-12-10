# -*- coding: utf-8 -*-
# Audit fixes: PUSH_OVER head guard / festival+exam koujo suppression / costume dispatchers / COM_ABLE310 gate.
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'auditfix_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')
def wr(p, ls): open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
def bk(p):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
jobs = []  # (file, kind, payload)
# 1) PUSH_OVER head guard
f = glob.glob(os.path.join(ROOT, 'ERB', 'COMMON_*.ERB'))[0]
jobs.append((f, 'seq', (['@PUSH_OVER', ';IF ASSIPLAY == 0 && (ABL:1 >= 7 || PALAM:3 >= 3000 || PALAM:5 >= 3000 || CFLAG:2 >= 10000)'],
    ['@PUSH_OVER', ';嫌悪中のキャラには押し倒されない', 'SIF TARGET >= 0 && CFLAG:TARGET:2 <= -100', '\tRETURN 0', ';IF ASSIPLAY == 0 && (ABL:1 >= 7 || PALAM:3 >= 3000 || PALAM:5 >= 3000 || CFLAG:2 >= 10000)'])))
# 2) festivals: SIF-prefix each koujo call line (indent preserved)
f = glob.glob(os.path.join(ROOT, 'ERB', 'SCHOOL_EVENT_*.ERB'))[0]
for name in ('CHAR_SPORTS_FESTIVAL_', 'CHAR_CULTURE_FESTIVAL_', 'CHAR_KNOWLEDGE_CONTEST_', 'CHAR_ACADEMIC_CONTEST_'):
    jobs.append((f, 'sif', name))
# 3) exam results
f = glob.glob(os.path.join(ROOT, 'ERB', '**', 'STAGE_*.ERB'), recursive=True)[0]
jobs.append((f, 'sif', 'CHAR_EXAM_RESULT_'))
# 4) costume dispatchers head guards
f = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
for name in ('@COSTUME_SHOW', '@COSTUME_PLAY_SHOW'):
    jobs.append((f, 'head', name))
# 5) COM_ABLE310 gate
f = glob.glob(os.path.join(ROOT, 'ERB', '**', 'COMF310.ERB'), recursive=True)[0]
jobs.append((f, 'seq', (['CALL COM_ABLE_COMMON, SELECTCOM', 'SIF RESULT == 0', '\tRETURN 0'],
    ['CALL COM_ABLE_COMMON, SELECTCOM', 'SIF RESULT == 0', '\tRETURN 0', ';嫌悪中のパートナーとは調合できない', 'SIF CFLAG:2 <= -100', '\tRETURN 0'])))
byfile = {}
for job in jobs: byfile.setdefault(job[0], []).append(job)
allok = True
for f, js in byfile.items():
    ls = rd(f)
    edits = []
    for _, kind, pl in js:
        if kind == 'seq':
            a, r = pl
            h = find_seq(ls, a)
            print('%s seq %s x%d' % (os.path.basename(f), a[0][:28], len(h)))
            if len(h) != 1: allok = False
            else: edits.append((h[0], len(a), r))
        elif kind == 'sif':
            idx = [i for i, l in enumerate(ls) if 'TRYCALLFORM ' + pl in l and 'CFLAG' not in ls[i-1]]
            print('%s sif %s x%d' % (os.path.basename(f), pl, len(idx)))
            if not idx: allok = False
            for i in idx:
                ind = ls[i][:len(ls[i]) - len(ls[i].lstrip('\t'))]
                edits.append((i, 0, [ind + 'SIF CFLAG:TARGET:2 > -100\t; 【TARGET:[好感度]>-100（嫌悪中は口上を表示しない）】']))
        elif kind == 'head':
            idx = [i for i, l in enumerate(ls) if l.strip() == pl]
            print('%s head %s x%d' % (os.path.basename(f), pl, len(idx)))
            if len(idx) != 1: allok = False
            else: edits.append((idx[0] + 1, 0, ['SIF TARGET >= 0 && CFLAG:TARGET:2 <= -100', '\tRETURN 0']))
    if MODE == 'apply' and allok:
        bk(f)
        for i, cut, r in sorted(edits, reverse=True):
            ls[i:i + cut] = r
        wr(f, ls)
        print('APPLIED', os.path.basename(f))
print('ALL OK' if allok else 'PROBLEM')
