# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
allfiles = glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True)
charfiles = set(f for f in allfiles if os.path.basename(f).startswith('CHAR_') or '_新設' in os.path.basename(f))
fam = {}
defre = re.compile(r'^@([A-Z_0-9]+?)_K?\d{1,2}\s*(?:,|$)')
for f in charfiles:
    for l in rd(f):
        m = defre.match(l.strip())
        if m: fam[m.group(1)] = fam.get(m.group(1), 0) + 1
def fam_of(tok):
    t = tok.rstrip('_')
    if t.endswith('_K'): t = t[:-2]
    return t
callre = re.compile(r'(?:TRY)?CALLFORM\s+([A-Z_0-9_]+?)\{')
sites = []
for f in allfiles:
    if f in charfiles: continue
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:40]
        s = l.strip()
        if s.startswith(';'): continue
        m = callre.search(s)
        if not m: continue
        base = fam_of(m.group(1))
        if base not in fam: continue
        win = '\n'.join(ls[max(0, i-14):i+15])
        prot = ('<= -100' in win) or ('> -100' in win) or ('KOJO_HATED' in s)
        sites.append((base, os.path.basename(f), cur, i+1, prot, s[:70]))
out = ['FAMILIES: %d' % len(fam)]
for k in sorted(fam): out.append('FAM %s x%d' % (k, fam[k]))
out.append('')
bysite = {}
for st in sites: bysite.setdefault(st[0], []).append(st)
out.append('CALL SITES (non-CHAR files): %d' % len(sites))
for k in sorted(bysite):
    ss = bysite[k]
    un = [x for x in ss if not x[4]]
    out.append('SITE %s total=%d unprotected=%d' % (k, len(ss), len(un)))
    for x in un:
        out.append('  UNPROT %s @%s :%d | %s' % (x[1], x[2], x[3], x[5]))
open(os.path.join(ROOT, 'tools', 'audit1_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('families', len(fam), 'sites', len(sites), 'unprot', sum(1 for s in sites if not s[4]))
