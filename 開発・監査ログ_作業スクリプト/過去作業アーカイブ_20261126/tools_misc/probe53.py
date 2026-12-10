# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
# CHAR_03 files
for f in sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_03_*.ERB'))):
    out.append('CHARFILE %s (%d bytes)' % (os.path.basename(f), os.path.getsize(f)))
# primary sources list (sizes for all, to know No.3's)
outs = sorted(glob.glob(os.path.join(ROOT, 'tools', 'output', '*.txt')))
out.append('output dir: %d files' % len(outs))
for f in outs:
    out.append('OUT %s (%d KB)' % (os.path.basename(f), os.path.getsize(f)//1024))
# v3prompt per-char files
vp = sorted(glob.glob(os.path.join(ROOT, 'tools', 'v3prompt', '*')))
out.append('v3prompt: %d entries' % len(vp))
for f in vp[:80]:
    out.append('VP %s' % os.path.basename(f))
open(os.path.join(ROOT, 'tools', 'probe53_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('done')
