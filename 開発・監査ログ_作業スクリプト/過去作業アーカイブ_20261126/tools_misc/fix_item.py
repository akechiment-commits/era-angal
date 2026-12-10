# -*- coding: utf-8 -*-
import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'fixitem_before_20261031')
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def find_func_file(fname):
    hits = []
    for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
        if any(l.startswith(fname) for l in rd(f).replace('\r\n', '\n').split('\n')):
            hits.append(f)
    assert len(hits) == 1, (fname, hits); return hits[0]
def save(p, lines):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(lines)).encode('cp932'))
    print('WROTE')
def find_seq(ls, seq, start=0):
    n = len(seq)
    hits = [i for i in range(start, len(ls) - n + 1) if ls[i:i + n] == seq]
    assert len(hits) == 1, (seq[0][:40], len(hits)); return hits[0]

# 1) revert @USE_ITEM exclusion
p = find_func_file('@USE_ITEM'); ls = rd(p).replace('\r\n', '\n').split('\n')
i = find_seq(ls, ['\t;嫌悪中のキャラには使えない',
                  '\tSIF COUNT >= 1 && CFLAG:COUNT:2 <= -100\t; 【COUNT:[好感度]<=-100】',
                  '\t\tCONTINUE'])
del ls[i:i + 3]
print('use_item exclusion reverted')
save(p, ls)

# 2) @KOJO_JUN: suppress item-scene koujo (50-59, 61, 62) for hated TARGET
p = find_func_file('@KOJO_JUN'); ls = rd(p).replace('\r\n', '\n').split('\n')
fs = [i for i, l in enumerate(ls) if l.startswith('@KOJO_JUN')][0]
i = find_seq(ls, ['SIF TARGET < 0', '\tRETURN 0'], fs)
# insert after the faint check that follows
j = find_seq(ls, ['SIF TARGET >= 0 && (TFLAG:899 || BASE:TARGET:0 <= 0)\t; 【[気絶継続中] / TARGET:[体力]<=0】',
                  '\tRETURN 0'], fs)
ls[j + 2:j + 2] = ['',
                   ';嫌悪中のキャラにはアイテム使用時の口上（TFLAG:600=50-59,61,62）を表示しない',
                   'SIF (TFLAG:600 >= 50 && TFLAG:600 <= 59 || TFLAG:600 == 61 || TFLAG:600 == 62) && CFLAG:TARGET:2 <= -100',
                   '\tRETURN 0']
print('jun item suppression inserted')
save(p, ls)
print('fix_item done')
