# -*- coding: utf-8 -*-
import glob, os, re
from collections import Counter, defaultdict
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace').replace('\r\n', '\n').split('\n')
funcs = Counter(); defs = defaultdict(list)
all_lines = []
for f in glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True):
    ls = rd(f)
    for l in ls:
        all_lines.append(l)
        if l.startswith('@'):
            name = l[1:].split(',')[0].strip()
            funcs[name] += 1; defs[name].append(os.path.basename(f))
dups = {k: v for k, v in funcs.items() if v > 1 and not k.endswith('_NAME')}
print('total function defs:', sum(funcs.values()))
print('duplicate defs (excl _NAME):', len(dups))
for k in list(dups)[:10]: print('  DUP', k, defs[k])
# Part 13 coverage
names = ['REFUSAL','PALAM','ORGASM','SHOOT','MILK','MARK','LEAVE','APPOINT','MORNING','REST','TAIKI','EVENTCOM','COUNTER','FAINT','NINSIN','SELF']
for nm in names:
    c = sum(1 for k in funcs if re.fullmatch(r'KOJO_HATED_%s_K\d+' % nm, k))
    print('HATED_%-9s defs: %d' % (nm, c))
# literal CALL targets
targets = Counter()
for l in all_lines:
    for m in re.finditer(r'\b(?:TRY)?CALL\s+([A-Z_][A-Z0-9_]*)', l):
        targets[m.group(1)] += 1
missing = [t for t in targets if t not in funcs and not t.startswith(('KOJO_', 'CHAR_', 'EVENT_', 'COM_', 'CALLFORM'))]
missing = [t for t in missing if '{' not in t]
print('literal CALL targets missing:', missing[:20], 'count', len(missing))
# balance check on touched files
touched = ['EVENT_K', 'SOURCE_', 'COMORDER', 'SYSTEM_', 'SHOP_', 'LOCATION_EVENT', 'AFTERTRA', 'EVENT_N']
for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
    if not any(os.path.basename(f).startswith(t) for t in touched): continue
    ls = rd(f); depth_if = 0; depth_sel = 0; bad = 0
    for l in ls:
        s = l.strip()
        if re.match(r'IF\s', s) or s == 'IF': depth_if += 1
        elif s.startswith('ENDIF'): depth_if -= 1
        elif s.startswith('SELECTCASE'): depth_sel += 1
        elif s.startswith('ENDSELECT'): depth_sel -= 1
        if depth_if < 0 or depth_sel < 0: bad += 1; depth_if = max(0, depth_if); depth_sel = max(0, depth_sel)
    print('balance', os.path.basename(f), 'IF', depth_if, 'SELECT', depth_sel, 'neg', bad)
# hook call sites count
hooks = Counter()
for l in all_lines:
    for m in re.finditer(r'TRYCALLFORM (KOJO_HATED_[A-Z]+_K)', l):
        hooks[m.group(1)] += 1
print('hook TRYCALLFORM sites:', dict(hooks))
