# -*- coding: utf-8 -*-
import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'layegg_before_20261031')
os.makedirs(BK, exist_ok=True)

def rd(p):
    return open(p, 'rb').read().decode('cp932')

def find(prefix):
    hits = glob.glob(os.path.join(ROOT, 'ERB', prefix + '*.ERB'))
    assert len(hits) == 1, (prefix, hits)
    return hits[0]

def save(p, lines):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d):
        shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(lines)).encode('cp932'))
    print('WROTE')

# 1) SALEITEM_CHECK: delete the item-79 unlock block (';79,' comment .. assignment)
p = find('SHOP_ITEM_')
ls = rd(p).replace('\r\n', '\n').split('\n')
hits = [i for i, l in enumerate(ls) if l.strip() == 'ITEMSALES:79 = 1']
assert len(hits) == 1, ('sales79', len(hits))
i = hits[0]
assert 'SIF TALENT:COUNT:134' in ls[i - 1] and 'EXP:COUNT:60' in ls[i - 1], ls[i - 1]
j = i - 2
while j >= 0 and ls[j].strip().startswith(';'):
    j -= 1
block = ls[j + 1:i + 1]
print('deleting block:')
for x in block: print('  ', x)
assert any('79' in x for x in block)
del ls[j + 1:i + 1]
assert not any(l.strip() == 'ITEMSALES:79 = 1' for l in ls)
assert any(l.strip() == 'ITEMSALES:79 = 0' for l in ls)
save(p, ls)

# 2) @LAY_EGG head: immediate RETURN (legacy saves holding the candy)
p = find('EVENT_ETC_')
ls = rd(p).replace('\r\n', '\n').split('\n')
hits = [i for i, l in enumerate(ls) if l.startswith('@LAY_EGG')]
assert len(hits) == 1
i = hits[0]
if '産卵は廃止' not in ls[i + 1]:
    ls[i + 1:i + 1] = [';産卵は廃止（アイテム79は販売されず、本関数も無効）', 'RETURN 0']
save(p, ls)
print('kill_egg done')
