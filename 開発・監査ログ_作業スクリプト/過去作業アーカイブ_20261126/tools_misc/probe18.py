# -*- coding: utf-8 -*-
import glob, os, re, collections
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
fams = collections.defaultdict(list)
jun = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    rel = os.path.relpath(f, ROOT)
    if '_新設' in rel: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[1:44]
        s = l.strip()
        for m in re.finditer(r'(?:TRYCCALLFORM|TRYCALLFORM|CALLFORM)\s+([A-Z][A-Z_0-9]*?)(?:\{|\(|,|\s|$)', s):
            name = m.group(1)
            if ('KOJO' in name or 'DIALOG' in name or 'SELF_' in name or 'CHAR_' in name or 'MAEKOJO' in name or 'LOOK_VIDEO' in name or 'SINGLE_ENDING' in name):
                fams[name].append('%s @%s' % (os.path.basename(f), cur))
        if 'TFLAG:600 =' in s:
            jun.append('%s @%s | %s' % (os.path.basename(f), cur, s[:60]))
out.append('##### TFLAG:600 (KOJO_JUN scenes) #####')
for x in jun: out.append(x)
out.append('')
out.append('##### FAMILIES #####')
for name in sorted(fams):
    sites = sorted(set(fams[name]))
    out.append('### %s (%d sites)' % (name, len(fams[name])))
    for x in sites[:8]: out.append('   ' + x)
open(os.path.join(ROOT, 'tools', 'probe18_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('done', len(out))
