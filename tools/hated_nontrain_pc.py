# -*- coding: utf-8 -*-
# Non-training HATED blocks (user policy 2026-10-30) - run ON the PC.
# Usage: python hated_nontrain_pc.py [check|apply]
# Per-file atomic: a file is written only if all its edits pass. Idempotent.
# YOUJI is deliberately NOT touched (hostility-driven, MARK:3==3 gated,
# same class as the morning OTO event which is kept).
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
BK = os.path.join(ROOT, 'tools', 'backups', 'hated_nontrain_before_20261031')
os.makedirs(BK, exist_ok=True)
def log(s): print(s)
def rd(p): return open(p, 'rb').read().decode('cp932')
def find_file(prefix=None, contains=None):
    cands = glob.glob(os.path.join(ROOT, 'ERB', (prefix or '*') + '.ERB'))
    if contains:
        cands = [c for c in cands if contains in rd(c)]
    assert len(cands) == 1, ('find_file', prefix, contains, len(cands))
    return cands[0]
FILES = {
    'club':   find_file('CLUB_ACTIVITY_*'),
    'school': find_file('SCHOOL_EVENT_*'),
    'stage':  find_file('STAGE_*'),
    'deck':   find_file('DECK_BATTLE_*'),
    'board':  find_file('EVENT_BOARD_*', contains='@EVENT_BOARD_MAIN'),
    'casino': find_file('CASINO_UNDERGROUND_*'),
    'lunch':  find_file('LUNCH_SELF_EAT_*'),
    'shop':   find_file('SHOP_*', contains='@EARN_MONEY'),
    'act':    find_file('SHOP_COM_ACT_*'),
    'daily':  find_file('DAILY_LIFE_*'),
    'morning': find_file('EVENT_MORNING_*'),
    'loc':    find_file('LOCATION_EVENT_*'),
    'item':   find_file('SHOP_ITEM_*'),
}
STATE = {}
def lines(key):
    if key not in STATE:
        STATE[key] = rd(FILES[key]).replace('\r\n', '\n').split('\n')
    return STATE[key]
def span(key, func):
    ls = lines(key)
    s = next((i for i, l in enumerate(ls) if l.startswith(func)), None)
    assert s is not None, ('no func', key, func)
    e = next((j for j in range(s + 1, len(ls)) if ls[j].startswith('@')), len(ls))
    return s, e
def find_in(key, func, pred, count=1):
    s, e = span(key, func) if func else (0, len(lines(key)))
    ls = lines(key)
    hits = [i for i in range(s, e) if pred(ls[i])]
    assert len(hits) == count, ('anchor count', key, func, len(hits))
    return hits
def already(key, marker):
    return any(marker in l for l in lines(key))
def insert_at(key, idx, newlines, tag):
    lines(key)[idx:idx] = newlines
    log('  OK insert ' + tag)
def append_cond(key, idx, suffix, tag):
    ls = lines(key)
    l = ls[idx]
    if suffix in l: log('  skip (already) ' + tag); return
    if '\t;' in l:
        c, rest = l.split('\t;', 1)
        ls[idx] = c.rstrip() + suffix + '\t;' + rest
    else:
        ls[idx] = l.rstrip() + suffix
    log('  OK cond ' + tag)
EDITS = []
def edit(fn):
    EDITS.append(fn); return fn

@edit
def e_club():
    if already('club', '一緒に部活動に出られる空気ではない'): return log('club skip')
    i = find_in('club', '@CLUB_ACTIVITY', lambda l: l.strip().startswith(';パートナーの部活タイプ'))[0]
    insert_at('club', i, [';嫌悪（好感度-100以下）の相手とは一緒に部活動に出られない',
    'IF CFLAG:TARGET:2 <= -100',
    '\tPRINTFORMW %CALLNAME:TARGET%は、目も合わせようとしない。一緒に部活動に出られる空気ではない。',
    '\tRETURN 0', 'ENDIF', ''], 'club head block')

@edit
def e_school_list8():
    if already('school', 'パートナー・嫌悪のため参加不可'): return log('school8 skip')
    i = find_in('school', '@SHOW_EVENT_PARTNER_LIST',
    lambda l: 'PRINTFORML [8]' in l and '適性' in l)[0]
    ls = lines('school'); j = i - 1
    assert ls[j].strip() == 'ELSE', ('school8 else', ls[j])
    insert_at('school', j, ['\tELSEIF CFLAG:TARGET:2 <= -100\t; ',
    '\t\tSETCOLOR 120, 120, 120',
    '\t\tPRINTFORML [8]%CSVNAME(LOCAL:4, 0),14,LEFT%（パートナー・嫌悪のため参加不可）',
    '\t\tRESETCOLOR'], 'school [8] hated row')

@edit
def e_school_list_excl():
    if already('school', '嫌悪のため一覧から除外'): return log('school list skip')
    i = find_in('school', '@SHOW_EVENT_PARTNER_LIST', lambda l: l.strip() == 'LOCAL:5 = GETCHARA(LOCAL)')[0]
    insert_at('school', i + 1, ['\t\tSIF LOCAL:5 >= 0 && CFLAG:(LOCAL:5):2 <= -100\t; ',
    '\t\t\tCONTINUE'], 'school list exclusion')

@edit
def e_school_pick8():
    if already('school', '行事に一緒に出られる空気ではない'): return log('school pick8 skip')
    i = find_in('school', '@SELECT_EVENT_PARTNER', lambda l: l.strip() == 'RETURN NO:TARGET')[0]
    insert_at('school', i, ['\t\tIF CFLAG:TARGET:2 <= -100\t; ',
    '\t\t\tPRINTFORMW %CALLNAME:TARGET%は目も合わせようとしない。行事に一緒に出られる空気ではない。',
    '\t\t\tGOTO SEP_LOOP', '\t\tENDIF'], 'school [8] pick block')

@edit
def e_school_pick():
    i = find_in('school', '@SELECT_EVENT_PARTNER', lambda l: l.strip() == 'LOCAL = GETCHARA(A)')[0]
    ls = lines('school')
    if 'CFLAG:LOCAL:2 <= -100' in ls[i + 1]: return log('school pick skip')
    insert_at('school', i + 1, ['\tSIF LOCAL >= 0 && CFLAG:LOCAL:2 <= -100',
    '\t\tGOTO SEP_LOOP'], 'school pick block')

@edit
def e_school_icha():
    if already('school', '嫌悪時は発生しない'): return log('school icha skip')
    i = find_in('school', '@SCHOOL_EVENT_AFTER_ICHA', lambda l: l.strip().startswith(';自動モード判定'))[0]
    insert_at('school', i, ['SIF CFLAG:TARGET:2 <= -100\t; 嫌悪時は発生しない',
    '\tRETURN 0', ''], 'school after-icha block')

@edit
def e_exam_help():
    ls = lines('stage')
    i = find_in('stage', '@TAKE_EXAM', lambda l: l.strip().startswith(';パートナーがいれば勉強を教えてもらえるボーナス'))[0]
    j = i + 1
    assert ls[j].strip() == 'IF TARGET >= 0', ('exam help if', ls[j])
    if 'CFLAG:TARGET:2' in ls[j]: return log('exam help skip')
    ls[j] = ls[j].replace('IF TARGET >= 0', 'IF TARGET >= 0 && CFLAG:TARGET:2 > -100\t; 嫌悪時は手伝わない', 1)
    log(' OK exam help cond')

@edit
def e_exam_koujo():
    i = find_in('stage', '@SEMESTER_EXAM_AUTO', lambda l: l.strip().startswith('TRYCALLFORM CHAR_EXAM_BEFORE_'))[0]
    ls = lines('stage')
    if 'CFLAG:TARGET:2' in ls[i - 1]: return log('exam koujo skip')
    insert_at('stage', i, ['\t\tSIF CFLAG:TARGET:2 > -100\t; 嫌悪時は試験前口上なし'], 'exam koujo gate')

@edit
def e_exam_icha():
    if already('stage', '嫌悪時は発生しない'): return log('exam icha skip')
    i = find_in('stage', '@EXAM_PASS_AFTER_ICHA', lambda l: l.strip().startswith(';自動モード判定'))[0]
    insert_at('stage', i, ['SIF CFLAG:TARGET:2 <= -100\t; 嫌悪時は発生しない',
    '\tRETURN 0', ''], 'exam after-icha block')

DECK_EXCL = '\tSIF CFLAG:LOCAL:2 <= -100\t; '
@edit
def e_deck_edit():
    i = find_in('deck', '@EDIT_DECK', lambda l: 'SIF CFLAG:LOCAL:21 == 1' in l)[0]
    ls = lines('deck')
    assert ls[i + 1].strip() == 'CONTINUE'
    if 'CFLAG:LOCAL:2 <= -100' in ls[i + 2]: return log('deck edit skip')
    insert_at('deck', i + 2, [DECK_EXCL + '嫌悪キャラは編成できない', '\t\tCONTINUE'], 'deck edit exclusion')

@edit
def e_deck_auto():
    i = find_in('deck', '@AUTO_SELECT_DECK', lambda l: 'SIF BASE:LOCAL:0 <= 0' in l)[0]
    ls = lines('deck')
    assert ls[i + 1].strip() == 'CONTINUE'
    if 'CFLAG:LOCAL:2 <= -100' in ls[i + 2]: return log('deck auto skip')
    insert_at('deck', i + 2, [DECK_EXCL + '嫌悪キャラは自動選出から除外', '\t\tCONTINUE'], 'deck auto exclusion')

@edit
def e_deck_check():
    if already('deck', '主人公を嫌悪しているため、校内定期戦デッキから外れました'): return log('deck check skip')
    i = find_in('deck', '@CHECK_DECK_RECOVERY_EXCLUSION',
    lambda l: '衰弱療養中のため、校内定期戦デッキから外れました' in l)[0]
    ls = lines('deck')
    j = next(k for k in range(i, i + 8) if ls[k].strip() == 'ENDIF')
    insert_at('deck', j + 1, ['\t\t; 嫌悪状態の場合',
    '\t\tIF CFLAG:LOCAL:2 <= -100',
    '\t\t\tPRINTFORML （%CALLNAME:LOCAL%は主人公を嫌悪しているため、校内定期戦デッキから外れました）',
    '\t\t\tFLAG:(200 + COUNT) = -1', '\t\t\tLOCAL:95 = 1', '\t\tENDIF'], 'deck recovery hated removal')

@edit
def e_deck_harem():
    i = find_in('deck', '@DECK_BATTLE_HAREM_AFTER', lambda l: 'SIF BASE:(LOCAL:2):0 <= 0' in l)[0]
    ls = lines('deck')
    assert ls[i + 1].strip() == 'CONTINUE'
    if 'CFLAG:(LOCAL:2):2 <= -100' in ls[i + 2]: return log('deck harem skip')
    insert_at('deck', i + 2, ['\tSIF CFLAG:(LOCAL:2):2 <= -100\t; 嫌悪メンバーは祝勝会に参加しない',
    '\t\tCONTINUE'], 'deck harem exclusion')

@edit
def e_board_main():
    if already('board', 'イベントに一緒に出られる空気ではない'): return log('board main skip')
    i = find_in('board', '@EVENT_BOARD_MAIN', lambda l: l.strip() == 'CALL SYNC_ALL_CHARA_SKILLS')[0]
    insert_at('board', i, [';嫌悪（好感度-100以下）のパートナーとはイベントに参加できない',
    'IF CFLAG:TARGET:2 <= -100',
    '\tPRINTFORMW %CALLNAME:TARGET%は目も合わせようとしない。イベントに一緒に出られる空気ではない。',
    '\tRETURN 0', 'ENDIF', ''], 'board main block')

@edit
def e_board_calc():
    i = find_in('board', '@EVENT_BOARD_CALC_HAKKIICHI',
    lambda l: 'SIF Z < 0 || Z >= CHARANUM || Z == MASTER' in l)[0]
    ls = lines('board')
    assert ls[i + 1].strip() == 'CONTINUE'
    if 'CFLAG:Z:2' in ls[i + 2]: return log('board calc skip')
    insert_at('board', i + 2, ['\tSIF CFLAG:Z:2 <= -100\t; 嫌悪メンバーは集計から除外',
    '\t\tCONTINUE'], 'board calc exclusion')

@edit
def e_board_bonus():
    for tal, tag in (('88', 'board bonus 親愛'), ('85', 'board bonus 恋慕')):
        i = find_in('board', None, lambda l, t=tal: ('SIF TALENT:(LOCAL:51):' + t) in l)[0]
        append_cond('board', i, ' && CFLAG:(LOCAL:51):2 > -100', tag)

@edit
def e_casino_main():
    if already('casino', '同伴を拒まれた'): return log('casino main skip')
    i = find_in('casino', '@UNDERGROUND_CASINO_MAIN', lambda l: l.strip().startswith('; 借金負数'))[0]
    insert_at('casino', i, [';嫌悪（好感度-100以下）の同伴者とは入場できない',
    'IF CFLAG:TARGET:2 <= -100',
    '\tPRINTW %CALLNAME:TARGET%に同伴を拒まれた。裏カジノへ一緒に入ることはできない。',
    '\tRETURN 0', 'ENDIF', ''], 'casino entry block')

@edit
def e_casino_bank():
    i = find_in('casino', '@UNDERGROUND_BANKRUPTCY_EVENT',
    lambda l: l.strip().startswith('WAS_BROKEN ='))[0]
    ls = lines('casino')
    if 'CFLAG:TARGET:2' in ls[i + 1]: return log('casino bank skip')
    insert_at('casino', i + 1, ['SIF CFLAG:TARGET:2 <= -100\t; 嫌悪時は発生しない',
    '\tRETURN 0'], 'casino bankruptcy insurance')

@edit
def e_lunch_self():
    if already('lunch', '相手には食べさせられない'): return log('lunch skip')
    i = find_in('lunch', None, lambda l: l.strip() == 'K = RAND:16')[0]
    insert_at('lunch', i, [';嫌悪（好感度-100以下）の相手には食べさせられない',
    'SIF TARGET >= 1 && TARGET < CHARANUM && CFLAG:TARGET:2 <= -100',
    '\tRETURN 0'], 'lunch self head guard')

@edit
def e_shop_flags():
    for sub, tag in (('BASE:MASTER:4 > 300 && BASE:TARGET:0 > 200', 'shop flag I (二人で)'),
    ('BASE:MASTER:4 > 400 && BASE:TARGET:0 > 500', 'shop flag J (LUNCH_SALE)'),
    ('ABL:6 >= 5 && ABL:90 >= 5', 'shop flag K (LUNCH_EAT)')):
        i = find_in('shop', '@EARN_MONEY', lambda l, s=sub: s in l)[0]
        append_cond('shop', i, ' && CFLAG:2 > -100', tag)

@edit
def e_act():
    for cm, tag in ((';[4] 一緒に勉強する', 'act[4]'), (';[7] イチャイチャする', 'act[7]'),
    (';[8] 朝フェラ', 'act[8]'), (';[12] 性行為(避妊)', 'act[12]'),
    (';[13] 性行為(生・子作り)', 'act[13]')):
        i = find_in('act', '@SHOP_ACT_ABLE', lambda l, c=cm: l.strip().startswith(c))[0]
        append_cond('act', i + 1, ' && CFLAG:A:2 > -100', tag)

@edit
def e_daily_cand():
    i = find_in('daily', '@DAILY_LIFE', lambda l: 'CFLAG:LCOUNT:201 == 1 || CFLAG:LCOUNT:2 > 30' in l)[0]
    append_cond('daily', i, ' && CFLAG:LCOUNT:2 > -100', 'daily candidate cond')

@edit
def e_daily_llist():
    if already('daily', '嫌悪キャラを除く'): return log('daily llist skip')
    i = find_in('daily', '@DAILY_LIFE_MESSAGE', lambda l: 'SIF CFLAG:LCOUNT:21 == 1' in l)[0]
    ls = lines('daily')
    assert ls[i + 1].strip() == 'CONTINUE'
    insert_at('daily', i + 2, ['\t;嫌悪キャラを除く',
    '\tSIF CFLAG:LCOUNT:2 <= -100\t; ',
    '\t\tCONTINUE'], 'daily LLIST exclusion')

@edit
def e_morning_check():
    if already('morning', '朝イベントは発生しない'): return log('morning check skip')
    i = find_in('morning', '@EVENT_NEWDAY_CHECK', lambda l: l.strip() == 'I = 0')[0]
    insert_at('morning', i, [';嫌悪（好感度-100以下）の相手には朝イベントは発生しない（反発系のOTOは別経路のため対象外）',
    'SIF TARGET >= 1 && TARGET < CHARANUM && CFLAG:TARGET:2 <= -100',
    '\tRETURN 0'], 'morning dispatcher block')

@edit
def e_morning_group():
    i = find_in('morning', '@EVENT_NEWDAY_INRAN_GROUP', lambda l: 'SIF BASE:LOCAL:0 <= 0' in l)[0]
    ls = lines('morning')
    assert ls[i + 1].strip() == 'CONTINUE'
    if 'CFLAG:LOCAL:2 <= -100' in ls[i + 2]: return log('morning group skip')
    insert_at('morning', i + 2, ['\tSIF CFLAG:LOCAL:2 <= -100\t; 嫌悪キャラは参加しない',
    '\t\tCONTINUE'], 'morning group exclusion')

@edit
def e_loc():
    if already('loc', '遭遇ガチャは発生しない'): return log('loc skip')
    ls = lines('loc')
    hits = [i for i in range(len(ls) - 1)
    if ls[i].strip() == 'A = TFLAG:85' and ls[i + 1].strip() == 'CALL OUTING_ENCOUNTER_GACHA, NO:A']
    assert len(hits) == 1, ('loc pair', len(hits))
    i = hits[0]
    ls[i + 1:i + 1] = ['SIF CFLAG:A:2 > -100\t; 嫌悪中の相手とは遭遇ガチャは発生しない']
    ls[i + 2] = '\t' + ls[i + 2].strip()
    log(' OK loc gacha gate')

@edit
def e_item():
    if already('item', '強制産卵の対象にできない'): return log('item skip')
    c = find_in('item', '@USE_ITEM', lambda l: '別れ中のキャラには使えない' in l)[0]
    ls = lines('item')
    assert 'SIF CFLAG:COUNT:21' in ls[c + 1], ('item sif', ls[c + 1])
    i = c + 1
    assert ls[i + 1].strip() == 'CONTINUE', ('item continue', ls[i + 1])
    insert_at('item', i + 2, ['\t;嫌悪中のキャラは強制産卵の対象にできない',
    '\tSIF BOUGHT == 79 && CFLAG:COUNT:2 <= -100\t; ',
    '\t\tCONTINUE'], 'item egg target exclusion')

FAILED = []
for fn in EDITS:
    try:
        fn()
    except Exception as ex:
        FAILED.append((fn.__name__, repr(ex)))
        log('FAIL ' + fn.__name__ + ': ' + repr(ex))
log('edits done, failures: %d' % len(FAILED))
if MODE == 'apply' and not FAILED:
    for key, path in FILES.items():
        orig = rd(path).replace('\r\n', '\n').split('\n')
        if STATE.get(key) is not None and STATE[key] != orig:
            d = os.path.join(BK, os.path.basename(path))
            if not os.path.exists(d):
                shutil.copy2(path, d)
            open(path, 'wb').write(('\r\n'.join(STATE[key])).encode('cp932'))
            log('WROTE ' + os.path.basename(path))
    log('applied.')
else:
    log('check mode (or failures present): nothing written.')
