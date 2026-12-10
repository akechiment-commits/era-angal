# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 6 生成スクリプト (HATED_*_K70 関数群)

part6_code = """
;============================================================
; 嫌悪時の各イベント・状況口上
;============================================================
@KOJO_HATED_REFUSAL_K70
; 拒絶時
SELECTCASE SELECTCOM
CASE 6	; キス
	PRINTFORMW 「……っ！ 近寄らないでほしいッス！ あんたとキスなんて、冗談でも御免ッスよ！」
CASE 20, 21, 22, 23, 24, 25, 26, 27, 28, 29	; 挿入系
	PRINTFORMW 「……ふざけないで。あんたなんかに抱かれるくらいなら、舌噛み切って死ぬッス……！」
CASE 30, 31, 32, 191, 192	; 奉仕系
	PRINTFORMW 「……触るなッス。誰があんたのモノなんか奉仕すると思うんスか……っ！」
CASE 2	; アナル
	PRINTFORMW 「……っ！ 触らないで！ 気持ち悪いッス……っ！」
CASE 11, 13, 19	; 拘束・道具
	PRINTFORMW 「……そんなの近づけないでほしいッス！ 狂ってるッスよ……っ！」
CASEELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……拒否するッス。あんたの命令なんか聞く気はないッスよ」
	ELSEIF A == 1
		PRINTFORMW 「やめてほしいッス。あたしを無理やり従わせようなんて思わないで」
	ELSE
		PRINTFORMW 「……っ、触るな！ 二度と近づかないでほしいッス……っ！」
	ENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_ORGASM_K70
; 強制絶頂時
IF V
	PRINTFORMW 「……っ、あ……っ！ ……っ、なんで……あんたなんかに……中をイカされなきゃいけないんスか……っ！」
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、くぅ……っ！ ……っ！ 体が……勝手に震えて……っ、悔しい……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……やだ……っ！ 止まらない……っ！ なんで……なんでこんな……っ！」
	ELSE
		PRINTFORMW 「……っ、あ……っ！ あんたの思い通りになんて……なりたくないのに……っ！」
	ENDIF
ENDIF
RETURN 1


@KOJO_HATED_SHOOT_K70
; 射精時
IF TFLAG:10
	PRINTFORMW 「……っ！ 最低……っ、こんな屈辱……絶対に忘れないッスからね……っ！」
ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ！ 中に……出すなッス……っ！ 汚らわしい……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ、最悪ッス……っ！ 全部……掻き出したい……っ！」
	ELSE
		PRINTFORMW 「あんたの子供なんて……絶対に産まないッスからね……っ！」
	ENDIF
ELSEIF TFLAG:703 == 4
	PRINTFORMW 「……っ、口に……っ！ 吐き気がするッス……最低……っ！」
ELSE
	PRINTFORMW 「……っ！ ……っ、体に飛ばさないでほしいッス……汚い……っ！」
ENDIF
RETURN 1


@KOJO_HATED_MILK_K70
; 搾乳時
A = RAND:3
IF A == 0
	PRINTFORMW 「……っ、なんで……っ！ あんたに見せるための母乳じゃないッス……っ！」
ELSEIF A == 1
	PRINTFORMW 「……やめて、お願いだから……っ。最低ッス……搾り取らないで……っ」
ELSE
	PRINTFORMW 「……っ、触らないでほしいッス……っ！ 気持ち悪い……っ」
ENDIF
RETURN 1


@KOJO_HATED_LEAVE_K70
; パートナー解除時
PRINTFORMW 「……やっと解放されるッスね。二度と関わらないでほしいッス」
RETURN 1


@KOJO_HATED_APPOINT_K70
; パートナー任命時
PRINTFORMW 「……嫌がらせッスか？ 本当にいい性格してるッスね」
RETURN 1


@KOJO_HATED_MORNING_K70
; 朝の挨拶（嫌悪）
A = RAND:3
IF A == 0
	PRINTFORMW 「……おはようッス。用がないなら話しかけないでほしいッスよ」
ELSEIF A == 1
	PRINTFORMW 「……あんたの顔、朝から見たくなかったッスね」
ELSE
	PRINTFORMW 「……あっち行っててほしいッス。視界に入らないで」
ENDIF
RETURN 1


@KOJO_HATED_REST_K70
; 休憩時
PRINTFORMW 「……休憩？ 結構ッス。あたしは一人にしてほしいッスね」
RETURN 1


@KOJO_HATED_TAIKI_K70
; 待機時
PRINTFORMW 「……ため息しか出ないッス。早くここから抜け出したいッスよ……」
RETURN 1


@KOJO_HATED_EVENTCOM_K70
; イベント終了時
PRINTFORMW 「……馴れ馴れしくしないでほしいッス。あんたと一緒に喜ぶ気なんてサラサラないッス」
RETURN 1


@KOJO_HATED_COUNTER_K70
; カウンター時
PRINTFORMW 「……触らないでって言ったっしょ？ 近づくなッス！」
RETURN 1


@KOJO_HATED_FAINT_K70, ARG
; 気絶・消耗時
SELECTCASE ARG
CASE 0, 5
	PRINTFORMW 「……っ、あ……視界が……。あんたの顔なんか……見たくも……ないッス……」
CASE 1
	PRINTFORMW 「……っ、足が……すくむ……っ。でも、あんたの助けなんて……絶対に借りないッス……」
CASE 2
	PRINTFORMW 「……っ、あ……っ。なんで……こんな奴に……っ」
CASE 3
	PRINTFORMW 「……っ、触らないで……っ。倒れるくらい、放っておいてほしいッス……」
CASE 4
	PRINTFORMW 「……死んでも……あんたの子供なんて……絶対に嫌ッス……っ！」
CASE 6
	PRINTFORMW 「……目覚めたッスけど、あんたに付き合う気はないッスよ」
CASEELSE
	PRINTFORMW 「……図書室に行くッス。あんたのいないところで休ませてほしいッスね」
ENDSELECT
RETURN 1


@KOJO_HATED_NINSIN_K70
; 妊娠時
PRINTFORMW 「……あんたの子供を身籠るなんて……悪夢以外の何物でもないッスよ……っ」
RETURN 1


@KOJO_HATED_SELF_K70
; SELF時
PRINTFORMW 「……見てんじゃないッスよ！ 最低……っ、あっち行って！」
RETURN 1


@KOJO_HATED_UNDRESS_K70
; 脱衣時
PRINTFORMW 「……脱がすなッス！ ジロジロ見るな……っ！」
RETURN 1


@KOJO_NOCONSENT_UNDRESS_K70
; 無同意脱衣時
PRINTFORMW 「……勝手に服を剥ぐなんて、正気ッスか!? 触らないで……っ！」
RETURN 1


@KOJO_HATED_CMDFAIL_K70
; コマンド失敗時
PRINTFORMW 「……失敗してやんの。あんたの思い通りになんて、なるわけないっしょ」
RETURN 1


@KOJO_MEMORY_ERASE_K70
; 記憶消去
RETURN 0
"""

with open('scratch/part6_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part6_code)
print('Part 6 saved to scratch/part6_hotori_utf8.txt')
