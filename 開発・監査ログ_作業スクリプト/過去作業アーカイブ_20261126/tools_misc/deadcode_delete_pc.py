# -*- coding: utf-8 -*-
# Dead-code deletion (verified 2026-10-30 + re-verified on PC tree 2026-10-31).
# - 6 whole files: moved out of ERB to tools\backups\deadcode_removed_20261031
# - function spans deleted in DAILY_LIFE / STAGE / EVENT_S / CASINO / YU-CTION / YU-SYS
# - YU-SYS: the 3 unreachable CFLAG:70==2 gated CALL pairs inside the EVENT hooks
# @SCHOOL_LIFE_EVENT is NOT touched (user exception).
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
BK = os.path.join(ROOT, 'tools', 'backups', 'deadcode_before_20261031')
RM = os.path.join(ROOT, 'tools', 'backups', 'deadcode_removed_20261031')
os.makedirs(BK, exist_ok=True); os.makedirs(RM, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932', errors='replace')
def log(s): print(s)
HOOKS = {'EVENTLOAD', 'EVENTFIRST', 'EVENTTRAIN', 'EVENTCOM', 'EVENTCOMEND',
         'EVENTTRAINEND', 'EVENTSHOP', 'EVENTBUY', 'EVENTEND', 'SHOW_SHOP'}
def by_prefix(prefix):
    hits = glob.glob(os.path.join(ROOT, 'ERB', '**', prefix + '*.ERB'), recursive=True)
    assert len(hits) == 1, (prefix, hits)
    return hits[0]

WHOLE_FILES = [by_prefix(p) for p in ('MARUBATSU_GAME_', 'TALK_GAME_', 'CONCERT_',
                                      'DATE_QUIZ_', 'GYOSYO_', 'EVENT_SHOOT_CC_')]
FUNC_FILES = {
    by_prefix('DAILY_LIFE_'): {'DAILY_LIFE_A', 'DAILY_LIFE_B', 'DAILY_LIFE_C', 'DAILY_LIFE_D', 'DAILY_LIFE_E'},
    by_prefix('STAGE_'): {'PARTNER_MEMORY', 'STAGE_CAPTURE', 'SHOW_STUDY_STATUS'},
    by_prefix('EVENT_S_'): {'START_CHARA_SELECT'},
    by_prefix('CASINO_UNDERGROUND_'): {'UNDERGROUND_PENALTY_CHECK'},
}
YUCTION = by_prefix('YU-CTION_')
LIVE_YUCTION = {'EVENTLOAD', 'INPUT_MANY', 'KOJO_CUT', 'KOJO_CUT_RETURN', 'MASK_COM_ORDER'}
YUSYS = by_prefix('YU-SYS_')
YUSYS_FUNCS = {'GET_VERSION_YUSYS', 'TEST_PREV_HISTORY', 'TEST_COMMAND_HISTORY',
               'TEST_COMMAND_RECORD', 'NEXT_PLAY_EVENTCOM', 'NEXT_PLAY_EVENTCOMEND',
               'KOJO_NEXT_PLAY', 'NEXTCOM_TYPE', 'NEXT_COM_ABLE', 'NEXT_COM_ORDER',
               'NEXT_PLAY_EVENTTRAIN'}

def func_spans(lines):
    starts = [i for i, l in enumerate(lines) if l.startswith('@')]
    out = {}
    for k, s in enumerate(starts):
        m = re.match(r'@([A-Za-z0-9_]+)', lines[s])
        if m: out.setdefault(m.group(1), []).append((s, starts[k + 1] if k + 1 < len(starts) else len(lines)))
    return out

def process(path, targets):
    lines = rd(path).replace('\r\n', '\n').split('\n')
    spans = func_spans(lines)
    kill = []
    for n in targets:
        assert n in spans, ('missing func', n, os.path.basename(path))
        assert n not in HOOKS, ('hook!', n)
        kill += spans[n]
    kill.sort()
    drop = set()
    for s, e in kill: drop.update(range(s, e))
    new = [l for i, l in enumerate(lines) if i not in drop]
    log('%s: delete %d funcs, %d lines' % (os.path.basename(path), len(targets), len(drop)))
    return lines, new

# YU-CTION target set = all funcs minus live
yc_lines = rd(YUCTION).replace('\r\n', '\n').split('\n')
yc_all = set(func_spans(yc_lines))
assert LIVE_YUCTION <= yc_all
FUNC_FILES[YUCTION] = yc_all - LIVE_YUCTION
FUNC_FILES[YUSYS] = YUSYS_FUNCS
log('YU-CTION delete count: %d (keep %s)' % (len(FUNC_FILES[YUCTION]), sorted(LIVE_YUCTION)))

results = {}
for path, targets in FUNC_FILES.items():
    orig, new = process(path, targets)
    results[path] = (orig, new)

# YU-SYS hook CALL pairs (inside keeper hooks): remove SIF gate + CALL line
ys_orig, ys_new = results[YUSYS]
removed = 0
out = []
CALLS = ('CALL NEXT_PLAY_EVENTCOM', 'CALL NEXT_PLAY_EVENTCOMEND', 'CALL NEXT_PLAY_EVENTTRAIN')
for l in ys_new:
    if l.strip() in CALLS:
        removed += 1
        if out and 'CFLAG:70 == 2' in out[-1]:
            out.pop()
            if out and 'CFLAG:70' in out[-1] and out[-1].strip().startswith(';'):
                out.pop()
        continue
    out.append(l)
log('YU-SYS hook CALL lines removed: %d (expect 3)' % removed)
assert removed == 3
results[YUSYS] = (ys_orig, out)

if MODE == 'apply':
    for f in WHOLE_FILES:
        shutil.move(f, os.path.join(RM, os.path.basename(f)))
        log('MOVED ' + os.path.basename(f))
    for path, (orig, new) in results.items():
        d = os.path.join(BK, os.path.basename(path))
        if not os.path.exists(d): shutil.copy2(path, d)
        open(path, 'wb').write('\r\n'.join(new).encode('cp932'))
        log('WROTE ' + os.path.basename(path))
    log('dead code deleted.')
else:
    log('check mode: nothing written.')
