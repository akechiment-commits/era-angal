# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if 'KOJO_HATED_UNDRESS_K' in l and 'CALL' in l:
            out.append('--- %s:%d' % (os.path.basename(f), i+1))
            for x in ls[i-1:i+8]: out.append(x)
    for i, l in enumerate(ls):
        if '実行値不足でも失敗にはならない' in l:
            out.append('===== merged branch %s:%d' % (os.path.basename(f), i+1))
            for x in ls[i:i+30]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe37_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
