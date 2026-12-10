# -*- coding: utf-8 -*-
# Dead-code re-verification on the PC tree (run ON the PC). Read-only.
# For every deletion candidate, find all name mentions in all ERB files and
# classify: definition / inside a candidate span / EXTERNAL (blocks deletion).
import glob, os, re
ROOT = r'C:\Users\guile\era-angal'
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace')
FILES = sorted(glob.glob(os.path.join(ROOT, 'ERB', '**', '*.ERB'), recursive=True))
TEXT, LINES = {}, {}
for f in FILES:
    TEXT[f] = rd(f)
    LINES[f] = TEXT[f].replace('\r\n', '\n').split('\n')

FUNCS = {}  # name -> list of (file, start_line_idx, end_line_idx)
for f in FILES:
    ls = LINES[f]
    starts = [i for i, l in enumerate(ls) if l.startswith('@')]
    for k, s in enumerate(starts):
        m = re.match(r'@([A-Za-z0-9_]+)', ls[s])
        if not m: continue
        e = starts[k + 1] if k + 1 < len(starts) else len(ls)
        FUNCS.setdefault(m.group(1), []).append((f, s, e))

def by_prefix(prefix):
    hits = [f for f in FILES if os.path.basename(f).startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]
CAND = {}  # name -> cluster tag
for prefix in ('MARUBATSU_GAME_', 'TALK_GAME_', 'CONCERT_', 'DATE_QUIZ_', 'GYOSYO_', 'EVENT_SHOOT_CC_'):
    f = by_prefix(prefix)
    for name, defs in FUNCS.items():
        if any(d[0] == f for d in defs): CAND[name] = 'file:' + prefix
for n in ('DAILY_LIFE_A', 'DAILY_LIFE_B', 'DAILY_LIFE_C', 'DAILY_LIFE_D', 'DAILY_LIFE_E',
          'PARTNER_MEMORY', 'STAGE_CAPTURE', 'SHOW_STUDY_STATUS', 'START_CHARA_SELECT',
          'UNDERGROUND_PENALTY_CHECK'):
    CAND[n] = 'func'
YUCTION = by_prefix('YU-CTION_')
LIVE_YUCTION = {'EVENTLOAD', 'INPUT_MANY', 'KOJO_CUT', 'KOJO_CUT_RETURN', 'MASK_COM_ORDER'}
for name, defs in FUNCS.items():
    if any(d[0] == YUCTION for d in defs) and name not in LIVE_YUCTION:
        CAND[name] = 'yuction'
for n in ('GET_VERSION_YUSYS', 'TEST_PREV_HISTORY', 'TEST_COMMAND_HISTORY', 'TEST_COMMAND_RECORD',
          'NEXT_PLAY_EVENTCOM', 'NEXT_PLAY_EVENTCOMEND', 'KOJO_NEXT_PLAY', 'NEXTCOM_TYPE',
          'NEXT_COM_ABLE', 'NEXT_COM_ORDER', 'NEXT_PLAY_EVENTTRAIN'):
    CAND[n] = 'yusys'
print('candidates:', len(CAND))
missing = [n for n in CAND if n not in FUNCS]
print('candidates with NO definition found:', missing)

CANDSPANS = set()
for n in CAND:
    for (f, s, e) in FUNCS.get(n, []):
        for i in range(s, e): CANDSPANS.add((f, i))

problems = []
for n in sorted(CAND):
    pat = re.compile(r'(?<![A-Za-z0-9_])' + re.escape(n) + r'(?![A-Za-z0-9_])')
    for f in FILES:
        for i, l in enumerate(LINES[f]):
            if pat.search(l) and (f, i) not in CANDSPANS:
                problems.append((n, os.path.basename(f), i + 1, l.strip()[:110]))
print('EXTERNAL mentions:', len(problems))
for p in problems: print('EXT', p[0], '|', p[1], ':', p[2], '|', p[3])
# sanity: live keepers should have external mentions
for n in ('EVENTLOAD', 'INPUT_MANY', 'KOJO_CUT', 'MASK_COM_ORDER', 'DAILY_LIFE', 'DAILY_LIFE_MESSAGE',
          'UNDERGROUND_BANKRUPTCY_EVENT', 'SCHOOL_LIFE_EVENT', 'SELECTCOM_TYPE', 'ABNOMALCOMABLE'):
    pat = re.compile(r'(?<![A-Za-z0-9_])' + re.escape(n) + r'(?![A-Za-z0-9_])')
    cnt = sum(1 for f in FILES for l in LINES[f] if pat.search(l))
    print('keeper', n, 'total mentions:', cnt, 'defined:', n in FUNCS)
# CFLAG:70 census
print('--- CFLAG:70 mentions ---')
for f in FILES:
    for i, l in enumerate(LINES[f]):
        if 'CFLAG:70' in l and ('=' in l or 'SIF' in l or 'IF' in l):
            print(os.path.basename(f), ':', i + 1, '|', l.strip()[:110])
