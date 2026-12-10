# -*- coding: utf-8 -*-
import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'fixitem_before_20261031')
def rd(p): return open(p, 'rb').read().decode('cp932')
hits = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
    if any(l == '@KOJO_JUN' for l in rd(f).replace('\r\n', '\n').split('\n')):
        hits.append(f)
assert len(hits) == 1, hits
p = hits[0]
ls = rd(p).replace('\r\n', '\n').split('\n')
fs = [i for i, l in enumerate(ls) if l == '@KOJO_JUN'][0]
seq = ['SIF TARGET >= 0 && (TFLAG:899 || BASE:TARGET:0 <= 0)\t; 【[気絶継続中] / TARGET:[体力]<=0】', '\tRETURN 0']
n = len(seq)
fe = next(i for i in range(fs + 1, len(ls)) if ls[i].startswith('@'))
found = [i for i in range(fs, fe - n + 1) if ls[i:i + n] == seq]
assert len(found) == 1, found
j = found[0]
ls[j + 2:j + 2] = ['',
                   ';嫌悪中のキャラにはアイテム使用時の口上（TFLAG:600=50-59,61,62）を表示しない',
                   'SIF (TFLAG:600 >= 50 && TFLAG:600 <= 59 || TFLAG:600 == 61 || TFLAG:600 == 62) && CFLAG:TARGET:2 <= -100',
                   '\tRETURN 0']
d = os.path.join(BK, os.path.basename(p))
if not os.path.exists(d): shutil.copy2(p, d)
open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
print('jun suppression inserted & wrote')
