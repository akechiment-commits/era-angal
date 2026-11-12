# -*- coding: utf-8 -*-
# Delete the next-play reservation system: YU-SYS functions + call sites + per-char koujo sections + Part 14 blocks.
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'nextplay_removed_20261101')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def wr(p, ls): open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
def bk(p):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
YS_FUNCS = ['@NEXT_PLAY_EVENTTRAIN', '@NEXT_PLAY_EVENTCOM', '@NEXT_PLAY_EVENTCOMEND', '@NEXTCOM_TYPE', '@NEXT_COM_ORDER', '@NEXT_COM_ABLE', '@KOJO_NEXT_PLAY']
def del_func_spans(ls, names):
    out = []; i = 0; removed = []
    while i < len(ls):
        if any(ls[i].strip() == n or ls[i].strip().startswith(n + ',') or ls[i].strip().startswith(n + '(') for n in names):
            removed.append(ls[i].strip()[:40]); i += 1
            while i < len(ls) and not ls[i].startswith('@'):
                i += 1
            while out and out[-1] == '': out.pop()
            if out and not out[-1].startswith(';----'): out.append('')
            continue
        out.append(ls[i]); i += 1
    return out, removed
def del_section(ls, defpat):
    # delete a per-char section: dedicated header comments above def + def span
    idx = [i for i, l in enumerate(ls) if re.match(defpat, l.strip())]
    removed = []
    for i in sorted(idx, reverse=True):
        j = i + 1
        while j < len(ls) and not ls[j].startswith('@') and not (ls[j].startswith(';---') and j > i + 1):
            j += 1
        k = i
        while k > 0 and (ls[k-1].startswith(';') and ('次回行動' in ls[k-1] or 'NEXTPLAY' in ls[k-1] or 'Part 14' in ls[k-1] or ls[k-1].startswith(';---'))):
            k -= 1
        removed.append(ls[i].strip()[:40])
        ls[k:j] = []
    return ls, removed
total = {}
f = glob.glob(os.path.join(ROOT, 'ERB', 'YU-SYS_*.ERB'))[0]
ls = rd(f).replace('\r\n', '\n').split('\n')
# check ABNOMALCOMABLE body
for i, l in enumerate(ls):
    if l.strip().startswith('@ABNOMALCOMABLE'):
        body = '\n'.join(ls[i:i+12])
        print('ABNOMAL body mentions NEXTCOM:', 'NEXTCOM' in body)
ls2, rem = del_func_spans(ls, YS_FUNCS)
print('YU-SYS funcs removed:', rem)
for pat in ('CALL NEXT_PLAY_EVENTTRAIN', 'CALL NEXT_PLAY_EVENTCOM', 'CALL NEXT_PLAY_EVENTCOMEND'):
    hits = [l for l in ls2 if pat in l and not l.strip().startswith(';')]
    print('leftover call lines for', pat, ':', len(hits))
total[os.path.basename(f)] = len(ls) - len(ls2)
if MODE == 'apply':
    # remove the EVENTCOM guard comment+SIF lines for NEXT_PLAY_EVENTCOM already gone with funcs? No: call sites live in @EVENTCOM/@EVENTTRAIN wrappers (kept). Remove those lines now:
    drop = []
    for i, l in enumerate(ls2):
        if 'CALL NEXT_PLAY_EVENTTRAIN' in l or 'CALL NEXT_PLAY_EVENTCOM' in l:
            drop.append(i)
            if i > 0 and 'CFLAG:70' in ls2[i-1]: drop.append(i-1)
            if i > 1 and 'CFLAG:70' in ls2[i-2]: drop.append(i-2)
    ls2 = [l for i, l in enumerate(ls2) if i not in set(drop)]
    bk(f); wr(f, ls2)
    print('YU-SYS applied, removed call-site lines:', len(drop))
chars = sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))) + glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
for f in chars:
    ls = rd(f).replace('\r\n', '\n').split('\n')
    before = len(ls)
    ls, r1 = del_section(ls, r'^@KOJO_NEXT_PLAY_\d+')
    ls, r2 = del_section(ls, r'^@KOJO_HATED_NEXTPLAY_K\d+')
    if r1 or r2:
        total[os.path.basename(f)] = before - len(ls)
        if MODE == 'apply':
            bk(f); wr(f, ls)
print('files touched:', len(total))
print('sample:', dict(list(total.items())[:4]))
