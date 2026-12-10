# -*- coding: utf-8 -*-
import os, shutil, sys
BASE = r'C:\Users\guile\era-angal'
BK = os.path.join(BASE, 'tools', 'fixA_backup_20261112')
os.makedirs(BK, exist_ok=True)
log = []
def L(s): log.append(s)

def load(rel):
    p = os.path.join(BASE, rel)
    raw = open(p, 'rb').read()
    txt = raw.decode('cp932')
    lines = txt.split('\r\n')
    return p, raw, lines

def save(p, lines):
    txt = '\r\n'.join(lines)
    data = txt.encode('cp932')
    assert data.count(b'\n') - data.count(b'\r\n') == 0, 'lone LF!'
    with open(p, 'wb') as f: f.write(data)

def balance(lines):
    o = sum(1 for l in lines if l.strip().startswith('IF ') or l.strip() == 'IF' or l.strip().startswith('IF\t'))
    e = sum(1 for l in lines if l.strip() == 'ENDIF')
    return o, e

results = {}

# ---------- SOURCE ----------
rel = r'ERB\SOURCE_ソース計算・口上呼び出し.ERB'
p, raw, lines = load(rel)
shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
b0 = balance(lines)
# A-1
n = 0
for i, l in enumerate(lines):
    if l.strip() == 'A = 400 + (D - 400) * 3 / 4':
        assert lines[i-1].strip() == 'SIF D >= 400', 'A-1 anchor'
        lines[i] = l.replace('A = 400', 'D = 400'); n += 1
assert n == 1, f'A-1 count {n}'
L('A-1 ok')
# A-3: remove 4-line block
n = 0
for i, l in enumerate(lines):
    if l.strip() == ';気絶中絶頂メッセージ（絶頂直後に挿入）':
        assert lines[i+1].startswith('IF TARGET >= 0 && TFLAG:899'), 'A-3 if'
        assert lines[i+2].strip() == 'CALL FAINT_CLIMAX_MESSAGE', 'A-3 call'
        assert lines[i+3].strip() == 'ENDIF', 'A-3 endif'
        del lines[i:i+4]; n += 1; break
assert n == 1, f'A-3 count {n}'
L('A-3 ok')
# A2 x4
def fix_hated(lines, func, expect):
    cnt = 0; out = []; i = 0
    while i < len(lines):
        if (i + 4 < len(lines) and lines[i].strip() == 'IF CFLAG:TARGET:2 <= -100'
            and lines[i+1].strip() == f'TRYCALLFORM {func}'
            and lines[i+2].strip() == 'ELSE'
            and lines[i+3].strip() == 'RESULT = 0'
            and lines[i+4].strip() == 'ENDIF'):
            ind = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
            out.append(ind + 'RESULT = 0')
            out.append(lines[i]); out.append(lines[i+1]); out.append(lines[i+4])
            i += 5; cnt += 1
        else:
            out.append(lines[i]); i += 1
    assert cnt == expect, f'{func} count {cnt} != {expect}'
    return out
lines = fix_hated(lines, 'KOJO_HATED_SHOOT_K{NO:TARGET}', 2)
lines = fix_hated(lines, 'KOJO_HATED_MILK_K{NO:TARGET}', 1)
lines = fix_hated(lines, 'KOJO_HATED_ORGASM_K{NO:TARGET}', 1)
L('A2 ok (4 sites)')
b1 = balance(lines)
L(f'SOURCE IF/ENDIF {b0} -> {b1}')
save(p, lines); results['SOURCE'] = 'done'

# ---------- COMABLE (A-4) ----------
rel = r'ERB\COMF\COMABLE.ERB'
p, raw, lines = load(rel)
shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
b0 = balance(lines)
n = 0
for i, l in enumerate(lines):
    if l.strip().startswith('IF CFLAG:15 == 0 || CFLAG:15 == 1') and i > 0 and '相手を責める場合' in lines[i-1]:
        ins = ['\t;調教者がボールギャグ中だとダメ',
               '\tSIF TEQUIP:PLAYER:45\t; 【[ボールギャグ]使用中】',
               '\t\tRETURN 0']
        lines[i+1:i+1] = ins; n += 1; break
assert n == 1, f'A-4 count {n}'
b1 = balance(lines)
L(f'A-4 ok; COMABLE IF/ENDIF {b0} -> {b1}')
save(p, lines); results['COMABLE'] = 'done'

# ---------- COMORDER (A-5) ----------
rel = r'ERB\COMORDER_コマンド表示順制御.ERB'
p, raw, lines = load(rel)
shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
n = 0
for i, l in enumerate(lines):
    if l.strip() == 'PRINT 相性悪い':
        assert lines[i+1].strip() == "PRINTV '(,10,')", 'A-5 anchor'
        lines[i+1] = lines[i+1].replace("'(,10,')", "'(,6,')"); n += 1
assert n == 1, f'A-5 count {n}'
L('A-5 ok')
save(p, lines); results['COMORDER'] = 'done'

# ---------- Train.csv (A-7 abolish) ----------
rel = r'CSV\Train.csv'
p, raw, lines = load(rel)
shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
n = 0
for i, l in enumerate(lines):
    if l.strip() == '185,口移し':
        lines[i] = ';185,口移し'; n += 1
assert n == 1, f'A-7 count {n}'
L('A-7 ok')
save(p, lines); results['Train'] = 'done'

with open(os.path.join(BASE, 'tools', 'fixA_log.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(log) + '\n' + str(results) + '\n')
print('DONE')
