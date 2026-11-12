# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 4 & 5 生成スクリプト (HATED_COM & ASSI_COM)

part4_5_code = """
;============================================================
; 嫌悪時（好感度-100以下）の個別コマンド口上
;============================================================
@KOJO_HATED_COM_K70
SELECTCASE SELECTCOM
	CASE 0	; 愛撫
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……触らないでほしいッス。鳥肌が立って、虫唾が走るッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「……っ！ 汚い手でベタベタ触るなッス……！ 離れて……！」
		ELSE
			PRINTFORMW 「……好きにすればいいッスよ。でも、あたしの心まで手に入ったなんて思わないでほしいッス」
		ENDIF
	CASE 1	; クンニ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 最低……っ、あっちいってほしいッス……っ！」
		ELSEIF A == 1
			PRINTFORMW 「……やめて……っ。そんな卑しい目で、あたしのそこを見ないでほしいッス……っ」
		ELSE
			PRINTFORMW 「……っ、あんたなんかに舐められて……屈辱で死にそうッスよ……っ」
		ENDIF
	CASE 4	; フェラ（女性側が愛撫を受ける側）
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? 口で……っ、そんなとこ吸わないでほしいッス……っ！ 気持ち悪い……っ！」
		ELSEIF A == 1
			PRINTFORMW 「……やめて……っ！ あんたの舌で犯されるなんて……吐き気がするッス……っ！」
		ELSE
			PRINTFORMW 「……っ、あ……吸い付かないで……っ。体が熱くなるの……悔しいッスよ……っ」
		ENDIF
	CASE 5	; 胸
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、揉まないでほしいッス。痛いだけッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「触るなッス……っ！ あんたなんかに触らせる胸なんて、ないッスよ……っ！」
		ELSE
			PRINTFORMW 「……っ、手をどけてほしいッス……。胸糞悪いッスね……」
		ENDIF
	CASE 8	; 指挿入
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 入れてこないで……っ、気持ち悪いッス……っ！」
		ELSEIF A == 1
			PRINTFORMW 「やめろッス……っ！ 乱暴に掻き回さないでほしいッス……っ！」
		ELSE
			PRINTFORMW 「……っ、あんたの指が入ってくるたびに……全身が拒絶反応起こしてるッスよ……」
		ENDIF
	CASE 191	; 手コキ（女性側が愛撫を受ける側）
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 手で……弄らないで……っ！ 勝手に触るなッス……っ！」
		ELSEIF A == 1
			PRINTFORMW 「……やめてほしいッス……！ あんたの手で快感を擦りつけられるなんて……拷問ッスよ……っ！」
		ELSE
			PRINTFORMW 「……っ、あ……っ。急所に触るなッス……っ、汚らわしい……っ！」
		ENDIF
	CASE 301	; 会話
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……話しかけないでほしいッス。用がないなら、あっち行っててほしいッスよ」
		ELSEIF A == 1
			PRINTFORMW 「あんたの声を聞くだけで、頭痛がしてくるッス」
		ELSE
			PRINTFORMW 「……雑談？ あんたと話すことなんて、何一つないッスよ」
		ENDIF
	CASE 303	; スキンシップ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ！ 近づかないでほしいッス！ 馴れ馴れしく触るなッス！」
		ELSEIF A == 1
			PRINTFORMW 「距離を取ってほしいッス。あんたの体温が伝わってくるだけで吐きそうッスよ」
		ELSE
			PRINTFORMW 「……触らないで。省エネのあたしでも、殴りたくなる衝動を抑えるのに必死なんスから」
		ENDIF
	CASEELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……勝手にすればいいッスよ。あたしは心を閉ざして、やり過ごすだけッスから」
		ELSEIF A == 1
			PRINTFORMW 「……最低ッスね。あんたの顔、二度と見たくないッスよ」
		ELSE
			PRINTFORMW 「……ふん。せいぜい楽しめばいいッスよ、悪趣味な人間ッスね」
		ENDIF
ENDSELECT
RETURN 1

@KOJO_HATED_PARTNER_K70
A = RAND:3
IF A == 0
	PRINTFORMW 「……パートナーに選ぶとか、正気ッスかね？ 本当に悪趣味ッスよ」
ELSEIF A == 1
	PRINTFORMW 「……はぁ。断れないのが悔しいッスね……近づかないでほしいッス」
ELSE
	PRINTFORMW 「……あたしを巻き込まないでほしいッス。話しかけないで、さっさと済ませてほしいッスね」
ENDIF
RETURN 1

@KOJO_HATED_START_K70
A = RAND:3
IF A == 0
	PRINTFORMW 「……また始まるんスね。無駄口は叩かないでほしいッス、虫唾が走るッスから」
ELSEIF A == 1
	PRINTFORMW 「……終わったら即座に出ていくッスからね。触るなら、手早く済ませてほしいッス」
ELSE
	PRINTFORMW 「……ふあぁ……。あんたの相手をするの、人生最大のエネルギーの無駄遣いッスよ」
ENDIF
RETURN 1

@KOJO_HATED_END_K70
A = RAND:3
IF A == 0
	PRINTFORMW 「……やっと終わったッスね。二度とあたしの前に現れないでほしいッス」
ELSEIF A == 1
	PRINTFORMW 「……っ、服を着るッス。あんたと同じ空気を吸うのも息苦しいッスよ」
ELSE
	PRINTFORMW 「……帰るッス。あんたに割く時間なんて、一秒たりともないッスからね」
ENDIF
RETURN 1


;============================================================
; 助手実行口上
;============================================================
@KOJO_ASSI_COM_K70
CALL AITE_YOBI, 70, ASSI
LOCALS '= @"%RESULTS%"
SELECTCASE SELECTCOM
	CASE 0	; 愛撫
		IF ABL:9 <= 2
			PRINTFORMW 「おっと、あたしが触る番ッスね。%LOCALS%、力抜いていいッスよ〜」
			PRINTFORMW 「ん〜、女の子の肌ってすべすべしてて気持ちいいッスねぇ……よしよしッス」
		ELSE
			PRINTFORMW 「ふふっ、%LOCALS%の可愛いとこ、優しく撫で撫でしてあげるッス♪」
			PRINTFORMW 「んふふ、吐息が漏れてるッスねぇ。おねえさんの愛撫、極楽っしょ？」
		ENDIF
	CASE 1	; クンニ
		IF ABL:9 <= 2
			PRINTFORMW 「おおう……女の子のそこを舐めるんスか？ ちょ、ちょっと緊張するッスね……んちゅ」
			PRINTFORMW 「んむ……っ。%LOCALS%、ビクッて跳ねたッスね。痛くないッスかね……？」
		ELSE
			PRINTFORMW 「ぺろ……ちゅる……♪ %LOCALS%の蜜、甘酸っぱくて癖になりそうッスねぇ♪」
			PRINTFORMW 「ふふっ、舌先でチロチロ転がしてあげるッス。いっぱい喘いでいいッスよ〜♪」
		ENDIF
	CASE 4	; クンニ（相手から受ける側）
		IF ABL:9 <= 2
			PRINTFORMW 「んひっ!? %LOCALS%、そ、そこ舐めるの……っ!? 恥ずかしいッスよぉ……！」
		ELSE
			PRINTFORMW 「あぁん……っ、%LOCALS%の舌遣い、すっごく上手ッスね……とろけちゃうッス……♪」
		ENDIF
	CASE 5	; 胸
		IF ABL:9 <= 2
			PRINTFORMW 「お胸を揉むッスよ〜。おぉ……%LOCALS%の胸、柔らかくてマシュマロみたいッスね」
			PRINTFORMW 「あたしの胸よりずっと立派ッスねぇ……ちょっと羨ましいッスよ」
		ELSE
			PRINTFORMW 「んふふ、先っぽを指先でツンツンしちゃうッス♪ %LOCALS%、ピンって立ってきたっしょ？」
			PRINTFORMW 「ふあぁ、揉み心地最高ッスねぇ。手のひら全体で包み込んじゃうッスよ♪」
		ENDIF
	CASE 6	; キス
		IF ABL:9 <= 2
			PRINTFORMW 「ん、ちゅ……。ふふ、女の子同士のキスも、柔らかくて悪くないッスね」
			PRINTFORMW 「%LOCALS%、顔真っ赤っしょ？ おねえさんもちょっと照れるッスよ」
		ELSE
			PRINTFORMW 「んむ……ちゅる……♪ %LOCALS%の唇、すっごく甘いッスね……もっと舌絡めるッスよ♪」
			PRINTFORMW 「ふふっ、吐息を分け合いながらディープキス……たまんないッスねぇ♪」
		ENDIF
	CASE 8	; 指挿入
		IF ABL:9 <= 2
			PRINTFORMW 「指、ゆっくり入れるッスよ……。痛かったらすぐ言うッスね、%LOCALS%」
		ELSE
			PRINTFORMW 「んふふ、あたしの指をぎゅーって締め付けて……可愛いッスねぇ、%LOCALS%♪」
		ENDIF
	CASE 20	; 正常位
		PRINTFORMW 「ふふっ、見つめ合いながら抱き合うッスよ♪ 一緒に気持ちよくなろうッスねぇ」
	CASE 21	; 後背位
		PRINTFORMW 「後ろから抱きつくの、あったかくて落ち着くッスね。%LOCALS%、身を任せるッスよ」
	CASE 24	; 対面座位
		PRINTFORMW 「ぎゅーって密着ッス♪ お互いの鼓動が重なって、すっごくロマンチックっしょ？」
	CASE 30	; 手コキ
		PRINTFORMW 「ふふん、あたしの手で気持ちよくしてあげるッス！ 要領よくイカせちゃうッスよ♪」
	CASE 31	; フェラチオ
		PRINTFORMW 「んむ……じゅる……♪ お口でたっぷりご奉仕ッス。美味しく味わっちゃうッスよ♪」
	CASE 32	; パイズリ
		PRINTFORMW 「あたしの胸で挟むッスよ〜。控えめなお山ッスけど、一生懸命頑張るッス！」
	CASE 33	; 素股
		PRINTFORMW 「すりすり……擦れ合うとこが熱いッスねぇ。省エネでも効果抜群っしょ？」
	CASE 34	; 騎乗位
		PRINTFORMW 「あたしが上に乗っかっちゃうッスよ♪ ほら、下からじっくり見上げるッス♪」
	CASE 61	; クンニ強制
		PRINTFORMW 「ふあぁ……舐めてもらうのって、動かなくていいから最高の極楽ッスねぇ……♪」
	CASE 69	; シックスナイン
		PRINTFORMW 「お互いに舐め合うの、息が上がっちゃうッスね……！ どっちが先にイくか勝負ッスよ♪」
	CASE 80	; イチャイチャ
		PRINTFORMW 「ふふっ、ふたりでゴロゴロするの最高ッスね！ %LOCALS%、もっとくっつくッスよ〜♪」
	CASE 191	; 手コキ（相手から受ける側）
		PRINTFORMW 「んぁっ……手で優しく愛撫してくれるの、すっごく気持ちいいッスよ……ありがとッス♪」
	CASEELSE
		IF ABL:9 <= 2
			PRINTFORMW 「おっと、ちょっと待つッスよ！ ドキドキして調子が狂っちゃうッスねぇ……」
		ELSE
			PRINTFORMW 「ふふっ、%LOCALS%と一緒なら何でも楽しめちゃうッスね♪ もっといくッスよ〜♪」
		ENDIF
ENDSELECT
RETURN 0
"""

with open('scratch/part4_5_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part4_5_code)
print('Part 4 & 5 saved to scratch/part4_5_hotori_utf8.txt')
