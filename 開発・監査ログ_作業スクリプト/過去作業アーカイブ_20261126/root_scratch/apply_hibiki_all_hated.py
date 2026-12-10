# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: KOJO_HATED_* 群 (全17関数) 完全実装スクリプト
"""

hated_funcs_body = """@KOJO_HATED_REFUSAL_K71
; ※ 状況: 命令・コマンドの実行を拒んだ瞬間（嫌悪時）。
SELECTCASE SELECTCOM
CASE 6	; キス
	PRINTFORMW 「……っ！ 近寄らないで！ あんたとキスなんて、死んでも嫌！」
CASE 20, 21, 22, 23, 24, 25, 26, 27, 28, 29	; 性交系
	PRINTFORMW 「……冗談じゃない。あんたなんかに抱かれるくらいなら、舌噛み切ってやる……！」
CASE 30, 31, 32, 191, 192	; 奉仕系
	PRINTFORMW 「……ふざけないで。誰があんたの相手なんてするか……！」
CASE 2	; アナル
	PRINTFORMW 「……っ！ 触らないで！ 気持ち悪い……っ！」
CASE 11, 13, 19	; 道具
	PRINTFORMW 「……そんなもの近づけないで！ 虫唾が走る……！」
CASEELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……拒否する。あんたの命令なんか聞く気はない」
	ELSEIF A == 1
		PRINTFORMW 「やめて。うちを無理やり従わせようになんて思わないで」
	ELSE
		PRINTFORMW 「……っ、触るな！ 二度と近づかないで……！」
	ENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_ORGASM_K71
; ※ 状況: 嫌悪状態のまま絶頂させられた瞬間。
IF V
	PRINTFORMW 「……っ、あぁっ……！ 嫌だ……っ、こんなの……っ、あんたなんかに……っ！」
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……！ くそっ……！ 身体が……言うこと利かない……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……やだ……っ！ 止まれ……っ！ こんなの……うちじゃない……っ！」
	ELSE
		PRINTFORMW 「……っ、あぐ……っ！ あんたの思い通りになんて……っ！」
	ENDIF
ENDIF
RETURN 1


@KOJO_HATED_SHOOT_K71
; ※ 状況: 射精の瞬間。
IF TFLAG:10
	PRINTFORMW 「……っ！ 最低……っ、こんな屈辱……絶対に忘れない……！」
ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ！ 中に……出すな……っ！ 汚らわしい……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ、最低……！ 今すぐ全部……掻き出したい……っ！」
	ELSE
		PRINTFORMW 「あんたの種なんて……っ！ 絶対に許さない……っ！」
	ENDIF
ELSEIF TFLAG:703 == 4
	PRINTFORMW 「……っ、げほっ……！ 吐き気がする……っ、最低……！」
ELSE
	PRINTFORMW 「……っ！ 汚い……っ、こっちに飛ばさないで……！」
ENDIF
RETURN 1


@KOJO_HATED_MILK_K71
; ※ 状況: 噴乳時。
A = RAND:3
IF A == 0
	PRINTFORMW 「……っ、見ないで……！ あんたに見せるためじゃない……っ！」
ELSEIF A == 1
	PRINTFORMW 「……なんで、こんな……っ。最低……早く終わらせて……っ」
ELSE
	PRINTFORMW 「……っ、触らないで……！ 気持ち悪い……っ」
ENDIF
RETURN 1


@KOJO_HATED_LEAVE_K71
; ※ 状況: パートナーから外された時。
PRINTFORMW 「……やっと解放されるのね。二度と関わらないで」
RETURN 1


@KOJO_HATED_APPOINT_K71
; ※ 状況: パートナーに選ばれた時。
PRINTFORMW 「……またうちを呼んだの？ 本当にしつこいね」
RETURN 1


@KOJO_HATED_MORNING_K71
; ※ 状況: 朝、パートナーとして挨拶。
A = RAND:3
IF A == 0
	PRINTFORMW 「……おはよう。用がないなら話しかけないで」
ELSEIF A == 1
	PRINTFORMW 「……あんたの顔、朝から見たくないんだけど」
ELSE
	PRINTFORMW 「……さっさと部活に行かせて。ここに居たくない」
ENDIF
RETURN 1


@KOJO_HATED_REST_K71
; ※ 状況: 休憩。
PRINTFORMW 「……休憩？ 勝手にすれば。うちは一人にして」
RETURN 1


@KOJO_HATED_TAIKI_K71
; ※ 状況: 待機中のつぶやき。
PRINTFORMW 「……ため息しか出ない。早くここから抜け出したい……」
RETURN 1


@KOJO_HATED_EVENTCOM_K71
; ※ 状況: 日常コマンド終了時。
PRINTFORMW 「……馴れ馴れしくしないで。あんたと馴れ合う気はない」
RETURN 1


@KOJO_HATED_COUNTER_K71
; ※ 状況: カウンター行動時。
PRINTFORMW 「……触らないでって言ったでしょ。近づかないで！」
RETURN 1


@KOJO_HATED_FAINT_K71, ARG
; ※ 状況: 気絶・疲労・療養（嫌悪時）
SELECTCASE ARG
CASE 0, 5
	PRINTFORMW 「……っ、もう……限界……。あんたの顔なんか……見たくも……ない……」
CASE 1
	PRINTFORMW 「……っ、体が動かない……。でも、あんたの手なんて……借りない……」
CASE 2
	PRINTFORMW 「……っ、あぁ……。なんで……こんなことに……っ」
CASE 3
	PRINTFORMW 「……触らないで……。倒れるときくらい、放っておいて……」
CASE 4
	PRINTFORMW 「……嘘でしょ……あんたの子なんて……絶対に嫌……っ！」
CASE 6
	PRINTFORMW 「……戻ってきたけど、あんたに付き合う気はないから」
CASEELSE
	PRINTFORMW 「……保健室に行く。あんたのいないところで休ませて」
ENDSELECT
RETURN 1


@KOJO_HATED_NINSIN_K71
; ※ 状況: 妊娠時。
PRINTFORMW 「……あんたの子を身籠るなんて……悪夢だ……っ」
RETURN 1


@KOJO_HATED_SELF_K71
; ※ 状況: SELF系イベント（夜這い等）時の嫌悪。
PRINTFORMW 「……入ってこないで！ 最低……っ、出て行ってよ！」
RETURN 1


@KOJO_HATED_UNDRESS_K71
; ※ 状況: 嫌悪状態で服を脱がされた。
PRINTFORMW 「……服を脱がすな！ じろじろ見るな……っ！」
RETURN 1


@KOJO_NOCONSENT_UNDRESS_K71
; ※ 状況: 通常状態だが合意なく服を脱がされた。
PRINTFORMW 「……無理やり脱がすなんて、最低！ 触らないで……っ！」
RETURN 1


@KOJO_HATED_CMDFAIL_K71
; ※ 状況: 実行判定失敗。
PRINTFORMW 「……嫌だって言ってるでしょ。あんたの思い通りになんてならない」
RETURN 1"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    text = f.read()

start_marker = '@KOJO_HATED_REFUSAL_K71'
end_marker = '@KOJO_MEMORY_ERASE_K71'

idx_start = text.find(start_marker)
idx_end = text.find(end_marker)

assert idx_start != -1, "start_marker not found"
assert idx_end != -1, "end_marker not found"

new_text = text[:idx_start] + hated_funcs_body + '\n\n\n' + text[idx_end:]

with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.write(new_text)

print("Successfully replaced all KOJO_HATED_* stubs with fully implemented functions in CHAR_71.")
