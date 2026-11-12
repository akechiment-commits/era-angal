# -*- coding: utf-8 -*-
import glob, os
ROOT = r'C:\Users\guile\era-angal'
out = []
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', 'EVENT_S_*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if 'TALENT:88 = 1' in l or 'TALENT:85 = 1' in l:
            out.append('--- EVENTCHECK_M ctx %s:%d' % (os.path.basename(f), i+1))
            for x in ls[max(0,i-16):i+1]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', 'COMF310.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.startswith('@COM_ABLE310') or l.startswith('@COM_ORDER_310'):
            out.append('===== %s :%d' % (l.strip()[:30], i+1))
            for x in ls[i:i+10]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f); inside = False
    for i, l in enumerate(ls):
        if l.startswith('@SCHOOL_LIFE_EVENT'): inside = True; out.append('SLE start %s:%d' % (os.path.basename(f), i+1)); continue
        if inside and l.startswith('@'): inside = False
        if inside and 'CALLFORM' in l: out.append('SLE CALLFORM | ' + l.strip()[:80])
for f in glob.glob(os.path.join(ROOT, 'ERB', 'SCHOOL_EVENT_*.ERB')):
    ls = rd(f)
    for i, l in enumerate(ls):
        if l.strip() == '@CULTURE_FESTIVAL':
            out.append('===== CULTURE head')
            for x in ls[i:i+16]: out.append(x)
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', 'STAGE_*.ERB'), recursive=True):
    ls = rd(f)
    for i, l in enumerate(ls):
        if 'CHAR_EXAM_RESULT_' in l:
            out.append('--- EXAM_RESULT ctx :%d' % (i+1))
            for x in ls[max(0,i-6):i+1]: out.append(x)
open(os.path.join(ROOT, 'tools', 'audit4_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('n:', len(out))
