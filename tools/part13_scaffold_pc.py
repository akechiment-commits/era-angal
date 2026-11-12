# -*- coding: utf-8 -*-
# Append Part 13 scaffolds to the 70 remaining _新設 files + template (Kanae/Yuki get filled masters separately).
import glob, os, re, shutil, sys
ROOT = r'C:\Users\guile\era-angal'
BK = os.path.join(ROOT, 'tools', 'backups', 'part13_before_20261031')
os.makedirs(BK, exist_ok=True)
MODE = sys.argv[1] if len(sys.argv) > 1 else 'check'

BLOCK = '''
;=========================================================
; Part 13: 嫌悪分岐（追加分）
; 好感度 CFLAG:2 <= -100 のとき、各ディスパッチから通常口上より先に呼ばれる。
; 台詞を書いたら RETURN 1、書かない場面は RETURN 0（通常口上にフォールバック）。
;=========================================================
@KOJO_HATED_REFUSAL_K{n}
; ◆書き方: コマンドを拒んだ時の一言。SELECTCOM で分ける。CASEELSE は全コマンド共通の拒絶。
RETURN 0

@KOJO_HATED_PALAM_K{n}
; ◆書き方: パラメータが跳ねた瞬間の声。通常版（KOJO_MESSAGE_PALAMCNG）と同じく EX:0-3 の合計で絶頂を判定できる。
RETURN 0

@KOJO_HATED_ORGASM_K{n}
; ◆書き方: 絶頂した瞬間の一言。短く、乱れた声で。
RETURN 0

@KOJO_HATED_SHOOT_K{n}
; ◆書き方: 射精への反応。相手の射精は TFLAG:703（1,2=中出し 4=口内 他=体外）、自分の射精は TFLAG:10 で分ける。
RETURN 0

@KOJO_HATED_MILK_K{n}
; ◆書き方: 噴乳した瞬間の一言。
RETURN 0

@KOJO_HATED_MARK_K{n}
; ◆書き方: 刻印が付くほどの体験への反応。MARK:0（苦痛）/1（快楽）/2（屈服）の到達度で分ける。
RETURN 0

@KOJO_HATED_LEAVE_K{n}
; ◆書き方: パートナーを外された時の一言。
RETURN 0

@KOJO_HATED_APPOINT_K{n}
; ◆書き方: パートナーに選ばれた時の一言（交代・場所での指名）。
RETURN 0

@KOJO_HATED_MORNING_K{n}
; ◆書き方: 朝、パートナーとしての挨拶。
RETURN 0

@KOJO_HATED_REST_K{n}
; ◆書き方: 休憩（お休み）を告げられた時の一言。
RETURN 0

@KOJO_HATED_TAIKI_K{n}
; ◆書き方: 待機中の何気ない一言。
RETURN 0

@KOJO_HATED_EVENTCOM_K{n}
; ◆書き方: コマンド後の一言。SELECTCOM で分ける。
RETURN 0

@KOJO_HATED_COUNTER_K{n}
; ◆書き方: カウンター行動への咄嗟の一言。短く。
RETURN 0

@KOJO_HATED_FAINT_K{n}
; ◆書き方: 気絶まわりの一言。ARG で分ける（0,5=気絶時 6=療養から復帰 1=純潔喪失の発覚 2=中出しの発覚 3=行為の発覚 4=妊娠中の気絶）。
RETURN 0

@KOJO_HATED_NINSIN_K{n}
; ◆書き方: 妊娠系の場面。TFLAG:13 で分ける（20,94=妊娠発覚 98=他者の妊娠発覚 25=流産 21=出産 23=育児 22=授乳）。
RETURN 0

@KOJO_HATED_SELF_K{n}
; ◆書き方: イベント場面（SELF_KOJO_ADD と同じ TFLAG:13 で分ける）。対象の場面だけ書く。
RETURN 0
'''

def main():
    targets = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'ERB', 'CHAR', '*_新設.ERB'))):
        m = re.match(r'CHAR_(\d+)', os.path.basename(f))
        n = int(m.group(1))
        if n in (1, 2): continue
        targets.append((f, n))
    tpl = glob.glob(os.path.join(ROOT, 'ERB', 'KOUJO', 'KOUJO_TEMPLATE_*.ERB'))
    assert len(tpl) == 1, tpl
    targets.append((tpl[0], 1))
    done = skip = 0
    for f, n in targets:
        raw = open(f, 'rb').read().decode('cp932')
        if 'KOJO_HATED_REFUSAL_K%d' % n in raw and 'Part 13' in raw:
            skip += 1; continue
        if MODE == 'apply':
            d = os.path.join(BK, os.path.basename(f))
            if not os.path.exists(d): shutil.copy2(f, d)
            text = raw.replace('\r\n', '\n').rstrip('\n') + '\n' + BLOCK.replace('{n}', str(n))
            open(f, 'wb').write(text.replace('\n', '\r\n').encode('cp932'))
        done += 1
    print('targets:', len(targets), ('would append' if MODE != 'apply' else 'appended'), done, 'skipped', skip)

if __name__ == '__main__':
    main()
