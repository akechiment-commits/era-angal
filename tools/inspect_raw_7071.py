# -*- coding: utf-8 -*-
import glob, os, re

root = r'C:\Users\guile\era-angal'

def load(path):
    raw = open(path,'rb').read()
    return raw.decode('cp932', errors='replace'), len(raw)

def norm_func(header):
    h = header.split(',')[0].strip()
    h = h.split('\t')[0].split(';')[0].strip()
    h = re.sub(r'_K?\d+$', '', h)
    return h

def segments(text):
    segs = {}
    cur = None
    for l in text.split('\r\n'):
        s = l.strip()
        if s.startswith('@'):
            cur = norm_func(s)
            segs.setdefault(cur, [])
        if cur:
            segs[cur].append(l)
    return segs

targets = []
tpl = glob.glob(os.path.join(root, 'ERB', 'KOUJO', '*新設場面編*'))[0]
targets.append(('TEMPLATE', tpl))
for n in ('70', '71'):
    f = [x for x in glob.glob(os.path.join(root, 'ERB', 'CHAR', 'CHAR_%s_*_*.ERB' % n)) if '新設' in x]
    targets.append(('CHAR_' + n, f[0]))

for label, path in targets:
    text, size = load(path)
    lines = text.split('\r\n')
    segs = segments(text)
    print('=====', label, os.path.basename(path).encode('unicode_escape').decode('ascii'))
    print('bytes:', size, 'lines:', len(lines), 'functions:', len(segs))
    print('funcs:', ', '.join(sorted(segs.keys())))
    for fname in ('@KOJO_TAIKI', '@KOJO_HATED_NINSIN', '@KOJO_MEMORY_ERASE'):
        seg = segs.get(fname)
        print('--- %s: %s' % (fname, 'present, %d lines' % len(seg) if seg else 'ABSENT'))
        if seg:
            shown = 0
            for l in seg:
                s = l.rstrip()
                if s.strip() == '' : continue
                print('   ', s[:95].encode('unicode_escape').decode('ascii'))
                shown += 1
                if shown >= 22: break
    assi = segs.get('@KOJO_ASSI_COM', [])
    cases = [l.strip() for l in assi if re.match(r'\s*CASE \d+', l)]
    print('--- ASSI CASE header lines:', len(cases), 'first 8:', [c.split()[1] if len(c.split())>1 else c for c in cases[:8]])
    selfseg = segs.get('@SELF_KOJO_ADD', [])
    scases = [l.strip() for l in selfseg if re.match(r'\s*CASE \d+', l)]
    print('--- SELF CASE header lines:', len(scases))
    print()
