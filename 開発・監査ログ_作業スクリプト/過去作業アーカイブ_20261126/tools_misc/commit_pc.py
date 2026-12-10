# -*- coding: utf-8 -*-
# Cleanup scratch + two explicit-path commits on the PC. Never git add -A.
import os, shutil, subprocess
ROOT = r'C:\Users\guile\era-angal'
os.chdir(ROOT)
def run(*a):
    r = subprocess.run(a, capture_output=True)
    print('$', a[0], a[1] if len(a) > 1 else '', '->', r.returncode)
    return r
# 1) remove my scratch (keep tools/backups/* and the apply scripts)
SCRATCH = ['stage_kanae.ERB', 'stage_yuki.ERB', 'stage_template.ERB', 'inspect1.py',
           'fetch_targets.py', 'place_masters.py', 'gitstat.py', 'gitstat_out.txt',
           'probe2.py', 'probe2_out.txt', 'probe3.py', 'probe3_out.txt',
           'probe4.py', 'probe4_out.txt', 'probe5.py', 'probe5_out.txt',
           'yusys_head.py', 'yusys_head_out.txt', 'deadcode_out.txt',
           'static_out.txt', 'loadtest_out.txt']
for s in SCRATCH:
    p = os.path.join(ROOT, 'tools', s)
    if os.path.exists(p): os.remove(p)
shutil.rmtree(os.path.join(ROOT, 'tools', 'stage_out'), ignore_errors=True)
print('scratch cleaned')
# 2) parse status (raw UTF-8 paths)
out = run('git', '-c', 'core.quotepath=false', 'status', '--porcelain').stdout.decode('utf-8')
entries = []
for l in out.split('\n'):
    if len(l) > 3:
        entries.append((l[:2], l[3:].strip()))
tracked = [(c, p) for c, p in entries if not c.startswith('??')]
print('tracked changes:', len(tracked))
# 3) commit 1: dead code (deletions + YU-CTION/YU-SYS/EVENT_S)
def is_dead(p):
    base = os.path.basename(p)
    return (base.startswith(('CONCERT_', 'DATE_QUIZ_', 'EVENT_SHOOT_CC_', 'GYOSYO_',
                             'MARUBATSU_GAME_', 'TALK_GAME_', 'YU-CTION_', 'YU-SYS_', 'EVENT_S_')))
c1 = [p for c, p in tracked if is_dead(p)]
c2 = [p for c, p in tracked if not is_dead(p)]
print('commit1 paths:', len(c1), '| commit2 paths:', len(c2))
m1 = os.path.join(ROOT, 'tools', 'msg1.txt')
open(m1, 'w', encoding='utf-8').write(
    'refactor: 検証済み死にコードを削除（6ファイル＋79関数＋到達不能CALL 3件）\n\n'
    'まるばつ/トークゲーム/コンサート/デートクイズ/行商/撮影CCの6ファイルを削除。\n'
    'YU-CTION 58関数、YU-SYS 予約クラスタ11関数＋EVENTフック内のCFLAG:70==2ゲート付きCALL 3件'
    '（CFLAG:70は=1しか代入されず発火不能）、DAILY_LIFE_A-E、STAGE 3関数、EVENT_S 1関数、'
    'カジノ UNDERGROUND_PENALTY_CHECK を削除。削除前にPC実ツリーで参照0件を再検証済み。\n'
    '@SCHOOL_LIFE_EVENT はユーザー指示により温存。削除ファイルは tools/backups/deadcode_removed_20261031 に退避。\n')
run('git', 'add', '--', *c1)
r = run('git', 'commit', '-F', m1)
print(r.stdout.decode('utf-8', errors='replace')[:300])
m2 = os.path.join(ROOT, 'tools', 'msg2.txt')
open(m2, 'w', encoding='utf-8').write(
    'feat: 嫌われ分岐の最終設計＋助手実行分岐（Part12）＋非調教ブロックを実装\n\n'
    '嫌われ（好感度CFLAG:2<=-100）: 新設ファイルPart11の対象コマンドをCOM_ORDER有無で再編'
    '（CASE {0,1,4,5,8,191,301,303,311}＋反応500-509）、COM_ABLEゲートは判定なし社交コマンドのみ'
    '（300/302/313/320/390/393/399）、日常380にCOM_ORDER_380（V=105）を新設。\n'
    '助手分岐Part12: ASSIPLAY時は対象の口上を優先（レズっ気ABL:9で分岐、助手の呼称はAITE_YOBI経由）。\n'
    '非調教ブロック: 部活/行事/試験/定期戦デッキ/イベントボード/裏カジノ/昼食/待機行動/日常生活/'
    '朝イベント/遭遇ガチャ/強制産卵を選択・選出時点で除外。かなえ・ゆきは台詞記入済み。\n')
run('git', 'add', '--', *c2)
r = run('git', 'commit', '-F', m2)
print(r.stdout.decode('utf-8', errors='replace')[:300])
os.remove(m1); os.remove(m2)
out = run('git', 'log', '--oneline', '-4').stdout.decode('utf-8', errors='replace')
print(out)
out = run('git', '-c', 'core.quotepath=false', 'status', '--porcelain').stdout.decode('utf-8', errors='replace')
print('--- remaining status ---')
print(out[:1500])
