# -*- coding: utf-8 -*-
# Static load-safety checks on the PC tree (run ON the PC). Read-only.
# 1) Every literal CALL/JUMP target is defined somewhere.
# 2) Block balance per function (IF/ENDIF, SELECTCASE/ENDSELECT, FOR/NEXT,
#    REPEAT/REND, WHILE/WEND, TRYCCALL/CATCH/ENDCATCH, DO/LOOP) in edited files.
# 3) No duplicate function definitions introduced tree-wide.
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace')
FILES = sorted(glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True))
DEFS = {}
DUPES = []
for f in FILES:
    for i, l in enumerate(rd(f).replace('\r\n', '\n').split('\n')):
        m = re.match(r'@([A-Za-z0-9_]+)', l)
        if m:
            if m.group(1) in DEFS: DUPES.append((m.group(1), os.path.basename(f), i + 1))
            DEFS.setdefault(m.group(1), (f, i + 1))
print('defined functions:', len(DEFS), '| duplicate defs:', len(DUPES))
for d in DUPES[:20]: print('DUPE', d)
missing = []
CALLRE = re.compile(r'^\s*(?:CALL|JUMP)\s+([A-Za-z0-9_]+)\s*(?:,|$)')
for f in FILES:
    for i, l in enumerate(rd(f).replace('\r\n', '\n').split('\n')):
        if l.lstrip().startswith(';'): continue
        m = CALLRE.match(l)
        if m and m.group(1) not in DEFS:
            missing.append((m.group(1), os.path.basename(f), i + 1))
print('missing CALL/JUMP targets:', len(missing))
for m in missing[:30]: print('MISSING', m)

PAIRS = [('IF', 'ENDIF'), ('SELECTCASE', 'ENDSELECT'), ('FOR', 'NEXT'),
         ('REPEAT', 'REND'), ('WHILE', 'WEND'), ('TRYCCALL', 'ENDCATCH'), ('DO', 'LOOP')]
EDITED = ('CLUB_ACTIVITY_', 'SCHOOL_EVENT_', 'STAGE_', 'DECK_BATTLE_', 'EVENT_BOARD_',
          'CASINO_UNDERGROUND_', 'LUNCH_SELF_EAT_', 'SHOP_', 'SHOP_COM_ACT_', 'DAILY_LIFE_',
          'EVENT_MORNING_', 'LOCATION_EVENT_', 'SHOP_ITEM_', 'YU-CTION_', 'YU-SYS_',
          'EVENT_S_', 'EVENT_K_', 'COMF', 'COMORDER_', 'AFTERTRA_')
bad = 0
for f in FILES:
    base = os.path.basename(f)
    if not (any(base.startswith(p) for p in EDITED) or base.startswith('COMF')
            or base == 'COMABLE.ERB' or (base.startswith('CHAR_') and '_新設' in base)): continue
    lines = rd(f).replace('\r\n', '\n').split('\n')
    starts = [i for i, l in enumerate(lines) if l.startswith('@')]
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(lines)
        body = [l.strip() for l in lines[s:e] if not l.strip().startswith(';')]
        for op, cl in PAIRS:
            o = sum(1 for l in body if re.match(op + r'(\s|$)', l))
            c = sum(1 for l in body if l == cl or re.match(cl + r'(\s|$)', l))
            if op == 'IF':
                o = sum(1 for l in body if re.match(r'IF\s', l))
            if o != c:
                bad += 1
                print('UNBALANCED', base, lines[s][:40], op, o, cl, c)
print('unbalanced blocks in edited files:', bad)
