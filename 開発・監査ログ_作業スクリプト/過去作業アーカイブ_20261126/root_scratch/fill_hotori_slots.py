# -*- coding: utf-8 -*-
import glob, re

fpath = [f for f in glob.glob('ERB/CHAR/CHAR_70_*.ERB') if '新設' in f or 'V' in f][0]
with open(fpath, 'r', encoding='cp932') as fp:
    content = fp.read()

# 1. KOJO_HATED_REFUSAL_K70
new_refusal = '''@KOJO_HATED_REFUSAL_K70
; 拒否時
SELECTCASE SELECTCOM
CASE 6	; キス
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……！ 近寄らないでほしいッス！ あんたとキスなんて、虫唾が走るッス！」
	ELSEIF A == 1
		PRINTFORMW 「……顔近づけないでほしいッス。息がかかるだけでもゾッとするんスけど」
	ELSE
		PRINTFORMW 「……はぁ、ホント勘弁してほしいッス。あんたの唇なんて金輪際お断りッスよ」
	ENDIF
CASE 20, 21, 22, 23, 24, 25, 26, 27, 28, 29	; 挿入系
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……ふざけないで。あんたなんかに抱かれるくらいなら、舌噛み切って死ぬッス……！」
	ELSEIF A == 1
		PRINTFORMW 「……これ以上入ってこないでほしいッス。身の毛がよだつッスよ、ホントに……」
	ELSE
		PRINTFORMW 「……冗談じゃないッス。あんたを受け入れるくらいなら、消えて無くなりたいッスね」
	ENDIF
CASE 30, 31, 32, 191, 192	; 奉仕系
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……触るなッス。誰があんたのモノなんか奉仕すると思うッスか……！」
	ELSEIF A == 1
		PRINTFORMW 「……誰がそんなことするかッス。無駄な労力使わせないでほしいッスね」
	ELSE
		PRINTFORMW 「……お断りッス。あんたに頭を下げるくらいなら、寝てる方が億倍マシッスよ」
	ENDIF
CASE 2	; アナル
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……！ 触らないで！ 気持ち悪いッス……！」
	ELSEIF A == 1
		PRINTFORMW 「……ッ、どこ触ろうとしてるんスか!? 狂気の沙汰ッスよ、ホント……っ！」
	ELSE
		PRINTFORMW 「……絶対に嫌ッス。あんたにこれ以上尊厳を削られる筋合いはないッスね」
	ENDIF
CASE 11, 13, 19	; 胸・性器
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……汚らわしい手で触らないでほしいッス！ 寒気がするッス……！」
	ELSEIF A == 1
		PRINTFORMW 「……馴れ馴れしく指伸ばしてこないでほしいッス。ホント気色悪いんで」
	ELSE
		PRINTFORMW 「……手ぇ引っ込めるッス。あんたの指先が触れるだけでも鳥肌が立つッスよ」
	ENDIF
CASEELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……お断りッス。あんたの命令なんか聞く気はないッス」
	ELSEIF A == 1
		PRINTFORMW 「やめてほしいッス。無理矢理従わせようとしても無駄ッスよ」
	ELSE
		PRINTFORMW 「……触らないで。これ以上近寄らないでほしいッス」
	ENDIF
ENDSELECT
RETURN 1'''

# 2. KOJO_HATED_EVENTCOM_K70
new_eventcom = '''@KOJO_HATED_EVENTCOM_K70
; イベント終了時
A = RAND:3
IF A == 0
	PRINTFORMW 「……満足したなら離れてほしいッス。あんたと一緒に居る空気なんてサッサと抜け出したいッス」
ELSEIF A == 1
	PRINTFORMW 「……終わったならさっさとどっか行ってほしいッス。顔見てるだけで疲れるんで」
ELSE
	PRINTFORMW 「……はぁ、やっと終わったッスか。無駄に体力消費させられて最悪ッスね」
ENDIF
RETURN 1'''

# 3. KOJO_HATED_FAINT_K70
new_faint = '''@KOJO_HATED_FAINT_K70, ARG
; 気絶・異常
SELECTCASE ARG
CASE 0, 5
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……ぅ……。あんたの顔なんか……見たく……ないッス……」
	ELSEIF A == 1
		PRINTFORMW 「……もう無理ッス……。意識手放す方が……億倍……マシ……」
	ELSE
		PRINTFORMW 「……はぁ……っ、視界が真っ暗に……。これ以上……関わらないで……」
	ENDIF
CASE 1
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……く……。でも、あんたの思い通りになんて……絶対に屈しないッス……」
	ELSEIF A == 1
		PRINTFORMW 「……ひどい……っ。体だけ勝手に熱くなって……屈辱的すぎるッス……」
	ELSE
		PRINTFORMW 「……息が……上がって……。あんたなんかにこんな……最悪ッスよ……っ」
	ENDIF
CASE 2
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、……。なんで……こんな奴に……」
	ELSEIF A == 1
		PRINTFORMW 「……っ……！ 見ないでほしいッス……っ、最低……最悪ッス……」
	ELSE
		PRINTFORMW 「……全部あんたのせいッス……。消えて……どっか行ってほしいッス……っ」
	ENDIF
CASE 3
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……ふぅ……。もう……限界ッス……」
	ELSEIF A == 1
		PRINTFORMW 「……手足に力が入らないッス……。無駄に消耗させられて……たまったもんじゃないッスね」
	ELSE
		PRINTFORMW 「……はぁ……っ、一歩も動けないッス……。お願いだから……放っておいてほしいッス」
	ENDIF
CASE 4
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……。こんな……認めない……ッ」
	ELSEIF A == 1
		PRINTFORMW 「……頭がくらくらするッス……。あんたなんかの気配……受け入れたくないッスよ……」
	ELSE
		PRINTFORMW 「……っ、気持ち悪い……。悪い夢なら……早く覚めてほしいッス……」
	ENDIF
CASE 6
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……ふ。まだ……そこに居るんスか……」
	ELSEIF A == 1
		PRINTFORMW 「……目が覚めて最初に見るのがあんたの顔とか……悪夢の続きッスね……」
	ELSE
		PRINTFORMW 「……はぁ、身体が重いッス……。倒れてる間くらい、解放してほしかったッスよ……」
	ENDIF
CASEELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ……」
	ELSEIF A == 1
		PRINTFORMW 「……くっ……もう構わないでほしいッス……」
	ELSE
		PRINTFORMW 「……はぁ……息が苦しいッス……」
	ENDIF
ENDSELECT
RETURN 1'''

# 4. KOJO_HATED_UNDRESS_K70
new_undress = '''@KOJO_HATED_UNDRESS_K70
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……脱がすなッス！ ジロジロ見んな……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「……っ！ 乱暴に引っ張らないでほしいッス！ 触られるだけでも虫唾が走るんスけど！」
	ELSE
		PRINTFORMW 「……手ぇ離すッス！ 誰があんたなんかの前で肌晒したいと思うッスか！」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……また脱がすんスか？ 飽きないッスねホント。あたしはとっくにうんざりッスよ」
	ELSEIF A == 1
		PRINTFORMW 「……着たり脱がされたり、無駄な体力使わせないでほしいッス。さっさと離れてほしいんスけど」
	ELSE
		PRINTFORMW 「……何度剥ぎ取れば気が済むんスか。あんたへの嫌悪感が増すだけッスよ」
	ENDIF
ENDIF
RETURN 1'''

# 5. KOJO_NOCONSENT_UNDRESS_K70
new_noconsent_undress = '''@KOJO_NOCONSENT_UNDRESS_K70
IF CFLAG:1299 == 0
	; 初
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……勝手に服を剥ぐなんて、信じらんないッス!? 触んないで……ッ！」
	ELSEIF A == 1
		PRINTFORMW 「……ちょっ、いきなり手ぇかけてこないでほしいッス！ こっちの都合も考えてほしいんスけど！」
	ELSE
		PRINTFORMW 「……おおう!? 強引すぎるッスよ！ 人の服を勝手に剥ぎ取るなんて非常識ッス！」
	ENDIF
ELSE
	; 2回目以降
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……また勝手に脱がそうとしてるッスか？ 面倒だから大人しくしててほしいんスけど」
	ELSEIF A == 1
		PRINTFORMW 「……脱ぎたくないって言ってるっしょ。強引に引っ張らないでほしいッスよ、ホントに」
	ELSE
		PRINTFORMW 「……はぁ、懲りないッスね。いくら剥ぎ取ろうとしたって、こっちにその気はないッスよ」
	ENDIF
ENDIF
RETURN 1'''

replacements = [
    (r'(?ms)^@KOJO_HATED_REFUSAL_K70\b.*?^RETURN 1\b', new_refusal),
    (r'(?ms)^@KOJO_HATED_EVENTCOM_K70\b.*?^RETURN 1\b', new_eventcom),
    (r'(?ms)^@KOJO_HATED_FAINT_K70\b.*?^RETURN 1\b', new_faint),
    (r'(?ms)^@KOJO_HATED_UNDRESS_K70\b.*?^RETURN 1\b', new_undress),
    (r'(?ms)^@KOJO_NOCONSENT_UNDRESS_K70\b.*?^RETURN 1\b', new_noconsent_undress),
]

for pat, repl in replacements:
    match = re.search(pat, content)
    if not match:
        raise RuntimeError(f"Pattern not found: {pat[:30]}")
    content = content[:match.start()] + repl + content[match.end():]

# Normalize CRLF
content = content.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')
with open(fpath, 'wb') as fp:
    fp.write(content.encode('cp932'))

print('Successfully updated Hotori slots!')
