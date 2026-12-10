# -*- coding: utf-8 -*-
# @SELF_KOJO old-K route: intercept TFLAG:13==99 for hated targets -> @KOJO_HATED_CMDFAIL_K
# Plus scaffolds for all 72 chars + template.
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'cmdfail_before_20261031')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def wr(p, ls): open(p, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
def bk(p):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
if MODE in ('hook_check', 'hook_apply'):
    ek = glob.glob(os.path.join(ROOT, 'ERB', 'EVENT_K_*.ERB'))[0]
    ls = rd(ek).replace('\r\n', '\n').split('\n')
    anchor = ['ENDSELECT', '', 'TRYCALLFORM SELF_KOJO_K{NO:TARGET}']
    ins = [';嫌悪時のコマンド実行失敗（TFLAG:13 == 99）は専用口上へ',
        'IF TFLAG:13 == 99 && CFLAG:TARGET:2 <= -100',
        '\tTRYCALLFORM KOJO_HATED_CMDFAIL_K{NO:TARGET}',
        '\tSIF RESULT == 1',
        '\t\tRETURN 0',
        'ENDIF', '']
    h = find_seq(ls, anchor)
    print('self_kojo tail anchor x%d (expect 1)' % len(h))
    if MODE == 'hook_apply' and len(h) == 1:
        bk(ek)
        ls[h[0] + 2:h[0] + 2] = ins
        wr(ek, ls)
        print('HOOK APPLIED')
if MODE in ('scaf_check', 'scaf_apply'):
    BLOCK = '''
;---------------------------------------------------------
; Part 13追加2: コマンド実行失敗（条件不足で実行できなかった時）
;---------------------------------------------------------
@KOJO_HATED_CMDFAIL_K{n}
; ◆書き方: 条件不足でコマンドが実行できなかった時に言う一言。冷たい拒絶で。
RETURN 0
'''
    targets = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))):
        n = int(re.match(r'CHAR_(\d+)', os.path.basename(f)).group(1))
        if n in (1, 2): continue
        targets.append((f, n))
    tpl = glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
    targets.append((tpl[0], 1))
    done = skip = 0
    for f, n in targets:
        raw = rd(f)
        if 'KOJO_HATED_CMDFAIL_K%d' % n in raw: skip += 1; continue
        if MODE == 'scaf_apply':
            bk(f)
            text = raw.replace('\r\n', '\n').rstrip('\n') + '\n' + BLOCK.replace('{n}', str(n))
            open(f, 'wb').write(text.replace('\n', '\r\n').encode('cp932'))
        done += 1
    print('scaffold targets:', len(targets), ('would append' if MODE != 'scaf_apply' else 'appended'), done, 'skipped', skip)
