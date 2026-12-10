# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
# 1) where is CHAR_UNDRESS_1 defined?
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@CHAR_UNDRESS_1'):
            out.append('DEF %s:%d %s' % (os.path.basename(f), i+1, l.strip()))
            for x in ls[i:i+30]: out.append('  ' + x)
# 2) command names containing 脱 (COMF headers / ABLE names)
for f in glob.glob(os.path.join(ROOT, 'ERB', 'COMF*.ERB')) + glob.glob(os.path.join(ROOT, 'ERB', 'COM_*.ERB')):
    ls = rd(f)
    for i, l in enumerate(ls[:12]):
        if '脱' in l:
            out.append('COMHDR %s | %s' % (os.path.basename(f), l.strip()[:80]))
# 3) what is COM391?
for f in glob.glob(os.path.join(ROOT, 'ERB', 'COMF391.ERB')):
    ls = rd(f)
    out.append('===== COMF391 head =====')
    for x in ls[:20]: out.append(x)
open(os.path.join(ROOT, 'tools', 'probe30_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
