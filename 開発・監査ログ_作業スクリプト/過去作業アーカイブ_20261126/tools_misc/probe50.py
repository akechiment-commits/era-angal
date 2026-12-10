# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal\ERB'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
pat = re.compile(r'NEXTCOM:998\s*=\s*[123](?![0-9])')
for f in glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True):
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:36]
        if pat.search(l):
            out.append('POSSET %s @%s :%d | %s' % (os.path.basename(f), cur, i+1, l.strip()[:90]))
out.append('positive setters found: %d' % len(out))
# also: what does YU-SYS @EVENTCOM do at its head?
f = glob.glob(os.path.join(ROOT, 'YU-SYS_*.ERB'))[0]
ls = rd(f)
for i, l in enumerate(ls):
    if l.strip() == '@EVENTCOM':
        out.append('===== YU-SYS @EVENTCOM :%d' % (i+1))
        for x in ls[i:i+20]: out.append(x)
        break
open(r'C:\Users\guile\era-angal\tools\probe50_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done')
