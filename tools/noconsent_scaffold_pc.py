# -*- coding: utf-8 -*-
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'noconsent_before_20261031')
os.makedirs(BK, exist_ok=True)
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'
BLOCK = '''
;---------------------------------------------------------
; Part 13追加: 合意なしの脱衣（[850]で合意値に届かず脱がせた時）
; 通常の脱衣口上より先に呼ばれる。CFLAG:1299==0 が人生初回。
;---------------------------------------------------------
@KOJO_NOCONSENT_UNDRESS_K{n}
; ◆書き方: 合意を得ずに服を脱がされた時の一言。初回と2回目以降で分ける。
RETURN 0
'''
targets = []
for f in sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))):
    n = int(re.match(r'CHAR_(\d+)', os.path.basename(f)).group(1))
    if n in (1, 2): continue
    targets.append((f, n))
tpl = glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
assert len(tpl) == 1
targets.append((tpl[0], 1))
done = skip = 0
for f, n in targets:
    raw = open(f, 'rb').read().decode('cp932')
    if 'KOJO_NOCONSENT_UNDRESS_K%d' % n in raw: skip += 1; continue
    if MODE == 'apply':
        d = os.path.join(BK, os.path.basename(f))
        if not os.path.exists(d): shutil.copy2(f, d)
        text = raw.replace('\r\n', '\n').rstrip('\n') + '\n' + BLOCK.replace('{n}', str(n))
        open(f, 'wb').write(text.replace('\n', '\r\n').encode('cp932'))
    done += 1
print('targets:', len(targets), ('would append' if MODE != 'apply' else 'appended'), done, 'skipped', skip)
