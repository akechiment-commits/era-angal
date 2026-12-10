# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: KOJO_HATED_COM_K71 および PARTNER / START / END 適用スクリプト
"""
import glob
import re

hated_com_body = """@KOJO_HATED_COM_K71
;コマンド（好感度 CFLAG:2 <= -100 のとき通常より優先）
SELECTCASE SELECTCOM
	CASE 0	;愛撫（胸以外）
		; 触られる側
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……触らないで。あんたの手が触れるだけで、吐き気がする」
		ELSEIF A == 1
			PRINTFORMW 「やめて……っ！ 気安く触るな……っ！」
		ELSE
			PRINTFORMW 「……好きにすればいいでしょ。でも、うちの心まで触れると思わないで」
		ENDIF
	CASE 1	;クンニ
		; 舐められる側
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、最低……！ そこから離れて……っ！」
		ELSEIF A == 1
			PRINTFORMW 「やめて……っ！ そんな目で見ないで……っ！」
		ELSE
			PRINTFORMW 「……あんたなんかに……舐められて……っ、屈辱だ……っ」
		ENDIF
	CASE 4	;フェラ
		; 【受け】プレイヤーが意に沿わないキャラの男根に奉仕・フェラ。
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、ふざけないで。誰があんたなんかの……っ」
		ELSEIF A == 1
			PRINTFORMW 「……近寄らないで。押し付けないでよ……っ」
		ELSE
			PRINTFORMW 「……汚らわしい……っ。早く終わらせて……」
		ENDIF
	CASE 5	;胸愛撫
		; 揉まれる側
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……引っ張らないで。痛い……っ」
		ELSEIF A == 1
			PRINTFORMW 「触るな……っ！ あんたなんかに触らせるために鍛えた体じゃない……っ！」
		ELSE
			PRINTFORMW 「……っ、離して……っ！ 気持ち悪い……」
		ENDIF
	CASE 8	;指挿入
		; 指される側
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 入れてこないで……っ！」
		ELSEIF A == 1
			PRINTFORMW 「やめろ……っ！ 乱暴に扱わないで……っ！」
		ELSE
			PRINTFORMW 「……あんたの手、本当に大嫌い……っ」
		ENDIF
	CASE 191	;手コキ
		; 【受け】プレイヤーが意に沿わないキャラの男根。
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……触りたくもないのに……っ」
		ELSEIF A == 1
			PRINTFORMW 「……これで気が済むの？ 最低……」
		ELSE
			PRINTFORMW 「……あんたの物なんて、見たくもない……」
		ENDIF
	CASE 301	;会話
		; 日常系。言葉への拒絶
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……話しかけないで。用がないなら放っておいて」
		ELSEIF A == 1
			PRINTFORMW 「あんたの声を聞くだけで、イライラする」
		ELSE
			PRINTFORMW 「……雑談？ あんたと話すことなんて何一つない」
		ENDIF
	CASE 303	;スキンシップ
		; 日常系。接触への拒絶
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 触らないで！ 馴れ馴れしくしないでよ！」
		ELSEIF A == 1
			PRINTFORMW 「近寄らないで。あんたの体温が移るだけで虫唾が走る」
		ELSE
			PRINTFORMW 「……触られた場所、今すぐ水で洗い流したい……」
		ENDIF
	CASE 311	;甘い言葉
		; 日常系。甘い言葉への不信と拒絶
		A = RAND:3
		IF A == 0
			PRINTFORMW 「甘い言葉なんて、反吐が出る……。騙されないよ」
		ELSEIF A == 1
			PRINTFORMW 「……ふん。口先だけならなんとでも言えるよね」
		ELSE
			PRINTFORMW 「何を言われても無駄。あんたのことは大嫌いだから」
		ENDIF
	CASEELSE	;派生コマンド（500-509等）
		; 派生コマンド（500-509等）への冷淡な反応
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……何をする気？ 近づかないでよ」
		ELSEIF A == 1
			PRINTFORMW 「……さっさと終わらせて。あんたの顔、見ていたくない」
		ELSE
			PRINTFORMW 「……っ、ふざけないで。絶対に許さないから……」
		ENDIF
ENDSELECT
RETURN 0

@KOJO_HATED_PARTNER_K71
; ※ 状況: 連れていく相手のパートナーに選ばれた直後の一言。冷淡と諦め。
;調教パートナーに選んだ時（好感度 CFLAG:2 <= -100 のとき通常より優先）
PRINTFORMW 「……うちを選んだの？ 悪趣味だね」
PRINTFORMW 「一緒に過ごせばいいんでしょ。……無駄口はきかないで」
PRINTFORMW 「……わかったよ。命令なら従うけど……期待はしないで」
RETURN 1

@KOJO_HATED_START_K71
; ※ 状況: 嫌悪状態で調教が始まる瞬間の一言。これから始まることへの拒絶と冷淡。
;調教開始（調教・一緒に過ごす開始）（好感度 CFLAG:2 <= -100 のとき通常より優先）
PRINTFORMW 「……始める気？ 早く終わらせて」
PRINTFORMW 「……抵抗しても無駄なのはわかってる。でも、心までは売らない」
PRINTFORMW 「……あんたの思い通りになんて、絶対にならないから」
RETURN 1

@KOJO_HATED_END_K71
; ※ 状況: 嫌悪状態で調教終了の一言。解放への安堵、軽蔑と冷淡。
;調教終了（好感度 CFLAG:2 <= -100 のとき通常より優先）
PRINTFORMW 「……やっと終わったの？ 二度と触らないで」
PRINTFORMW 「……もう用はないでしょ。さっさと出て行って」
PRINTFORMW 「……早くプールで全身洗い流したい……」
RETURN 1"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

start_idx = None
end_idx = None

for i, line in enumerate(lines):
    if line.startswith('@KOJO_HATED_COM_K71'):
        start_idx = i
    if start_idx is not None and i > start_idx:
        if line.startswith('@KOJO_ASSI_COM_K71'):
            # その直前のコメントヘッダーまで
            # 上に遡って ;==== を見つける
            for j in range(i-1, start_idx, -1):
                if lines[j].startswith(';===='):
                    end_idx = j
                    break
            break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in hated_com_body.split('\n')] + ['\n\n'] + lines[end_idx:]

# 重複チェック
new_dialogues = []
for l in hated_com_body.split('\n'):
    m = re.search(r'PRINTFORMW? 「(.*?)」', l)
    if m:
        new_dialogues.append(m.group(1))

print(f"Total new dialogues: {len(new_dialogues)}")

all_other_dialogues = set()
for path in glob.glob('ERB/CHAR/CHAR_*_新設.ERB'):
    if 'CHAR_71' in path:
        continue
    with open(path, 'r', encoding='cp932', errors='ignore') as f:
        for line in f:
            m = re.search(r'PRINTFORMW? 「(.*?)」', line)
            if m:
                all_other_dialogues.add(m.group(1))

dupes = [d for d in new_dialogues if d in all_other_dialogues]
if dupes:
    print(f"WARNING: Found {len(dupes)} duplicate dialogues!")
    for d in dupes:
        print("  DUPE:", d)
    raise Exception("Duplication detected!")
else:
    print("Overlap check passed: 0 duplicate dialogues with other characters!")

for d in new_dialogues:
    if '~' in d:
        raise Exception(f"Found ASCII tilde in dialogue: {d}")
print("Tilde check passed: 0 ASCII tildes!")

with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(new_lines)

print("Successfully written to", target_file)
