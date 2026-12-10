# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        s = l.strip()
        if 'NEXT_COM_ORDER' in s and 'CALL' in s and not s.startswith(';'):
            out.append('CALLER %s @%s :%d | %s' % (os.path.basename(f), cur, i+1, s[:88]))
f = glob.glob(os.path.join(ROOT, 'YU-SYS_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if l.strip().startswith('@NEXT_COM_ORDER'):
        out.append('===== @NEXT_COM_ORDER :%d' % (i+1))
        for x in ls[i:i+30]: out.append(x)
        break
# header comments of YU-SYS (library explanation)
for x in ls[:17]: out.append('HDR | ' + x)
open(r'C:\Users\guile\era-angal\tools\probe51_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done')
