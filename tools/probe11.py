# -*- coding: utf-8 -*-
import glob, os, re, collections
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
sites = collections.defaultdict(list)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    rel = os.path.relpath(f, ROOT)
    if '_新設' in rel or 'KOUJO_TEMPLATE' in rel: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:44]
        s = l.strip()
        m = re.search(r'(?:TRYCCALLFORM|TRYCALLFORM|CALLFORM|CALL)\s+([A-Z_0-9]+)', s)
        if m and ('KOJO' in m.group(1) or 'DIALOG' in m.group(1) or 'SELF_KOJO' in m.group(1)):
            sites[m.group(1)].append('%s:%d %s' % (rel, i+1, cur))
for name in sorted(sites):
    out.append('### %s  (%d sites)' % (name, len(sites[name])))
    for x in sites[name][:6]: out.append('   ' + x)
open(os.path.join(ROOT, 'tools', 'probe11_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('callees:', len(sites))
