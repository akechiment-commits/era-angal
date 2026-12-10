# -*- coding: utf-8 -*-
# era-angal HATED final design (decided 2026-10-30, COM_ORDER-based) — run ON the PC.
# Idempotent. Steps:
#  1) Restructure @KOJO_HATED_COM_K scaffolds in all 72 _新設 files:
#     CASE set -> {0,1,4,5,8,191,301,303,311} + CASEELSE (drop 312/313/361)
#  2) Router: widen the HATED interception condition to the final command set
#  3) COM_ABLE hated gates: keep only no-COM_ORDER social commands
#     remove {305,306,307,315,316,318,321,323,370}, add {313}, census at the end
#  4) COM380: install COM_ORDER judgement (clone of COM_ORDER_373, V=105)
#     + CASE 380 in @COM_ORDER_FAILURE_GROUND
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'hated_fix_before_20261031')
os.makedirs(BK, exist_ok=True)

def rd(p): return open(p, 'rb').read().decode('cp932')
def wr(p, lines): open(p, 'wb').write(('\r\n'.join(lines) + '\r\n').encode('cp932'))
def backup(p):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)

NAMES = {0: '愛撫', 1: 'クンニ', 4: 'フェラする', 5: '胸愛撫', 8: '指挿入れ',
         191: '手淫する', 301: '会話', 303: 'スキンシップ', 311: '甘い言葉'}
ORDER = [0, 1, 4, 5, 8, 191, 301, 303, 311]

def restructure_scaffolds():
    done = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', 'CHAR_*_新設.ERB'))):
        lines = rd(f).replace('\r\n', '\n').split('\n')
        fi = next((i for i, l in enumerate(lines) if l.startswith('@KOJO_HATED_COM_K')), None)
        if fi is None:
            print('NO HATED_COM:', os.path.basename(f)); continue
        fj = next((j for j in range(fi + 1, len(lines)) if lines[j].startswith('@')), len(lines))
        si = next((i for i in range(fi, fj) if lines[i].strip().startswith('SELECTCASE')), None)
        ei = next((i for i in range(fi, fj) if lines[i].strip() == 'ENDSELECT'), None)
        if si is None or ei is None:
            print('NO SELECTCASE:', os.path.basename(f)); continue
        blocks, cur = {}, None
        for l in lines[si + 1:ei]:
            m = re.match(r'\s*CASE\s+(\d+)\b', l)
            if m: cur = int(m.group(1)); blocks[cur] = [l]; continue
            if re.match(r'\s*CASEELSE\b', l): cur = 'ELSE'; blocks[cur] = [l]; continue
            if cur is None: blocks.setdefault('PRE', []).append(l)
            else: blocks[cur].append(l)
        body = list(blocks.get('PRE', []))
        for n in ORDER:
            if n in blocks: body += blocks[n]
            else:
                body.append('\tCASE %d\t;%s' % (n, NAMES[n]))
                body += ['\t\tPRINTFORMW 「」'] * 3
        if 'ELSE' in blocks: body += blocks['ELSE']
        else:
            body.append('\tCASEELSE\t;反応コマンド（500-509）')
            body += ['\t\tPRINTFORMW 「」'] * 3
        new = lines[:si + 1] + body + lines[ei:]
        if new != lines:
            backup(f); wr(f, new); done += 1
    print('scaffolds restructured:', done)

OLD_COND = 'IF TARGET >= 0 && CFLAG:TARGET:2 <= -100 && (SELECTCOM == 0 || SELECTCOM == 301 || SELECTCOM == 303 || SELECTCOM == 311 || SELECTCOM == 312 || SELECTCOM == 313 || SELECTCOM == 361)'
NEW_COND = 'IF TARGET >= 0 && CFLAG:TARGET:2 <= -100 && (SELECTCOM == 0 || SELECTCOM == 1 || SELECTCOM == 4 || SELECTCOM == 5 || SELECTCOM == 8 || SELECTCOM == 191 || SELECTCOM == 301 || SELECTCOM == 303 || SELECTCOM == 311 || (SELECTCOM >= 500 && SELECTCOM <= 509))'

def fix_router():
    for f in glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB')):
        t = rd(f)
        if '@KOJO_MESSAGE_COM' not in t: continue
        if NEW_COND in t: print('router already new'); return
        assert OLD_COND in t, 'router anchor missing'
        backup(f)
        open(f, 'wb').write(t.replace(OLD_COND, NEW_COND, 1).encode('cp932'))
        print('router widened'); return
    print('ROUTER FILE NOT FOUND')

GATE_COMMENT = ';嫌悪（好感度-100以下）は実行不可'
def able_files():
    fs = [os.path.join(ROOT, 'ERB', 'COMF', 'COMABLE.ERB')]
    fs += sorted(glob.glob(os.path.join(ROOT, 'ERB', 'COMF', 'COMF*.ERB')))
    return [f for f in fs if os.path.exists(f)]
def find_able(lines, n):
    pat = re.compile(r'^@COM_ABLE' + str(n) + r'(\s|,|$)')
    for i, l in enumerate(lines):
        if pat.match(l): return i
    return None
def is_gate(lines, i):
    return (i + 3 < len(lines) and '嫌悪' in lines[i + 1]
            and lines[i + 2].strip() == 'SIF CFLAG:2 <= -100'
            and lines[i + 3].strip() == 'RETURN 0')

def fix_gates():
    REMOVE = (305, 306, 307, 315, 316, 318, 321, 323, 370)
    ADD = (313,)
    cache, dirty = {}, set()
    def get(n):
        for f in able_files():
            if f not in cache: cache[f] = rd(f).replace('\r\n', '\n').split('\n')
            i = find_able(cache[f], n)
            if i is not None: return f, cache[f], i
        return None, None, None
    for n in REMOVE:
        f, lines, i = get(n)
        if lines is None: print('ABLE NOT FOUND', n); continue
        if is_gate(lines, i):
            del lines[i + 1:i + 4]; dirty.add(f); print('gate removed', n)
        else: print('gate absent:', n)
    for n in ADD:
        f, lines, i = get(n)
        if lines is None: print('ABLE NOT FOUND', n); continue
        if is_gate(lines, i): print('gate already present', n)
        else:
            lines[i + 1:i + 1] = [GATE_COMMENT, 'SIF CFLAG:2 <= -100', '\tRETURN 0']
            dirty.add(f); print('gate added', n)
    for f in dirty: backup(f); wr(f, cache[f])
    gated = []
    for f in able_files():
        lines = cache[f] if f in cache else rd(f).replace('\r\n', '\n').split('\n')
        for i, l in enumerate(lines):
            m = re.match(r'^@COM_ABLE(\d+)\b', l)
            if m and is_gate(lines, i): gated.append(int(m.group(1)))
    print('gate census (expect [300, 302, 313, 320, 390, 393, 399]):', sorted(gated))

def fix_order380():
    f380 = os.path.join(ROOT, 'ERB', 'COMF', 'COMF380.ERB')
    t = rd(f380); changed = False
    if 'CALL COM_ORDER_COMMON' not in t:
        anchor = 'CALL TRAIN_MESSAGE_B'
        assert anchor in t, 'COM380 anchor missing'
        block = (anchor + '\r\n\r\n;-------------------------------------------------\r\n'
                 ';実行できるかの判定\r\n;-------------------------------------------------\r\n'
                 'CALL COM_ORDER_COMMON\r\nSIF RESULT == 0\r\n\tRETURN 0')
        t = t.replace(anchor, block, 1); changed = True
    if '@COM_ORDER_380' not in t:
        t373 = rd(os.path.join(ROOT, 'ERB', 'COMF', 'COMF373.ERB')).replace('\r\n', '\n')
        i = t373.find('@COM_ORDER_373'); j = t373.find('\n@', i + 10)
        assert i >= 0, 'COM_ORDER_373 not found'
        body = t373[i:j if j > 0 else len(t373)].replace('@COM_ORDER_373', '@COM_ORDER_380', 1)
        t = t.rstrip('\r\n') + '\r\n\r\n' + body.rstrip('\n').replace('\n', '\r\n') + '\r\n'
        changed = True
    if changed:
        backup(f380); open(f380, 'wb').write(t.encode('cp932'))
        print('COM380 judgement installed')
    else: print('COM380 already done')
    for f in glob.glob(os.path.join(ROOT, 'ERB', 'COMORDER_*.ERB')):
        tg = rd(f)
        if 'COM_ORDER_FAILURE_GROUND' not in tg: continue
        if 'CASE 380' in tg: print('failure ground 380 already present'); return
        i = tg.find('@COM_ORDER_FAILURE_GROUND'); j = tg.find('CASEELSE', i)
        assert j > i, 'CASEELSE anchor missing'
        ins = 'CASE 380\r\n\tPRINTFORMW フェラを求めたが、%CALLNAME:TARGET%は口を固く閉ざして応じなかった…\r\n'
        backup(f); open(f, 'wb').write((tg[:j] + ins + tg[j:]).encode('cp932'))
        print('failure ground CASE 380 added'); return
    print('FAILURE GROUND FILE NOT FOUND')

if __name__ == '__main__':
    restructure_scaffolds(); fix_router(); fix_gates(); fix_order380()
    print('hated fix applied (final COM_ORDER-based design)')
