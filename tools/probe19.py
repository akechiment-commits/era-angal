# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# JUN scene presence in per-char KOJO_JUN_K
cnt = {}
for f in glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_*.ERB')):
    if '_新設' in f: continue
    ls = rd(f); in_jun = False
    for l in ls:
        if l.startswith('@KOJO_JUN_K'): in_jun = True
        elif l.startswith('@') and in_jun: in_jun = False
        if in_jun:
            m = re.search(r'TFLAG:600 == (\d+)', l)
            if m: cnt[int(m.group(1))] = cnt.get(int(m.group(1)), 0) + 1
out.append('JUN scenes present in KOJO_JUN_K (scene: #chars): ' + str(dict(sorted(cnt.items()))))
# CHARA_SALE callers
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        if 'CALL CHARA_SALE' in l or 'TRYCALL CHARA_SALE' in l:
            out.append('CHARA_SALE caller: %s @%s' % (os.path.basename(f), cur))
        if l.startswith('@CHARA_SALE'):
            out.append('CHARA_SALE def: %s:%d' % (os.path.basename(f), i+1))
# TREASURE head
f = glob.glob(os.path.join(ROOT, 'ERB', 'TREASURE_*.ERB'))[0]
ls = rd(f)
out.append('===== TREASURE head =====')
for x in ls[:40]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe19_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
