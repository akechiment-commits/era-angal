# -*- coding: utf-8 -*-
import glob, os, re
ROOT = r"C:\\Users\\guile\\era-angal\\ERB"
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
allfiles = glob.glob(os.path.join(ROOT, '**', '*.ERB'), recursive=True)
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
bysite = {}
for st in sites: bysite.setdefault(st[0], []).append(st)
print('=== UNPROTECTED SITES (local window) ===')
for k in sorted(bysite):
    un = [x for x in bysite[k] if not x[4]]
    if un:
        print('%s total=%d unprot=%d' % (k, len(bysite[k]), len(un)))
        for x in un: print('   %s @%s :%d | %s' % (x[1], x[2], x[3], x[5]))
print()
print('=== HATED/NOCONSENT def counts in _新設 files (expect 72 each) ===')
newfiles = [f for f in allfiles if '_新設' in os.path.basename(f)]
from collections import Counter
cnt = Counter()
for f in newfiles:
    for l in rd(f):
        m = re.match(r'^@(KOJO_HATED_[A-Z]+|KOJO_NOCONSENT_UNDRESS)_K\d+', l.strip())
        if m: cnt[m.group(1)] += 1
for k in sorted(cnt): print(k, cnt[k])
print('新設 files:', len(newfiles))
print()
print('=== KOJO_NEXT_PLAY inspection ===')
for f in allfiles:
    ls = rd(f); cur = ''
    for i, l in enumerate(ls):
        if l.startswith('@'): cur = l.strip()[:44]
        s = l.strip()
        if s.startswith(';'): continue
        if 'KOJO_NEXT_PLAY' in s and ('CALL' in s):
            print('CALL %s @%s :%d | %s' % (os.path.basename(f), cur, i+1, s[:90]))
