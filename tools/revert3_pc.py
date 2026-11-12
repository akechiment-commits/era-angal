# -*- coding: utf-8 -*-
# Revert 3 wrong-premise blocks (owner corrections 2026-10-31). Run ON the PC.
import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'revert3_before_20261031')
os.makedirs(BK, exist_ok=True)

def rd(p):
    return open(p, 'rb').read().decode('cp932')

def find(prefix):
    hits = glob.glob(os.path.join(ROOT, 'ERB', prefix + '*.ERB'))
    assert len(hits) == 1, (prefix, hits)
    return hits[0]

def save(p, lines):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d):
        shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(lines)).encode('cp932'))
    print('WROTE', os.path.basename(p))

def replace_seq(lines, seq, repl, tag):
    n = len(seq)
    hits = [i for i in range(len(lines) - n + 1) if lines[i:i + n] == seq]
    assert len(hits) == 1, (tag, len(hits))
    lines[hits[0]:hits[0] + n] = repl
    print('reverted:', tag)

# 1) encounter gacha gate -> original plain call
p = find('LOCATION_EVENT_')
ls = rd(p).replace('\r\n', '\n').split('\n')
replace_seq(ls,
    ['SIF CFLAG:A:2 > -100\t; 嫌悪中の相手とは遭遇ガチャは発生しない',
     '\tCALL OUTING_ENCOUNTER_GACHA, NO:A'],
    ['CALL OUTING_ENCOUNTER_GACHA, NO:A'], 'gacha gate')
save(p, ls)

# 2) casino entry block + bankruptcy insurance
p = find('CASINO_UNDERGROUND_')
ls = rd(p).replace('\r\n', '\n').split('\n')
replace_seq(ls,
    [';嫌悪（好感度-100以下）の同伴者とは入場できない',
     'IF CFLAG:TARGET:2 <= -100',
     '\tPRINTW %CALLNAME:TARGET%に同伴を拒まれた。裏カジノへ一緒に入ることはできない。',
     '\tRETURN 0', 'ENDIF', ''], [], 'casino entry block')
replace_seq(ls,
    ['SIF CFLAG:TARGET:2 <= -100\t; 嫌悪時は発生しない',
     '\tRETURN 0'], [], 'casino bankruptcy insurance')
save(p, ls)

# 3) item-79 target exclusion (note: inserted SIF ends with tab+'; ')
p = find('SHOP_ITEM_')
ls = rd(p).replace('\r\n', '\n').split('\n')
replace_seq(ls,
    ['\t;嫌悪中のキャラは強制産卵の対象にできない',
     '\tSIF BOUGHT == 79 && CFLAG:COUNT:2 <= -100\t; ',
     '\t\tCONTINUE'], [], 'item79 exclusion')
save(p, ls)
print('revert3 done')
