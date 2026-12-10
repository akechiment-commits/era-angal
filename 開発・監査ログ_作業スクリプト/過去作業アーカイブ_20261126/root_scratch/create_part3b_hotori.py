# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 3B 生成スクリプト (夜・夜這い・敏感化・素質獲得)

part3b_code = """
;--- 行為後のイチャイチャ (TFLAG:13 == 4) ---
IF TFLAG:13 == 4
	IF TALENT:89 || TALENT:88	; 【親愛】/【相愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……転校生くんの腕の中、ぽかぽかして最高の極楽ッスねぇ……♪ ぎゅーってしててほしいッス」
		ELSEIF A == 1
			PRINTFORMW 「んふふ……いっぱい愛し合えて、心も体も満たされたッス。転校生くん、おやすみのちゅー、するッスよ♪」
		ELSE
			PRINTFORMW 「サチエに自慢したいくらい幸せッスよ。転校生くん……大好きッス。明日も、あさっても、ずっと一緒ッスよ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……いい汗かいたッスね。転校生くん、あたしのこと抱きしめたまま寝てくれないッスかね？」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんの匂いに包まれてると、あっという間に眠くなっちゃうッス……すやぁ……♪」
		ELSE
			PRINTFORMW 「んみゅ……余韻がじんわり残ってるッスねぇ。転校生くん、背中トントンしてほしいッス♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふぅ……♪ まだ奥がヒクヒクしてるッスよ……転校生くん、もう一回戦しちゃうッスか……？」
		ELSEIF A == 1
			PRINTFORMW 「あはぁん♪ 体じゅうドロドロで気持ちいいッスねぇ……転校生くんのザーメン、全部吸い取っちゃったッス♪」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんのモノ、まだ萎えてないっしょ？ 触ってたらまた疼いてきちゃったッスよぉ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁぁ……疲れたッス。もう一歩も動けないから、このまま寝るッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「お疲れさまッス。転校生くんもエネルギー使い果たしたっしょ？ ゆっくり休むッスよ」
		ELSE
			PRINTFORMW 「シーツが汗でぐっしょりッスねぇ……取り替えるの面倒だから、そのまま寝ちゃうッス」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- セックス（挿入） (TFLAG:13 == 213) ---
IF TFLAG:13 == 213
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……♪ 転校生くんとひとつになれて……心の一番奥まで満たされていくッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、あったかいッスね……。あたしの全部、転校生くんだけのものなんスからね♪」
		ELSE
			PRINTFORMW 「抜かないで、転校生くん……。繋がったまま、ゆっくり抱きしめててほしいッス……♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……転校生くんの温もり、奥までしっかり届いてるッス……幸せッスねぇ」
		ELSEIF A == 1
			PRINTFORMW 「んっ、くぅ……♪ 転校生くんに抱かれるの、一番落ち着くッスよ。もっとぎゅーってしてほしいッス♪」
		ELSE
			PRINTFORMW 「転校生くんの顔見ながら繋がってると……恥ずかしいけど、すっごく満たされるッスね」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あひゃぁっ♪ 膣奥までみっちり埋め尽くされて……たまんないッス……！ 中にいっぱい出してぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……♪ 擦れるたびに頭がトロけちゃうッスよぉ……！ もっと激しく突いてほしいッス♪」
		ELSE
			PRINTFORMW 「ふふっ、あたしの奥、転校生くんをぎゅうぎゅう締め付けてるっしょ？ 気持ちいいッスよねぇ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあぁっ……。奥まで入ると、さすがに声が出ちゃうッスね……」
		ELSEIF A == 1
			PRINTFORMW 「ふあ……体がカッカと熱いッス。優しく動いてほしいッスよ……」
		ELSE
			PRINTFORMW 「省エネモードのあたしを本気にさせるとは、転校生くんも隅に置けないッスね……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- セックス（挿入なし） (TFLAG:13 == 214) ---
IF TFLAG:13 == 214
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「挿れなくても……転校生くんと肌を寄せ合ってるだけで、胸がいっぱいになるッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふ、すりすり……♪ 転校生くんの温もりを感じながら、まったり愛し合うのも大好きッス」
		ELSE
			PRINTFORMW 「ふあぁ、極楽ッスねぇ。転校生くん、あたしの髪、優しく撫で撫でしてほしいッス♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、こういうまったりしたスキンシップも、省エネで最高ッスね♪」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんの体温、心地よすぎてトロけそうッス……。ぎゅーって密着するッスよ♪」
		ELSE
			PRINTFORMW 「んみゅ……あったかいッス。今夜は転校生くんを抱き枕にして寝るッスよ〜」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……っ、挿れないなんて焦らしプレイッスか？ 体が疼いてうずいて仕方ないッスよぉ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁっ♪ 外側から擦り合わされるだけでも、敏感なとこが擦れてイッちゃいそうッス……♪」
		ELSE
			PRINTFORMW 「ねぇ、転校生くん……やっぱり我慢できないッスよ。早く中に入れてほしいッス……♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……これなら体力を過剰消費しなくて助かるッスね」
		ELSEIF A == 1
			PRINTFORMW 「擦れ合う肌が温かくて、猛烈に眠くなってきたッスよ……」
		ELSE
			PRINTFORMW 「お疲れさまッス。まったりクールダウンするッスかね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い (TFLAG:13 == 5) ---
IF TFLAG:13 == 5
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん、転校生くん？ ふふっ、夜這いに来てくれたんスか？ 待ってたッスよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「寒かったっしょ？ あたしのお布団の中、あったかいッスから、早く入ってくるッスよ♪」
		ELSE
			PRINTFORMW 「転校生くんに会いたくて眠れなかったんスよ……。ぎゅーってして、温めてほしいッス♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおうっ!? び、びっくりしたッス……！ 転校生くん、夜這いとか大胆ッスねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……寝込みを襲われちゃったッスか。いいッスよ、お相手してあげるッス♪」
		ELSE
			PRINTFORMW 「夜更かしは美容の敵ッスけど……転校生くんが相手なら、喜んで夜更かししちゃうッスね♪」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはっ♪ 待ちきれなくて夜這いに来ちゃったんスね？ あたしも体うずうずさせて待ってたッスよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、夜の闇に紛れてエッチなこと……最高ッスね♪ 朝までいっぱい可愛がってほしいッス♪」
		ELSE
			PRINTFORMW 「んちゅ……♪ ほら、あたしの体、もう準備万端ッスよ。お布団の中でぐちゃぐちゃにしちゃうッス♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い（主導） (TFLAG:13 == 104) ---
IF TFLAG:13 == 104
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……転校生くん、寝てるッスか？ ふふっ、あたしが夜這いしに来ちゃったッスよ♪ お邪魔するッスね」
		ELSEIF A == 1
			PRINTFORMW 「よいしょ、とお布団に潜り込み成功ッス！ 転校生くんの温もり、独り占めしちゃうッスよ〜♪」
		ELSE
			PRINTFORMW 「転校生くんに会いたくて、部屋まで歩いてきちゃったッス。省エネのあたしを動かした罪、重いッスからね♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「こんばんはッス、転校生くん♪ ひとりで寝るの寂しかったから、お布団貸してほしいッス！」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、夜這い返し……じゃなくて、あたしからの夜這いッスよ♪ 驚いたっしょ？」
		ELSE
			PRINTFORMW 「添い寝だけでもいいッスから、一緒に寝るッスよ。転校生くんの隣が一番落ち着くんスから♪」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふふっ、夜這いに来ちゃったッスよ♪ 転校生くんの寝顔見てたら、下半身が疼いて我慢できなかったッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「起きるッスよ、転校生くん♪ 今夜は朝まで……あたしの相手をしてもらうッスからねぇ♪」
		ELSE
			PRINTFORMW 「お布団を剥ぎ取って……跨っちゃうッス！ ほら、あたしのいやらしい夜這い、受け止めてほしいッス♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- Ｃ敏感化 (TFLAG:13 == 217) ---
IF TFLAG:13 == 217
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃうんっ!? な、なんだかそこ……前よりすっごく敏感になってる気がするッス……っ！」
	ELSEIF A == 1
		PRINTFORMW 「んひっ……！ 転校生くんの指が軽く触れただけで……電気が走ったみたいに痺れちゃうッス……っ」
	ELSE
		PRINTFORMW 「ふあぁっ……！ 下着が擦れただけでゾクゾクしちゃうなんて……転校生くん、あたしの体どうしたんスか……？」
	ENDIF
	RETURN 0
ENDIF

;--- Ｖ敏感化 (TFLAG:13 == 218) ---
IF TFLAG:13 == 218
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んあぁぁっ……!? 奥を突かれると、お腹の芯までズンズン響いて……頭がおかしくなりそうッス……っ！」
	ELSEIF A == 1
		PRINTFORMW 「ふあぁっ……！ な、何ここ……っ、ちょっと擦られただけで……声が勝手に出ちゃうッス……っ」
	ELSE
		PRINTFORMW 「あたしの中……すっごく感じやすくなってるッス……っ。転校生くん、優しく突いてほしいッスよぉ……♪」
	ENDIF
	RETURN 0
ENDIF

;--- Ｂ敏感化 (TFLAG:13 == 220) ---
IF TFLAG:13 == 220
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んひぃっ!? 胸の先っぽ……ピンって立って、すっごく痛いくらい感じるッス……っ！」
	ELSEIF A == 1
		PRINTFORMW 「おおうっ……！ あたしの小さなお山を弄られて……こんなにビリビリくるなんて……反則ッスよぉ……」
	ELSE
		PRINTFORMW 「ふあぁっ……♪ 舌でチロチロ転がさないでほしいッス……っ、胸だけでイキそうになっちゃうッス……っ」
	ENDIF
	RETURN 0
ENDIF

;--- [濡れやすい]獲得 (TFLAG:13 == 224) ---
IF TFLAG:13 == 224
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うぇぇ……ちょっとエッチなこと考えただけで、下着がぐっしょり濡れちゃうッス……恥ずかしいッスよぉ……」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんに見つめられただけで、蜜が溢れてきちゃうなんて……あたし、どうかしちゃったんスかね……？」
	ELSE
		PRINTFORMW 「ふあ……ローション要らずの体になっちゃったッスね。省エネといえば省エネッスけど、ちょっと照れるッスよ」
	ENDIF
	RETURN 0
ENDIF

;--- [自慰しやすい]獲得 (TFLAG:13 == 225) ---
IF TFLAG:13 == 225
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふあぁ……最近、ひとりでゴロゴロしてると、つい手がいやらしいところに伸びちゃうんスよねぇ……」
	ELSEIF A == 1
		PRINTFORMW 「自分で済ませるのが一番の省エネ……って思ってたッスけど、転校生くんのこと思い出してばっかりッスよ」
	ELSE
		PRINTFORMW 「んふっ……オナニーの回数が増えちゃったの、全部転校生くんのせいッスからね？ 責任取ってほしいッス♪」
	ENDIF
	RETURN 0
ENDIF

;--- [サド]獲得 (TFLAG:13 == 222) ---
IF TFLAG:13 == 222
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふっ……転校生くんを困らせて、可愛い泣き顔を見る喜びに目覚めちゃったッスよ♪」
	ELSEIF A == 1
		PRINTFORMW 「おねえさんの小悪魔の本領発揮ッスね。転校生くんのこと、もっともっとイジメ抜いてあげるッス♪」
	ELSE
		PRINTFORMW 「痛がったり焦らされたりして悶える転校生くん……最高にゾクゾクするッスねぇ♪ ひゅうひゅう♪」
	ENDIF
	RETURN 0
ENDIF

;--- 相手[マゾ]獲得（相手の反応） (TFLAG:13 == 223) ---
IF TFLAG:13 == 223
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おやぁ？ 転校生くん、あたしにいじわるされるの、すっかり快感になっちゃってるっしょ？ わかりやすいッスねぇ♪」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、責められるのを期待して待ってる顔してるッスよ。可愛い奴め、たっぷり踏んであげるッス♪」
	ELSE
		PRINTFORMW 「転校生くんがドMに開花しちゃったッスね！ あたしが専属の女王様になってあげるッスよ〜♪」
	ENDIF
	RETURN 0
ENDIF

;--- キス夜這い (TFLAG:13 == 76) ---
IF TFLAG:13 == 76
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん、ちゅ……ちゅる……♪ 夜の静かなキス、すっごくロマンチックッスね、転校生くん……」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、唇奪われちゃったッス♪ 転校生くんの寝息と混ざり合って、息が苦しいくらい幸せッスよ……♪」
		ELSE
			PRINTFORMW 「……んっ、は……。星明かりの中でキスするの、ずっと夢見てたッス……大好きッスよ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ!? ふふ、夜中にキスしに来るなんて、転校生くんもロマンチストッスねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「ちゅ……♪ んふっ、お返しのキスッスよ。これで引き分けッスね♪」
		ELSE
			PRINTFORMW 「ふあぁ……唇が触れ合うと、心地よくてまた眠くなってきちゃうッス……すやぁ……」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむぅ……じゅるる……♪ 深いディープキス、たまんないッス……！ 舌をもっと吸ってほしいッスよぉ♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ、はぁ……♪ キスだけでこんなに濡れちゃうなんて……夜の転校生くん、刺激強すぎッス……♪」
		ELSE
			PRINTFORMW 「ちゅっ、ペロ……♪ キスだけで終わるわけないっしょ？ もっと激しいこと、するッスよねぇ……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 添い寝夜這い (TFLAG:13 == 80) ---
IF TFLAG:13 == 80
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん……ぎゅーっ♪ 一緒にお布団入ると、寒さも吹き飛ぶッスね。朝まで離さないッスよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……転校生くんの胸の鼓動、トクトク鳴ってて落ち着くッス……。世界一安全なシェルターッスね」
		ELSE
			PRINTFORMW 「んみゅ……あったかいッス……。転校生くん、夢の中でもあたしとデートするッスよ……すやぁ」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お邪魔するッスよ〜。ふふ、転校生くんのお布団、あたしのより寝心地いいッスね♪」
		ELSEIF A == 1
			PRINTFORMW 「腕枕してくれるッスか？ ありがとッス♪ 転校生くんにくっついてると、いい夢見られそうッス」
		ELSE
			PRINTFORMW 「ふあぁ……ふたりで入れば暖房代の節約ッスね。まさに究極のエコ添い寝ッスよ〜」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふふっ、添い寝だけで我慢できるわけないっしょ？ お布団の中で手探りイタズラしちゃうッスよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「肌と肌が密着して……すっごく熱いッスねぇ。転校生くんの硬いとこ、あたしのお尻に当たってるッスよ♪」
		ELSE
			PRINTFORMW 「あはっ、お布団の中がふたりの熱気で充満してるッス……♪ このままエッチな添い寝にするッスよぉ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い返し (TFLAG:13 == 97) ---
IF TFLAG:13 == 97
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、夜這いに来た転校生くんを、逆に捕獲完了ッス♪ 今夜はあたしがたっぷり可愛がるッスよ！」
		ELSEIF A == 1
			PRINTFORMW 「逃げられると思ったら大間違いッスよ〜？ お布団でぐるぐる巻きにして、あたしの愛をたっぷり注入するッス♪」
		ELSE
			PRINTFORMW 「転校生くんから来てくれたのが嬉しすぎて……おねえさん、理性が吹っ飛んじゃったッス♪ 覚悟するッスよ〜♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっと、夜這い返しの大成功ッス！ 転校生くんの上に乗っかっちゃったッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「油断したっしょ？ 襲いに来たはずが、逆に下敷きになっちゃうなんて……可愛いッスねぇ♪」
		ELSE
			PRINTFORMW 「ふふん、あたしの部屋に踏み込んだ時点で転校生くんの負けッス！ 朝まで放してあげないッスよ〜♪」
		ENDIF
	ELSEIF TALENT:76
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁっ♪ 狩りに来たつもりが狩られちゃう気分はどうッスか？ あたしが搾り取ってあげるッスよぉ♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふっ、押し倒して跨っちゃったッス♪ 今夜は転校生くんが一滴も出なくなるまで離さないッスからね♪」
		ELSE
			PRINTFORMW 「夜這い返し大成功ッス！ さ、朝までノンストップで乱れ狂っちゃうッスよぉ〜♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF
"""

with open('scratch/part3b_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part3b_code)
print('Part 3B saved to scratch/part3b_hotori_utf8.txt')
