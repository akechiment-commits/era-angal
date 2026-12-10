# -*- coding: utf-8 -*-
import glob, os, shutil
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'block2_before_20261031')
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def find_func_file(fname):
    hits = []
    for f in glob.glob(os.path.join(ROOT, 'ERB', '*.ERB')):
        if any(l.startswith(fname) for l in rd(f).replace('\r\n', '\n').split('\n')):
            hits.append(f)
    assert len(hits) == 1, (fname, hits); return hits[0]
def save(p, lines):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
    open(p, 'wb').write(('\r\n'.join(lines)).encode('cp932'))
    print('WROTE', os.path.basename(p)[:20])
def func_start(ls, name):
    hits = [i for i, l in enumerate(ls) if l.startswith(name)]
    assert len(hits) == 1, (name, len(hits)); return hits[0]
def find_seq(ls, seq, start):
    n = len(seq)
    hits = [i for i in range(start, len(ls) - n + 1) if ls[i:i + n] == seq]
    assert len(hits) >= 1, ('seq not found', seq[0][:40])
    return hits[0]

# --- @SELECT_ASSI (SHOP) ---
p = find_func_file('@SELECT_ASSI'); ls = rd(p).replace('\r\n', '\n').split('\n')
fs = func_start(ls, '@SELECT_ASSI')
i = find_seq(ls, ['\t;別れ中のキャラは選べない',
                  '\tSIF CFLAG:COUNT:21\t; 【COUNT:[別れ]】',
                  '\t\tCONTINUE'], fs)
ls[i + 3:i + 3] = ['\t;嫌悪中のキャラは助手に選べない',
                   '\tSIF CFLAG:COUNT:2 <= -100\t; 【COUNT:[好感度]<=-100】',
                   '\t\tCONTINUE']
print('assi list exclusion inserted')
i = find_seq(ls, ['ELSEIF CFLAG:RESULT:17 == 1 || CFLAG:RESULT:21\t; 【RESULT:[臨月・育児中]==1 / RESULT:[別れ]】',
                  '\tPRINTFORML 正しい値を入力してください',
                  '\tGOTO INPUT_LOOP'], fs)
ls[i + 3:i + 3] = ['ELSEIF CFLAG:RESULT:2 <= -100\t; 【RESULT:[好感度]<=-100】嫌悪中のキャラは助手に選べない',
                   '\tPRINTFORML 正しい値を入力してください',
                   '\tGOTO INPUT_LOOP']
print('assi pick block inserted')
save(p, ls)

# --- @USE_ITEM (SHOP_ITEM) ---
p = find_func_file('@USE_ITEM'); ls = rd(p).replace('\r\n', '\n').split('\n')
fs = func_start(ls, '@USE_ITEM')
i = find_seq(ls, ['\t;別れ中のキャラには使えない',
                  '\tSIF CFLAG:COUNT:21\t; 【COUNT:[別れ]】',
                  '\t\tCONTINUE'], fs)
ls[i + 3:i + 3] = ['\t;嫌悪中のキャラには使えない',
                   '\tSIF COUNT >= 1 && CFLAG:COUNT:2 <= -100\t; 【COUNT:[好感度]<=-100】',
                   '\t\tCONTINUE']
print('use_item exclusion inserted')
save(p, ls)
print('block2 done')
