# -*- coding: utf-8 -*-
import glob, subprocess
ROOT = r'C:\Users\guile\era-angal'
def find(rel_prefix):
    hits = glob.glob(ROOT + '\\' + rel_prefix + '*.ERB')
    assert len(hits) == 1, (rel_prefix, hits); return hits[0]
p_loc = find(r'ERB\LOCATION_EVENT_')
p_cas = find(r'ERB\CASINO_UNDERGROUND_')
p_shp = find(r'ERB\SHOP_ITEM_')
def rd(p): return open(p, 'rb').read().decode('cp932').replace('\r\n', '\n').split('\n')
# spot-check restored regions + block balance for the 3 files
OP = ('IF ', 'SELECTCASE', 'FOR ', 'REPEAT', 'WHILE', 'DO ')
for p in (p_loc, p_cas, p_shp):
    ls = rd(p); bal = 0; mn = 0; name = p.split('\\')[-1]
    for l in ls:
        s = l.strip()
        if s.startswith('ENDIF') or s in ('ENDSELECT',) or s.startswith('NEXT') or s.startswith('LOOP') or s.startswith('WEND'): bal -= 1
        elif s.startswith(OP) or s == 'SELECTCASE': bal += 1
        mn = min(mn, bal)
    print('BALANCE', name.encode('cp932', 'replace').decode('cp932', 'replace')[:20], 'final', bal, 'min', mn)
ls = rd(p_loc)
for i, l in enumerate(ls):
    if 'OUTING_ENCOUNTER_GACHA' in l and 'CALL' in l:
        print('GACHA-NOW:', repr(ls[i-1]), '|', repr(l))
msgs = 'fix: 前提誤りだった嫌悪ブロック3件を撤回\n\n'
msgs += '- 遭遇ガチャ: ゲートを撤回（ガチャは引けるのが正仕様）\n'
msgs += '- 裏カジノ入口ブロック+破産保険: 撤回（入口はカジノコマンド390側で既にゲート済み）\n'
msgs += '- 強制産卵の対象除外: 撤回'
paths = [p_loc, p_cas, p_shp]
print(subprocess.run(['git', '-C', ROOT, 'add', '--'] + paths, capture_output=True, text=True).returncode)
r = subprocess.run(['git', '-C', ROOT, 'commit', '-m', msgs], capture_output=True, text=True)
print(r.returncode); print(r.stdout[-400:]); print(r.stderr[-200:])
r = subprocess.run(['git', '-C', ROOT, 'log', '--oneline', '-3'], capture_output=True, text=True)
print(r.stdout)
r = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain', '--untracked-files=no'], capture_output=True, text=True)
print('tracked-dirty:', repr(r.stdout[:200]))
