# -*- coding: utf-8 -*-
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'r', encoding='cp932', errors='replace') as f:
    text = f.read()

# 1. Fix DATE_DATE_K71
old_date = """@DATE_DATE_K71
RETURN 0"""

new_date = """@DATE_DATE_K71
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くんとデートやなんて、めっちゃワクワクするわ！ 水族館行こ、水族館！ お魚ぎょうさん見たいねん♪」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、今日は水着やなくて私服やで？ どない？ うち、似合ってるかな……転校生くんに可愛いって思われたいねん」
	ELSE
		PRINTFORMW 「手ぇ繋いで歩こ！ うち、足早やから置いていかんように、しっかり握っててな、転校生くん♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お出かけ付き合うたるわ！ でも運動不足やからって、急に長距離走らされたらかなわんで〜」
	ELSEIF A == 1
		PRINTFORMW 「たまにはプールの外でのんびり過ごすのもええな。転校生くん、案内頼むで！」
	ELSE
		PRINTFORMW 「喉乾いたなぁ。あそこの売店でジュース買うてこか？ うち、パパッと走って買ってくるわ！」
	ENDIF
ENDIF
RETURN 1"""

assert old_date in text, "old_date not found"
text = text.replace(old_date, new_date)

# 2. Fix COSTUME_SHOW_K71 and COSTUME_PLAY_SHOW_K71
old_costume = """@COSTUME_SHOW_K71
RETURN 0
; 註: 着衣変更時の着衣台詞と照合。着衣の種類は地の文にある前提で、本人の気概。
PRINTFORML 
RETURN 1


@COSTUME_PLAY_SHOW_K71
RETURN 0
; 註: ウフフのコスプレ時。着衣を着たままの色気と照合。
PRINTFORML 
RETURN 1"""

new_costume = """@COSTUME_SHOW_K71
; 註: 着衣変更時の着衣台詞と照合。着衣の種類は地の文にある前提で、本人の気概。
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「じゃーん！ 着替えてみたんやけど……ど、どないかな？ 普段ジャージばっかりやから、めっちゃ照れるわ……」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん、あんまりジロジロ見んといてぇな……。でも、気に入ってくれたんなら、うち、嬉しいわ♪」
	ELSE
		PRINTFORMW 「ふふっ、転校生くんの好みに合わせて選んでみたんやで。今日のうちは、水泳部の棗ひびきやなくて、転校生くんの彼女やからな♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「こんな感じに着替えてみたで！ 動きやすくてええ感じやな。うち、似合ってる？」
	ELSEIF A == 1
		PRINTFORMW 「普段着慣れへん服着ると、なんか背筋が伸びるわ。転校生くん、変やない？」
	ELSE
		PRINTFORMW 「どうや？ 派手すぎへん？ 転校生くんがええって言うてくれるなら安心やけどな」
	ENDIF
ENDIF
RETURN 1


@COSTUME_PLAY_SHOW_K71
; 註: ウフフのコスプレ時。着衣を着たままの色気と照合。
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うわぁ……こんな格好させられるなんて、競泳水着より恥ずかしいわ……っ！ 転校生くん、変やない……？」
	ELSEIF A == 1
		PRINTFORMW 「んもうっ、転校生くんのスケベ！ でも……転校生くんが喜んでくれる顔見たら、着てよかったって思てまうわ……♪」
	ELSE
		PRINTFORMW 「ふふっ、似合ってる？ 転校生くん専属の水泳メイドやで〜♪ ご主人様、泳ぎの特訓しましょか？ なんてな！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うげぇ……なんやこの際どい衣装!? 誰かに見られたら穴掘って埋まりたいわ……！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんって、こういう趣味あったんやな……。意外とおませさんやんか」
	ELSE
		PRINTFORMW 「スースーして落ち着かへんわ！ 早く着替えてええ？ 風邪引いてまうわ！」
	ENDIF
ENDIF
RETURN 1"""

assert old_costume in text, "old_costume not found"
text = text.replace(old_costume, new_costume)

# 3. Fix double SIF CFLAG:2 <= -100 in KOJO_FAINT_K71
old_faint_head = """@KOJO_FAINT_K71, ARG
SIF CFLAG:2 <= -100
	RETURN 0
; 気絶・過労・療養イベント（は後で出す）
SIF CFLAG:2 <= -100
	RETURN 0"""

new_faint_head = """@KOJO_FAINT_K71, ARG
; 嫌悪時は口上を出さない二重ガード
SIF CFLAG:2 <= -100
	RETURN 0"""

assert old_faint_head in text, "old_faint_head not found"
text = text.replace(old_faint_head, new_faint_head)

# 4. Enhance CASE 191 in KOJO_ASSI_COM_K71
old_assi_191 = """	CASE 191	;手コキ（相手から受ける側）
		PRINTFORMW 「……優しく扱ってくれて、ありがとう」"""

new_assi_191 = """	CASE 191	;手コキ（相手から受ける側）
		IF ABL:9 <= 2
			PRINTFORMW 「ひゃぅ……っ!? 手で……優しく撫でられるの、くすぐったいような……変な感じやわ……っ」
			PRINTFORMW 「ん、あ……っ。女の子の手ぇって、めっちゃ柔らかいんやな……ドキドキするわ……」
		ELSE
			PRINTFORMW 「んあぁっ……♪ %LOCALS%の手つき、めっちゃ気持ちええわ……っ、腰が浮いちゃう……っ♪」
			PRINTFORMW 「ふふっ、優しく擦ってくれてありがとうな……♪ うちも、お返ししたくなってきたわ……♪」
		ENDIF"""

assert old_assi_191 in text, "old_assi_191 not found"
text = text.replace(old_assi_191, new_assi_191)

# Write back
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'wb') as f:
    f.write(text.encode('cp932'))

print("CHAR_71 completely patched and updated.")
