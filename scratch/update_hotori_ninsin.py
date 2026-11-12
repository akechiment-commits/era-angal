# -*- coding: utf-8 -*-
import glob, re

fpath = glob.glob('ERB/CHAR/CHAR_70_*_新設.ERB')[0]
with open(fpath, 'r', encoding='cp932') as fp:
    content = fp.read()

new_ninsin_70 = '''@KOJO_HATED_NINSIN_K70
; 意: 妊娠まわりの各場面。
; 意: 妊娠系の場面。TFLAG:13 で分岐（20,94=妊娠発覚 98=他者の妊娠発覚 25=臨月 21=出産 23=育児 22=産褥）。
SELECTCASE TFLAG:13
CASE 20, 94	; 妊娠発覚
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……はぁ……最悪ッス。よりによってあんたの子とか……悪い冗談にも程があるッスよ……」
	ELSEIF A == 1
		PRINTFORMW 「……お腹に命とか……重すぎるッス……。しかもあんたのなんて、受け入れられるわけないっしょ……」
	ELSE
		PRINTFORMW 「……っ、嘘でしょ……。無駄に体力使いたくないのに、こんなの……冗談じゃないッス……」
	ENDIF
CASE 98	; 他者の妊娠発覚
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……他の人に子を産ませたッスか。ホント最低ッスね……こっちには絶対近づかないでほしいッス」
	ELSEIF A == 1
		PRINTFORMW 「……へぇ、そうなんスか。あたしには一切関係ないんで、あっち行ってほしいッスね」
	ELSE
		PRINTFORMW 「……無駄口聞かないでほしいッス。あんたが誰と何しようが、虫唾が走るだけッスよ」
	ENDIF
CASE 25	; 臨月
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……ふぅ。お腹が重くて動けないッス……。あんたの顔見てると余計に疲れるんで、どっか行ってほしいッス……」
	ELSEIF A == 1
		PRINTFORMW 「……触らないでほしいッス。あんたの手が触れるだけで、お腹の子まで嫌がってる気がするんスよ」
	ELSE
		PRINTFORMW 「……はぁ、息苦しいッス……。もうすぐ生まれるとか……あたし、どうなっちゃうんスかね……」
	ENDIF
CASE 21	; 出産
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、つぅぅ……っ！ 痛い……痛すぎるッス……っ！ なんで……あんたなんかのために……っ！」
	ELSEIF A == 1
		PRINTFORMW 「……はぁ、はぁっ……！ 息が……っ！ 顔近づけないでほしいッス……っ、邪魔……っ！」
	ELSE
		PRINTFORMW 「……っ……ぐぅぅ……っ！ これ以上……無駄な体力……使わせないで……ッ！」
	ENDIF
CASE 23	; 育児
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あんたが近寄るとこの子が泣くッス。これ以上汚らわしい手で触らないでほしいッスね」
	ELSEIF A == 1
		PRINTFORMW 「……ミルクの時間ッス。あんたの相手してる暇も体力もないんで、邪魔しないでほしいんスけど」
	ELSE
		PRINTFORMW 「……はぁ、寝かしつけるだけで体力ゼロッスよ……。あんたに似ないでほしいッス、ホントに……」
	ENDIF
CASE 22	; 産褥
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……全身ガタガタッス……。指一本動かすのも億劫なんで……放っておいてほしいッス……」
	ELSEIF A == 1
		PRINTFORMW 「……顔も見たくないッス……。悪夢から解放されたと思ったら、身体が重くて最悪ッスよ……」
	ELSE
		PRINTFORMW 「……はぁ……っ。休ませてほしいッス……。あんたの声聞いてるだけで頭痛がするんで……」
	ENDIF
CASEELSE
	RETURN 1
ENDSELECT
RETURN 1'''

idx = content.find('@KOJO_HATED_NINSIN_K70')
assert idx != -1
next_at = content.find('\n@', idx + 10)
content = content[:idx] + new_ninsin_70 + '\n\n' + content[next_at:]

content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(fpath, 'wb') as fp:
    fp.write(content.encode('cp932'))

print('Successfully updated KOJO_HATED_NINSIN_K70!')
