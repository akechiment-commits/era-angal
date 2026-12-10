# -*- coding: utf-8 -*-
# Engagement ring (item 85): exclude hated chars from the target list + guard in USE_ITEM.
import glob, os, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'ring_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
hits = glob.glob(os.path.join(ROOT, 'ERB', 'SHOP_ITEM_*.ERB'))
assert len(hits) == 1
p = hits[0]
ls = open(p, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')
a1 = ['\tSIF BOUGHT == 85 && (COUNT == 0 || CFLAG:COUNT:29)\t; 【COUNT:[エンゲージリング受取]】',
      '\t\tCONTINUE']
i1 = ['\tSIF BOUGHT == 85 && CFLAG:COUNT:2 <= -100\t; 【COUNT:[好感度]<=-100（嫌悪中は渡せない）】',
      '\t\tCONTINUE']
a2 = ['IF BOUGHT == 85', '\t;既にリングを渡しているか確認']
i2 = ['\tSIF CFLAG:TARGET:2 <= -100\t; 【TARGET:[好感度]<=-100（嫌悪中は渡せない）】',
      '\t\tRETURN 0']
h1, h2 = find_seq(ls, a1), find_seq(ls, a2)
print('list anchor x%d, use_item anchor x%d (expect 1/1)' % (len(h1), len(h2)))
if MODE == 'apply' and len(h1) == 1 and len(h2) == 1:
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    for h, ins in sorted(((h1[0] + 2, i1), (h2[0] + 1, i2)), reverse=True):
        ls[h:h] = ins
    open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
    print('APPLIED')
