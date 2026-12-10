# -*- coding: utf-8 -*-
# @KOJO_NEXT_PLAY dispatcher: hated intercept -> @KOJO_HATED_NEXTPLAY_K. Plus scaffolds x72 + template.
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'nextplay_before_20261101')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
os.makedirs(BK, exist_ok=True)
def rd(p): return open(p, 'rb').read().decode('cp932')
def bk(p):
    d = os.path.join(BK, os.path.basename(p))
    if not os.path.exists(d): shutil.copy2(p, d)
def find_seq(ls, seq):
    n = len(seq)
    return [i for i in range(len(ls) - n + 1) if ls[i:i + n] == seq]
if MODE in ('hook_check', 'hook_apply'):
    f = glob.glob(os.path.join(ROOT, 'ERB', 'YU-SYS_*.ERB'))[0]
    ls = rd(f).replace('\r\n', '\n').split('\n')
    anchor = ['@KOJO_NEXT_PLAY', 'SIF FLAG:7 <= 0', '\tRETURN 0', '', ';口上の存在判定']
    ins = [';嫌悪時は専用口上へ',
        'IF TARGET >= 0 && CFLAG:TARGET:2 <= -100',
        '\tTRYCALLFORM KOJO_HATED_NEXTPLAY_K{NO:TARGET}',
        '\tSIF RESULT == 1',
        '\t\tRETURN 0',
        'ENDIF', '']
    h = find_seq(ls, anchor)
    print('nextplay dispatcher anchor x%d (expect 1)' % len(h))
    if MODE == 'hook_apply' and len(h) == 1:
        bk(f)
        ls[h[0] + 4:h[0] + 4] = ins
        open(f, 'wb').write(('\r\n'.join(ls)).encode('cp932'))
        print('HOOK APPLIED')
if MODE in ('scaf_check', 'scaf_apply'):
    BLOCK = '''
;---------------------------------------------------------
; Part 14: 次回行動の予約が実行される時（嫌悪時）
;---------------------------------------------------------
@KOJO_HATED_NEXTPLAY_K{n}
; ◆書き方: 予約されていた行動がこれから実行される時の一言。冷たく、あるいは怯えて。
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
        if 'KOJO_HATED_NEXTPLAY_K%d' % n in raw: skip += 1; continue
        if MODE == 'scaf_apply':
            bk(f)
            text = raw.replace('\r\n', '\n').rstrip('\n') + '\n' + BLOCK.replace('{n}', str(n))
            open(f, 'wb').write(text.replace('\n', '\r\n').encode('cp932'))
        done += 1
    print('scaffold targets:', len(targets), ('would append' if MODE != 'scaf_apply' else 'appended'), done, 'skipped', skip)
