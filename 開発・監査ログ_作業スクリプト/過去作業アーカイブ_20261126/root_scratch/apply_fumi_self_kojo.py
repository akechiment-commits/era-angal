# -*- coding: utf-8 -*-
import sys, re

# We will construct the entire text of @SELF_KOJO_ADD_K68 with all 49 blocks filled.
# Each block will have its proper TFLAG:13 check, branches, and CRLF formatting.

def get_self_kojo_add_text():
    return '''@SELF_KOJO_ADD_K68
; 各キャラの独立ファイル CHAR_68_深鳥ふみ_新設.ERB の @SELF_KOJO_ADD_K68
; （共通）: 目覚め・夜這いへの本人の本格的な反応は各本拠地に書く。

;--- 朝イベント: 朝キス (TFLAG:13 == 19) ---
IF TFLAG:13 == 19
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……ちゅっ……♪ おはよう、転校生。……ふふ、あたしからのモーニングコールよ」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、キスで起こしてあげたんだから、今日一日あたしに感謝して過ごしなさいよね？」
		ELSE
			PRINTFORMW 「ん……っ、ちゅ……。……あんたの寝顔、可愛くて我慢できなかったのよ……なんてね♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう、転校生。……ふふ、あんたが起きないから、唇奪っちゃったわ♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ……ちゅ……。……朝からキスなんて、恋人らしいことしちゃったかしら？ ふふっ」
		ELSE
			PRINTFORMW 「ほら、起きた起きた！ あんたがぼーっとしてる間に、特ダネ（キスの証拠）撮っちゃったわよ？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……っ……はぁ……♪ 朝一番から、あんたの甘い息吸っちゃった……たまらないわ……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……キスだけで身体が熱くなってきちゃった。……ねぇ、このまま二度寝しちゃう……？」
		ELSE
			PRINTFORMW 「じゅる……っ、んん……♪ あんたの唇、すっごく美味しくて……止まらないのよ……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、何よ、急に唇寄せてこないでよ……！ （ど、どどど、どうしよう……っ）」
		ELSEIF A == 1
			PRINTFORMW 「んむ……っ!? ちょ、ちょっと転校生!? 朝っぱらから不意打ちキスなんて反則よ……っ！」
		ELSE
			PRINTFORMW 「……っ、起きていきなり何するのよバカ！ ……べ、べつに嫌だったわけじゃないけど……っ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝フェラ（起床直後） (TFLAG:13 == 3) ---
IF TFLAG:13 == 3
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、じゅる……♪ おはよう、転校生。……朝からこんなに固くして……可愛いわね」
		ELSEIF A == 1
			PRINTFORMW 「ちゅぷ……っ、ふふ……あんたが起きるまで、あたしの口の中で可愛がってあげてたのよ？」
		ELSE
			PRINTFORMW 「んむ……っ、れろ……♪ あたしの唇で目覚める気分はどう？ 最高の贅沢でしょ、ふふん♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、ちゅる……。……起きた？ ふふ、朝の奉仕よ。感謝してイきなさいよね♪」
		ELSEIF A == 1
			PRINTFORMW 「じゅぷ……っ、んく……。べ、べつにあんたのここが恋しかったわけじゃないんだから……っ」
		ELSE
			PRINTFORMW 「ちゅ……っ、れろ……♪ あんたの熱いところ、全部あたしが独り占めしてあげるわ」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じゅるる……っ、んむ……っ♪ 朝からこんなにギンギンにして……あたしを誘ってるの……？」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……っ、じゅぷ……♪ 匂いだけでクラクラしちゃう……奥まで咥えてあげるわね……っ」
		ELSE
			PRINTFORMW 「はぁ……っ、んく……♪ 目覚めたばかりのあんたの種、あたしに全部ちょうだい……っ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝フェラ（継続） (TFLAG:13 == 87) ---
IF TFLAG:13 == 87
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ、じゅぷ……♪ まだ足りないんでしょ？ 全部飲み干してあげるから……っ」
		ELSEIF A == 1
			PRINTFORMW 「ちゅる……っ、れろ……。……転校生、腰浮いてるわよ？ ふふ、もっと啼きなさい♪」
		ELSE
			PRINTFORMW 「んく……っ、じゅるる……♪ あんたの全部が美味しくて……口を離したくないの……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、ちゅぷ……。……あんたがそんな気持ちよさそうな顔するから、やめられないじゃない……」
		ELSEIF A == 1
			PRINTFORMW 「じゅる……っ、んむ……♪ ほら、あたしの頭撫でなさいよ。もっと深く咥えてあげるから」
		ELSE
			PRINTFORMW 「れろ……っ、ちゅ……。……ふふん、あたしのテクニックにすっかり骨抜きね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じゅぷ……っ、んちゅ……っ♪ ビクビク跳ねて……っ、もう限界なんでしょ？ 口に出しなさい……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んく……っ、じゅるるる……♪ あんたの熱い精液、あたしの喉に直接注ぎ込んでぇ……っ！」
		ELSE
			PRINTFORMW 「ちゅぷ……っ、はぁ……っ♪ 止まらない……もっと汚して……あたしの口を孕ませるくらい……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝パイズリ (TFLAG:13 == 8) ---
IF TFLAG:13 == 8
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「挟むわよ……？ ……べ、べつにあたしの胸が慎ましいからって、遠慮することないんだからねっ！」
		ELSEIF A == 1
			PRINTFORMW 「んっ……擦れて、あたしまで熱くなっちゃう……。転校生、ちゃんと感じてくれてる……？」
		ELSE
			PRINTFORMW 「ふふ……あんたのそこ、あたしの胸で包んであげる。……愛情なら誰にも負けないんだからね」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、あたしの胸で起こしてあげるわ♪ ……って、サイズのこと笑ったら記事にするわよ!?」
		ELSEIF A == 1
			PRINTFORMW 「んく……っ、押し当てるとドキドキする……。あんた、あたしの胸で満足しなさいよね！」
		ELSE
			PRINTFORMW 「擦り上げてあげる……っ。……あんたの熱い息がかかって、あたしの首筋まで赤くなっちゃう……」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあっ……っ、乳首が擦れて……っ♪ 挟んでるあたしの方が、先にイっちゃいそうよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……小さくたって、あんたを昇天させるには十分でしょ？ ほら、胸にぶちまけなさい……っ♪」
		ELSE
			PRINTFORMW 「んんっ……先っぽが擦れるたび、ゾクゾクする……っ！ あんたの形、胸に焼き付けてあげる……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃっ!? な、何するのよ！ あたしの胸にそんなもの擦り付けないでよバカ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、挟めるわけないでしょ、このサイズで……！ あんた、あたしをからかってるわけ!?」
		ELSE
			PRINTFORMW 「……っ、恥ずかしい……！ 朝からこんなことさせて……絶対に許さないんだから……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝セックス (TFLAG:13 == 9) ---
IF TFLAG:13 == 9
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あっ……ん……っ♪ おはよう、転校生……。朝から、奥まで繋がっちゃったわね……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……あんたの温もりで目覚める朝なんて……最高に幸せよ。もっと動いて……♪」
		ELSE
			PRINTFORMW 「んあっ……っ、深い……っ！ あんたと溶け合って……今日一日、ずっとこのままでいたいわ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……く……っ、朝から元気すぎるんじゃない……？ ……でも、あたしも嬉しいわ……♪」
		ELSEIF A == 1
			PRINTFORMW 「あっ……あ……っ♪ 転校生……あんたの顔、見つめながら動いて……キスして……っ」
		ELSE
			PRINTFORMW 「ふふん、朝一番の取材対象は……あたしの中の、あんたの熱さね……っ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁっ……っ、朝から中が熱くて……っ♪ あんたの種、一番乗りで貰っちゃう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……奥まで突かれて、頭が真っ白になっちゃう……っ！ もっと激しくしてぇ……っ♪」
		ELSE
			PRINTFORMW 「あっ……あっ……っ♪ 朝の濃い精液、あたしの奥に全部注ぎ込みなさいよぉ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝セックス（派生） (TFLAG:13 == 103) ---
IF TFLAG:13 == 103
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、まだ抜いちゃダメ……。あんたの余韻、もう少しあたしの中に閉じ込めておきたいの……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……朝からこんなに乱されちゃって……。転校生、責任取って一日中優しくしなさいよね♪」
		ELSE
			PRINTFORMW 「あっ……抜かないで……っ。あんたが繋がってるだけで、胸がいっぱいになるのよ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……はぁ……っ、朝から激しすぎるわよバカ……。……でも、すっごく良かったわ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……っ、あんたに抱きしめられたままの朝……悪くないわね。……もう少しだけ、ぎゅってして？」
		ELSE
			PRINTFORMW 「ふぅ……っ、身体が蕩けて動けないわ……。あんたがおんぶして教室まで連れてってよね？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……まだ中がビクビク震えてるわ……♪ 抜かないで、二回戦いっちゃいましょ……っ？」
		ELSEIF A == 1
			PRINTFORMW 「はぁっ……っ、溢れてくる……っ♪ 朝からこんなに孕ませ汁注ぎ込まれて……幸せすぎるわぁ……っ」
		ELSE
			PRINTFORMW 「あは……っ、もう一回……もう一回だけ奥まで挿れて……っ、あたしを狂わせてちょうだい……っ♪」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・嫁 (TFLAG:13 == 10) ---
IF TFLAG:13 == 10
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、朝ごはんできてるわよ、あなた♪ ……なーんてね！ 新婚ごっこ、悪くないでしょ？」
		ELSEIF A == 1
			PRINTFORMW 「おはよう、転校生。……あんたの好物を並べておいたわ。あたしの手料理、残さず食べなさいよね♪」
		ELSE
			PRINTFORMW 「ほら、ネクタイ曲がってるわよ。……ふふ、こうして毎朝送り出すの、あたしの夢だったのかもね」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「起きなさいよ、朝ごはん冷めちゃうわよ！ ……べ、べつに喜ぶ顔が見たくて張り切ったわけじゃないわよ！」
		ELSEIF A == 1
			PRINTFORMW 「おはよう。お味噌汁の味付け、あんたの好みに合わせたんだから……美味しかったら褒めなさいよね」
		ELSE
			PRINTFORMW 「ふふん、将来いい奥さんになるでしょ、あたし？ 今のうちに予約しておかないと後悔するわよ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ほら、朝ごはんよ。栄養バランスは新聞部が管理してあげるわ。感謝しなさいよね」
		ELSEIF A == 1
			PRINTFORMW 「早く起きなさいよ、時間がないわよ！ 人に作ってもらっておいて遅刻なんて許さないんだから」
		ELSE
			PRINTFORMW 「ふん、たまには朝食当番くらいやってあげるわよ。あんたがヘボい顔してるからよ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・嫁（派生） (TFLAG:13 == 86) ---
IF TFLAG:13 == 86
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……エプロン姿、見つめすぎよ転校生。……可愛い？ 知ってるわよ、ふふん♪」
		ELSEIF A == 1
			PRINTFORMW 「お弁当も持たせてあげるわ。……お昼休み、屋上で一緒に食べましょ？ 約束よ♪」
		ELSE
			PRINTFORMW 「行ってらっしゃいのキス……忘れてないかしら？ ……ほら、目をつぶって待っててあげるわ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「もう、ジロジロ見ないでよ！ エプロンが珍しいわけ!? ……似合ってるなら、言葉にしなさいよね！」
		ELSEIF A == 1
			PRINTFORMW 「はい、水筒とお弁当！ ……残したら、明日の新聞で『残飯男』って実名報道するわよ？」
		ELSE
			PRINTFORMW 「ふふ……あんたを送り出すの、なんだか照れくさいわね。……早く帰ってきなさいよ？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「片付けくらいあんたが手伝いなさいよ！ 食べっぱなしは許さないわよ」
		ELSEIF A == 1
			PRINTFORMW 「ほら、忘れ物はないでしょうね？ あたしがチェックしてあげたんだから、しっかりなさい」
		ELSE
			PRINTFORMW 「ふん、世話の焼ける男ね。あたしがいなきゃ朝も起きられないんじゃないの？」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・女性側主導1 (TFLAG:13 == 88) ---
IF TFLAG:13 == 88
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、起きない悪い子には……お仕置きのキスよ♪ ……んっ、ちゅ……っ」
		ELSEIF A == 1
			PRINTFORMW 「まだ眠いの？ じゃあ、あたしが身体を使って強制的に目を覚まさせてあげるわ……覚悟なさい♪」
		ELSE
			PRINTFORMW 「おはよう、あたしの可愛い取材対象♪ 今日も一日、あたしの手のひらで転がされなさいね！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、無防備な寝顔ね。耳元で囁いてあげる……『起きなさい、転校生』……ふふっ♪」
		ELSEIF A == 1
			PRINTFORMW 「交換条件よ。今すぐ起きてあたしを抱きしめるなら、二度寝を許してあげないこともないわよ？」
		ELSE
			PRINTFORMW 「ほら、毛布剥ぎ取っちゃうわよ！ ……って、あんた下着姿じゃないのよ、恥ずかしい……っ！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……あんたが寝てる間に、下半身はすっかりお目覚めみたいね♪ 跨がっちゃおっかしら……」
		ELSEIF A == 1
			PRINTFORMW 「んふ……♪ 起きるまで、あたしの指でいじめてあげる……声我慢できるかしらね？」
		ELSE
			PRINTFORMW 「おはよう♪ 朝一番からあたしの蜜壺で、あんたの朝立ちを飲み干してあげるわね……っ♪」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・女性側主導2 (TFLAG:13 == 89) ---
IF TFLAG:13 == 89
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……すっかり降参ね、転校生♪ あたしのリードで目覚める朝、病みつきになったでしょ？」
		ELSEIF A == 1
			PRINTFORMW 「あんたの弱点、全部メモしてあるんだから。……逃げられると思わないことね、ふふん♪」
		ELSE
			PRINTFORMW 「ほら、いい子だからあたしに甘えなさい。……今日はずっと、あんたのワガママ聞いてあげるから」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「どう？ 深鳥ふみ編集長のモーニングアタック！ 参ったって言いなさいよ、ふふん♪」
		ELSEIF A == 1
			PRINTFORMW 「あは♪ あんたの慌てる顔、特ダネ写真に収めたいくらい傑作よ！ からかい甲斐があるわね」
		ELSE
			PRINTFORMW 「あたしに弄ばれて満足？ ……素直に『ふみちゃんが好き』って言ったら解放してあげるわよ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁ……っ♪ 朝からあたしの上で跳ねて……すっごく気持ちよかったわぁ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、あんたの精液で朝からお腹いっぱいよ♪ でも……まだまだ吸い尽くしてあげるからね？」
		ELSE
			PRINTFORMW 「んふ……♪ あたしに支配される悦び、骨の髄まで叩き込んであげるわ……っ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・添い寝 (TFLAG:13 == 83) ---
IF TFLAG:13 == 83
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……まだ起きないで……。あんたのぬくもり、もう少しだけ吸い込んでいたいの……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……腕枕、あったかいわね……。あんたの胸の音を聞いてると、世界で一番安心するのよ」
		ELSE
			PRINTFORMW 「あと五分……いや十分だけ、このまま抱き合っていましょ？ 転校生……好きよ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぅ……まだ眠いわよ……。あんた、あたしを置いて起きようなんて許さないんだから……ぎゅっ」
		ELSEIF A == 1
			PRINTFORMW 「べ、べつにあんたにくっついてたいわけじゃないわよ！ 部屋が寒いから暖を取ってるだけよ！」
		ELSE
			PRINTFORMW 「ふふ……あんたの腕の中、居心地良すぎるのよ……。責任取って、ずっと抱きしめててよね」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……っ、肌が触れ合ってるだけで、朝から疼いてきちゃう……。ねぇ、身体重ねましょ……？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……シーツの中で絡み合って……このまま淫らに溶け合っちゃいたいわね……っ♪」
		ELSE
			PRINTFORMW 「あんたの熱い身体にすりすりしてると……奥が濡れてきちゃうの……責任取ってよぉ……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……っ!? な、なんであんたがあたしの隣に寝てるわけ!? 離れなさいよバカ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、まだ起きられないわよ……。あんた、ジロジロ寝顔見てないで向こう向きなさい！」
		ELSE
			PRINTFORMW 「……ふぁ……眠い……。起こさないでよ、あたしは夜遅くまで原稿書いてたんだから……」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・寝顔 (TFLAG:13 == 84) ---
IF TFLAG:13 == 84
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……あんたの寝顔、ずっと見てても飽きないわ。……無防備で、愛おしくてたまらないの」
		ELSEIF A == 1
			PRINTFORMW 「……睫毛、長いのね。指でそっと撫でてあげる……。起きたら、いっぱい甘えてあげるわね」
		ELSE
			PRINTFORMW 「あんたの寝顔を独り占めできる特権……絶対に誰にも譲らないんだから。……ちゅっ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、起きている時は生意気なのに、寝てる時は子羊ちゃんみたいね♪ 可愛いとこあるじゃない」
		ELSEIF A == 1
			PRINTFORMW 「……っ、見つめてたら、なんだか胸が苦しくなってきちゃった……。あんたのせいなんだからね、バカ……」
		ELSE
			PRINTFORMW 「寝顔スクープ撮っちゃおうかしら♪ ……なーんて、あたしの心の中だけに保存しておくわよ」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……こんなに可愛い顔して寝てるのに、下半身は猛獣みたいに熱いんだから……そそるわぁ♪」
		ELSEIF A == 1
			PRINTFORMW 「寝顔を見ながら、あんたのそこをそっと撫でてあげる……。ビクって跳ねるの、たまらないわ……っ」
		ELSE
			PRINTFORMW 「んふ……寝込みを襲っちゃおうかしら？ 眠ったままあたしの中に挿れられたら、どんな顔するかしらね♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ふん、能天気な寝顔ね。日頃の悪巧みも、寝てる間はお休みってわけ？」
		ELSEIF A == 1
			PRINTFORMW 「ちょっと、起きなさいよ！ いつまで寝てる気よ、朝刊が配達されちゃうわよ！」
		ELSE
			PRINTFORMW 「……別に観察してたわけじゃないわよ。取材対象の生体チェックをしてただけよ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・音 (TFLAG:13 == 85) ---
IF TFLAG:13 == 85
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……何の音？ ……あ、あんたが朝ごはん作ってくれてたの……？ ふふ、ありがと♪」
		ELSEIF A == 1
			PRINTFORMW 「物音で目が覚めちゃったわ……。でも、あんたの足音だったから……安心しちゃった」
		ELSE
			PRINTFORMW 「……ふぁ……鳥の声と、あんたの気配……。こういう静かな朝、結構好きよ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……うるさいわね、何の音よ！ 人が気持ちよく寝てたのに……あんたの仕業!?」
		ELSEIF A == 1
			PRINTFORMW 「物音立てないで静かに歩きなさいよ。神経質な文学少女の朝を乱さないでよね」
		ELSE
			PRINTFORMW 「……ん、もう朝なの？ あんたがバタバタするから目が覚めちゃったじゃないの」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・手 (TFLAG:13 == 90) ---
IF TFLAG:13 == 90
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……指先、絡めてくれてたのね。……あったかい……離さないでね、転校生」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……寝てる間も手をつないでたなんて、あたしたち子供みたいね。……でも、嬉しいわ」
		ELSE
			PRINTFORMW 「あんたの手のひら、大きくて安心するの。……今日も一日、ずっとこうしてたいくらいよ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう。……手、握ったまま起きるなんて、ちょっと照れくさいじゃない……バカ」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、あたしの手、すべすべで綺麗でしょ？ 握り心地を評価してごらんなさいよ♪」
		ELSE
			PRINTFORMW 「……べ、べつに寂しかったから握ったわけじゃないんだからね！ 偶然絡まっただけよ！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、何で手なんか握ってるのよ！ 離しなさいよ、勘違いされるでしょ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、無意識に握り返しちゃったじゃない……！ あんた、油断ならない男ね……」
		ELSE
			PRINTFORMW 「朝からボディタッチは重罪よ。……まあ、握力測定のつもりなら許してあげなくもないけど」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・耳 (TFLAG:13 == 91) ---
IF TFLAG:13 == 91
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃぅっ……!? み、耳元で息吹きかけないでよ……っ！ ぞくぞくってしちゃうじゃない……っ」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、仕返しよ！ あんたの耳元で……『好きよ、転校生』……ふふ、真っ赤ね♪」
		ELSE
			PRINTFORMW 「ん……っ、耳たぶ甘噛みするなんて反則よ……。あたしの弱いとこ、よく知ってるわね……」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ!? 耳元で大声出さないでよ！ 鼓膜が破れたら取材活動に支障が出るでしょ!?」
		ELSEIF A == 1
			PRINTFORMW 「な、何よ急に囁いて……！ 変な鳥肌が立っちゃったじゃない、やめなさいよ！」
		ELSE
			PRINTFORMW 「耳は敏感なのよ……っ！ 気安く息吹きかけたりしたら、容赦なく記事にするわよ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・ノリ (TFLAG:13 == 92) ---
IF TFLAG:13 == 92
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん！ 今日の新聞部部長は朝からハイテンションよ！ 特ダネを掴む予感がするわ♪」
		ELSEIF A == 1
			PRINTFORMW 「さあ転校生、今日も世界を驚かせる一日を始めましょ！ あんたも気合入れなさいよね♪」
		ELSE
			PRINTFORMW 「ふふ……あんたと迎える朝は、毎日が冒険の始まりみたいでワクワクするのよ！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、今日も君咲学院の真実を暴くために奔走するわよ！ あんたも協力なさい！」
		ELSEIF A == 1
			PRINTFORMW 「朝のニュースチェック完了よ！ さあ、今日も校内のネタを根こそぎ拾い集めるわよ！」
		ELSE
			PRINTFORMW 「あんた、朝からどんよりした顔しないでシャキッとしなさい！ 新聞部についてきなさい！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・首筋 (TFLAG:13 == 93) ---
IF TFLAG:13 == 93
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……首筋にキスなんて……朝からマーキングのつもりかしら？ ふふ、嬉しいけど♪」
		ELSEIF A == 1
			PRINTFORMW 「あっ……甘噛みしないでよ……っ、痕がついたらスカーフで隠さなきゃいけなくなるじゃない……」
		ELSE
			PRINTFORMW 「ふふ……あんたの唇の熱さ、首筋から胸まで染み渡ってくるわ……。もっとちょうだい……？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃっ!? 首筋に噛みつかないでよ、吸血鬼じゃないんだから！ 離しなさい！」
		ELSEIF A == 1
			PRINTFORMW 「な、何するのよ！ 痕が残ったらどうする気!? 『校内の吸血魔』って記事にするわよ!?」
		ELSE
			PRINTFORMW 「く……っ、急に噛まれてびっくりしたじゃない……！ あんた、野生動物なの!?」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・すり (TFLAG:13 == 105) ---
IF TFLAG:13 == 105
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……すりすり……♪ あんたの匂い、すっごく落ち着くの……。あたしのお気に入りの居場所よ」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……頬ずりしてあげる。……転校生、あったかいわね。ずっとこうして甘えてたいわ」
		ELSE
			PRINTFORMW 「あんたの胸に顔を埋めてると……日頃の毒舌も忘れちゃうの。……ふみちゃん、充電中よ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「すり……すり……。……べ、べつに甘えたくてすりすりしてるんじゃないんだからね！」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、あたしの艶々の髪の毛、頬に擦り付けてあげてるのよ。光栄に思いなさいよね♪」
		ELSE
			PRINTFORMW 「ん……っ、あんたの肌触り、悪くないわね。……もう少しだけ、すりすりさせて？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふ……すりすり……♪ 朝からあんたの身体に擦り寄ってると、身体中が熱くなってきちゃう……」
		ELSEIF A == 1
			PRINTFORMW 「胸を擦り付けてあげる……っ。ほら、あたしの鼓動と熱い息、直に感じなさいよぉ……♪」
		ELSE
			PRINTFORMW 「あはぁ……っ、すりすりするたび、下着が濡れていくのがわかるの……。抱いて、転校生……っ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝・足腰 (TFLAG:13 == 106) ---
IF TFLAG:13 == 106
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「痛っ……腰が抜けそうよ……。昨夜あんなに激しく愛し合うから……責任取りなさいよね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふぅ……足がガクガクして立てないわ……。転校生、お姫様抱っこで運んでくれなきゃ嫌よ？」
		ELSE
			PRINTFORMW 「ふふ……愛された証拠が身体中に残ってて……立てなくても、なんだか誇らしいわね」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……腰が痛いわよバカ……。あんた、加減ってものを知りなさいよね……っ！」
		ELSEIF A == 1
			PRINTFORMW 「立てないのはあんたのせいよ！ ほら、肩貸しなさい！ ……転ばせないでよね、絶対に！」
		ELSE
			PRINTFORMW 「ふふん、あたしを歩けなくするなんて……とんだ絶倫記者キラーね。記事にしてあげるわ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁ……っ、腰がくだけて力が入らないわぁ……♪ 昨夜の奥突き、まだ響いてるの……っ」
		ELSEIF A == 1
			PRINTFORMW 「んふ……歩くたびに、あんたの種が奥から垂れてきそうよ……最高に淫らな朝ね……っ♪」
		ELSE
			PRINTFORMW 「立てないなら、このままベッドの上で二回戦しちゃいましょ……？ ほら、挿れて……っ♪」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 朝イベント: 朝乱交 (TFLAG:13 == 107) ---
IF TFLAG:13 == 107
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「朝から……みんなでこんな乱れたこと……。でも、あたしの一番は……あんたなんだからね……っ」
		ELSEIF A == 1
			PRINTFORMW 「んあっ……っ、見られてるのに……転校生に突かれると、声が止まらないのよ……っ！」
		ELSE
			PRINTFORMW 「ふふ……こんな狂った世界でも、あたしの視線はあんただけを追ってるわ……愛してる……っ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「な、何よこれ……朝から破廉恥すぎるでしょ……っ！ でも……あんたが隣にいるなら……っ」
		ELSEIF A == 1
			PRINTFORMW 「ひゃぅっ……!? 誰の手よこれ……っ、転校生、あたしをしっかり掴まえててよ……っ！」
		ELSE
			PRINTFORMW 「うぅ……こんな乱痴気騒ぎ、新聞部に知られたら廃刊ものよ……っ！ でも……気持ちいい……っ」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁっ……朝からみんなで混ざり合って……身体が蕩けちゃいそうよぉ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……誰のモノでもいいから奥まで突いてぇ……っ、朝の乱交、最高に気持ちいいわぁ……っ♪」
		ELSE
			PRINTFORMW 「もっと乱暴にしてぇ……っ！ 朝一番から全員の種で、あたしを満杯にしてちょうだい……っ♪」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 成長イベント: 体力の成長 (TFLAG:13 == 28) ---
IF TFLAG:13 == 28
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん！ 見なさいよ、この深鳥ふみの体力強化を！ これで長時間のスクープ張り込みも余裕よ♪」
		ELSEIF A == 1
			PRINTFORMW 「身体を動かすのも悪くないわね。あんたと一緒に過ごすためのスタミナ、ばっちりついたわよ！」
		ELSE
			PRINTFORMW 「あたし、少しタフになったと思わない？ あんたとの夜の営みにも、もっと耐えられるかもね……なんてね♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、基礎体力が上がったわ。新聞部の機動力がこれで大幅にアップね！」
		ELSEIF A == 1
			PRINTFORMW 「取材で走り回ってる成果が出たみたいね。あんたに振り落とされたりしないわよ」
		ELSE
			PRINTFORMW 「ちょっとは体力がついたかしら。これで締め切り前の徹夜作業も乗り切れるわね！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 成長イベント: 気力の成長 (TFLAG:13 == 29) ---
IF TFLAG:13 == 29
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「心が折れることなんて、もうないわ。あんたが隣で支えてくれてるんだもの、無敵よ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、精神的にも一皮剥けたわね。あんたのどんなワガママだって受け止めてあげるわ！」
		ELSE
			PRINTFORMW 「あんたと心を通わせてから、世界が前より明るく見えるの。……ふふ、感謝しなさいよね♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、マスメディア魂は不滅よ！ どんな圧力や妨害にも屈しない精神力を手に入れたわ！」
		ELSEIF A == 1
			PRINTFORMW 「精神集中完了よ。何があっても動じない、冷静沈着な取材者として覚醒したわね」
		ELSE
			PRINTFORMW 「ちょっとやそっとのプレッシャーには負けないわ。新聞部のプライドを見せてあげる！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- エンゲージリングを渡した時 (TFLAG:13 == 7) ---
; ★山場: 十分なボリュームの口上にすること
IF TFLAG:13 == 7
	IF TALENT:88 || TALENT:89	; 【親愛・相愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、これ……指輪……？ あたしに……プロポーズしてるの……？ ……嘘、夢じゃないわよね……？ あんた、あたしみたいな可愛げのない毒舌女で……本当にいいの……？ ……っ、嬉しい……！ 誰かの人生に居場所が欲しかったあたしに、あんたが永遠の居場所をくれたのね……！ 一生離さないで、あたしの旦那様……っ！」
		ELSEIF A == 1
			PRINTFORMW 「……左手の薬指に、あんたの誓い……。ふふ、新聞部部長、人生最大のスクープを掴んじゃったわね……♪ 『深鳥ふみ、愛する転校生と永遠の誓いを交わす』……一面トップで大々的に報道しなきゃ！ ……ふふ、泣いてなんかないわよ……っ、ただ、あんたを好きになれて……本当に幸せなだけなんだから……！」
		ELSE
			PRINTFORMW 「……指輪、きらきら光って……すごく綺麗……。あたし、まともに育てられてないし、素直になれないけど……あんたへの愛だけは、絶対に本物よ。灰も残さず灼き尽くすくらい、あんたを愛し抜いてあげる……！ 覚悟しなさいよね、あたしの運命の人♪」
		ENDIF
	ELSEIF TALENT:85	; 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? え……指輪……!? 転校生、あんた……本気なの……!? あたしと、ずっと一緒にいてくれるってこと……？ ……っ、バカ……！ そんな真剣な顔されたら、強がりなんて言えないじゃない……！ ……ありがとう、転校生。あたし、あんたの特別になれて……すっごく幸せよ……！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……指輪なんて贈られたら、もう逃げられないじゃないの……。……でも、逃げる気なんて最初からないけどね♪ あんたの一番近くにいる権利、永久に独占させてもらうわよ！」
		ELSE
			PRINTFORMW 「……指に通してもらった瞬間、胸が熱くて破裂しそうだったわ……。あたしの心に触れてくれたのは、あんただけよ……。大切にするわね、二人の宝物……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、何よこれ……指輪……!? あんた、どういう風の吹き回しなわけ……!?」
		ELSEIF A == 1
			PRINTFORMW 「高価な贈り物で買収しようったって、公正な新聞部は懐柔されないわよ……！ ……って、そういう意味じゃないの……!?」
		ELSE
			PRINTFORMW 「……受け取ってあげないこともないけど……あんた、これの意味、ちゃんと分かってるんでしょうね……？」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 助手可能になった瞬間 (TFLAG:13 == 31) ---
IF TFLAG:13 == 31
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、あたしを助手に指名するなんて、見る目があるじゃない！ あんたを最高のサポートで支えてあげるわ♪」
		ELSEIF A == 1
			PRINTFORMW 「助手深鳥ふみ、いつでも出撃可能よ！ あんたのためなら、どんな裏方の仕事だってこなしてみせるわ」
		ELSE
			PRINTFORMW 「ふふ……あんたの右腕になれたみたいで誇らしいわね。二人三脚で、すべてを完璧に成し遂げましょ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、あたしの有能さにようやく気づいたようね。敏腕助手として働いてあげるわ」
		ELSEIF A == 1
			PRINTFORMW 「助手の仕事も取材の一環として活用させてもらうわよ。あんたの采配、しっかり見張ってるからね」
		ELSE
			PRINTFORMW 「指名されたからには手抜きはしないわよ。新聞部部長の仕事ぶり、とくとご覧なさい！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- おねしょ (TFLAG:13 == 49) ---
IF TFLAG:13 == 49
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うわああああっ！ み、見ないでぇ……っ！ お願いだから見ないで、転校生ぇ……っ！ あたし、こんな……恥ずかしくて死んじゃう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、嘘でしょ……あたしがおねしょだなんて……っ！ 記事にされたら社会的生命が絶たれるわ……っ！ 秘密にしてぇ……っ」
		ELSE
			PRINTFORMW 「ぐすっ……子供じゃないのに……っ。転校生、嫌いにならないで……お願いだから……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃああああっ!? な、何これ、おねしょ……!? 夢よ、これは悪夢よぉ……っ!!」
		ELSEIF A == 1
			PRINTFORMW 「見ないでよバカ！ シーツ洗ってくるから！ 一言でも他人に漏らしたら、末代まで呪ってやるんだからね……っ！」
		ELSE
			PRINTFORMW 「……っ、屈辱よ……！ 人生の汚点よ……！ あんた、記憶を消去しなさい……今すぐよ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 炬燵で睡眠 (TFLAG:13 == 100) ---
IF TFLAG:13 == 100
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……すぅ……すぅ……。……ん……転校生……こたつ、あったかいわね……むにゃ……」
		ELSEIF A == 1
			PRINTFORMW 「……ふぁ……あんたと一緒のこたつって、魔力があるわね……出られなくなっちゃった……」
		ELSE
			PRINTFORMW 「……ん……頭撫でてくれるの……？ ふふ……気持ちいい……もう少し寝かせて……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……すぅ……すぅ……。……はっ!? いつの間にか寝落ちしてたわ……！ こたつの罠ね……」
		ELSEIF A == 1
			PRINTFORMW 「うぅ、足がぬくぬくして出られない……。あんた、みかん取ってきなさいよ」
		ELSE
			PRINTFORMW 「……ん、風邪引くわよって？ あんたに心配される筋合いはないわよ……ふぁ……」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 素質変化・目覚め系（共通の書き方） ---
IF TFLAG:13 == 77
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あたしの中で、何かが新しく生まれ変わったみたい……。あんたが、あたしの世界を変えてくれたのよ」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、新たな素質に目覚めた深鳥ふみよ！ もっとあんたを夢中にさせてあげるわね♪」
		ELSE
			PRINTFORMW 「身体の奥が疼いて……なんだか不思議な感覚よ。あんたになら、全部曝け出せる気がするわ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「身体の変化……？ データとして記録しておく必要があるわね。客観的に分析しなきゃ」
		ELSEIF A == 1
			PRINTFORMW 「ふん、あたし自身も知らない一面が開花したってわけ？ 興味深いスクープね」
		ELSE
			PRINTFORMW 「何よ、そんな珍しいものを見るような目で見て……。あたしはあたしよ、変わらないわ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 昼食後の運動（LUNCH_EXERCISE_1側） (TFLAG:13 == 1) ---
IF TFLAG:13 == 1
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お昼休みの運動よ！ あんたとこうして中庭を歩くの、あたしの大事な息抜きなんだから♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、あんたの隣を歩くのって、なんだか誇らしいのよね。もっと胸を張りなさいよ♪」
		ELSE
			PRINTFORMW 「ちょっと、足がもつれちゃった……。支えて、転校生！ ……ふふ、わざとじゃないわよ？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「食後のウォーキングよ。健康管理も新聞部部長の責務だからね」
		ELSEIF A == 1
			PRINTFORMW 「歩きながら午後の取材スケジュールを確認するわ。あんたも頭叩き込んでおきなさい」
		ELSE
			PRINTFORMW 「ふぅ、少し風が気持ちいいわね。午後の授業に向けて気分転換よ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 昼食後の運動（LUNCH_EXERCISE_0側） (TFLAG:13 == 2) ---
IF TFLAG:13 == 2
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……ちょっと日陰で休憩しましょ。……あんたの肩に寄りかかってもいいかしら？」
		ELSEIF A == 1
			PRINTFORMW 「あんたと並んで芝生に座ってると、午後のチャイムなんて鳴らなきゃいいのにって思っちゃうわ」
		ELSE
			PRINTFORMW 「ふふん、あんたの手の甲をくすぐってあげる♪ ほら、ビクビクして可愛いわね！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「木陰で読書タイムよ。あんたも静かにしてなさいよね、騒いだら承知しないわ」
		ELSEIF A == 1
			PRINTFORMW 「ふぅ、お腹いっぱいで少し眠くなってきたわね……。居眠りしてたら起こしなさいよ」
		ELSE
			PRINTFORMW 「取材ノートの整理をするわ。あんた、余計なちょっかい出してこないでよ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 事後チェック（S系） (TFLAG:13 == 211) ---
IF TFLAG:13 == 211
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、身体中が熱くて……あんたに激しくされた痕、愛おしくてたまらないわ……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……あんたの爪痕もキスマークも、あたしにとっては愛の勲章よ。もっと刻んでいいのよ？」
		ELSE
			PRINTFORMW 「激しかったわね……。でも、あんたの情熱を身体いっぱいに浴びられて、あたし幸せよ……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……ちょっと乱暴すぎたんじゃない……？ ……でも、あんたのあんな必死な顔、嫌いじゃないわ」
		ELSEIF A == 1
			PRINTFORMW 「痛むけど……なんだか胸がじんじんするわ。……転校生、ぎゅって抱きしめて安心させて？」
		ELSE
			PRINTFORMW 「ふふん、あたしをこんなに乱暴にして……どう責任取ってくれるのかしらね、編集長殿？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁ……っ、身体中がズキズキ疼いて……たまらないわぁ……っ♪ もっと虐めてほしいくらいよ」
		ELSEIF A == 1
			PRINTFORMW 「んふ……痛みが快感に変わって溶けていくの……。あたし、完全に狂わされちゃったわね……っ♪」
		ELSE
			PRINTFORMW 「もっと乱暴にして……壊れるくらい激しく突かれたい……っ、あんたの淫らな獲物にしてぇ……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、痛っ……！ あんた、限度ってものを知りなさいよ！ 暴力反対よ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「身体中がミミズ腫れじゃない……っ！ こんなの、あんたの身勝手なサディズムよ……っ！」
		ELSE
			PRINTFORMW 「……っ、屈辱的ね……。でも、あたしは絶対に屈しないわ……ペンは剣よりも強いんだから……！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 事後チェック（L系） (TFLAG:13 == 212) ---
IF TFLAG:13 == 212
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……あんたの愛撫、すっごく優しくて……心が洗われるようだったわ……ありがと♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……っ、まだ余韻で身体がふわふわしてるの……。あんたのぬくもり、ずっと感じてたいわ」
		ELSE
			PRINTFORMW 「優しく抱きしめられるたびに……あたし、あんたなしじゃ生きられない身体になっちゃいそうよ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ふん、やけに丁寧だったわね。あたしを手懐けようったって、そうはいかないわよ」
		ELSEIF A == 1
			PRINTFORMW 「まあ、乱暴にされるよりはマシだけどね。……べ、べつに感謝してるわけじゃないわよ！」
		ELSE
			PRINTFORMW 「……身体は落ち着いたわ。でも、心の警戒は解かないんだからね」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 昼食後の運動（レズ分岐） (TFLAG:13 == 215) ---
IF TFLAG:13 == 215
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「女の子同士でこんな密着するなんて……ちょっとドキドキしちゃうじゃない……ふふっ」
		ELSEIF A == 1
			PRINTFORMW 「あんたが遠くから見てると思うと……なんだか背徳感で胸が熱くなっちゃうわね……♪」
		ELSE
			PRINTFORMW 「ふふん、女の子の身体の柔らかさ、取材完了よ。……でも、あたしの一番はあんただからね？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「な、何よ急に抱きついてきて……！ 友達同士のスキンシップにしては濃すぎない!?」
		ELSEIF A == 1
			PRINTFORMW 「ひゃっ!? どこ触ってるのよ！ 女の子同士だからって油断できないわね……！」
		ELSE
			PRINTFORMW 「く……っ、柔らかいけど……これ以上はノーコメントよ！ 取材打ち切り！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 昼食後の運動（押し倒し） (TFLAG:13 == 216) ---
IF TFLAG:13 == 216
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ……!? ちょ、ちょっと転校生、昼間っから押し倒すなんて……大胆すぎるわよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……人目があるかもしれないのに……スリル満点ね♪ あんたに襲われるなら、大歓迎よ」
		ELSE
			PRINTFORMW 「ん……っ、押し倒した責任、きっちり取ってよね……。あたしの唇、塞ぎなさい……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃああああっ!? な、何するのよバカ！ 白昼堂々の暴行未遂で告発するわよ!?」
		ELSEIF A == 1
			PRINTFORMW 「どきなさいよ！ 誰かに見られたらどうする気よ！ 新聞の一面トップになっちゃうでしょ!?」
		ELSE
			PRINTFORMW 「ちょっと……力でねじ伏せるなんて卑怯よ……！ 離しなさい、このケダモノ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 行事後のイチャイチャ (TFLAG:13 == 4) ---
IF TFLAG:13 == 4
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……イベント無事に終わったわね。さあ、二人だけの打ち上げを始めましょ……ぎゅっ♪」
		ELSEIF A == 1
			PRINTFORMW 「大成功よ、転校生！ 二人で勝ち取った成果ね。……今夜は朝まで、たっぷりイチャイチャしましょ？」
		ELSE
			PRINTFORMW 「みんなの前では我慢してたけど……もう限界よ。あんたを独り占めして、いっぱい甘えさせて……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お疲れ様、転校生！ あんたの頑張り、一番近くで見てたわよ。……ご褒美に、キスしてあげる♪」
		ELSEIF A == 1
			PRINTFORMW 「行事の興奮が冷めないわね……。ねぇ、二人きりで抜け出しちゃおっか？ ふふっ♪」
		ELSE
			PRINTFORMW 「ふふん、今日のMVPはあんたよ！ 新聞部の特別表彰として、あたしとのデート権を授与するわ！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ、疲れたわね……。でも取材の成果は上々よ、一面記事が書けそうだわ」
		ELSEIF A == 1
			PRINTFORMW 「あんたもご苦労様。まあ、及第点の働きはしてくれたんじゃない？」
		ELSE
			PRINTFORMW 「やっと一息つけるわね。あんた、冷たい飲み物買ってきなさいよ、喉がカラカラよ」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 調教後セックス（挿入あり） (TFLAG:13 == 213) ---
IF TFLAG:13 == 213
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあっ……っ、まだ足りないの……？ ふふ、あたしもよ……奥まで貫いて……っ！」
		ELSEIF A == 1
			PRINTFORMW 「あ……っ、繋がった瞬間、全身が歓喜で震えちゃう……。転校生……愛してる、愛してるわ……っ！」
		ELSE
			PRINTFORMW 「んんっ……あんたの種、全部ちょうだい……っ！ あたしのお腹を、あんたで満たしてぇ……っ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……はぁ……っ、事後なのにまだするの……？ ……もう、あんたの絶倫には敵わないわね……♪」
		ELSEIF A == 1
			PRINTFORMW 「あっ……あ……っ♪ 転校生……もっと強く突いて……！ あんたを感じてないと不安になっちゃうの……っ」
		ELSE
			PRINTFORMW 「ふふ……あたしのここ、すっかりあんたの形に馴染んじゃったわ……。もっと奥まで愛して……っ」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁっ……っ、おかわりセックス、最高ぉ……っ♪ 中でビクビク暴れてるのがたまらないわぁ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……挿れっぱなしで腰振ってぇ……っ！ 何回でもイかせて、あたしをおかしくしてぇ……っ♪」
		ELSE
			PRINTFORMW 「あっ……あっ……っ♪ 膣内がキュウキュウ締め付けちゃう……！ たっぷり中出ししてちょうだい……っ！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、まだやる気なの……!? 身体がもたないわよ……！ やめなさいよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「く……っ、また挿れるなんて……！ あんた、底なしのケダモノね……っ！」
		ELSE
			PRINTFORMW 「ん……っ、あ……っ！ （ど、どうしよう……身体が……勝手に快感を受け入れちゃう……っ）」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 調教後セックス（挿入なし） (TFLAG:13 == 214) ---
IF TFLAG:13 == 214
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、身体を密着させて……肌と肌が触れ合ってるだけで、胸がいっぱいよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……挿れなくても、あんたの愛撫とキスの嵐で……あたし、イっちゃいそう……っ」
		ELSE
			PRINTFORMW 「抱きしめ合って、息を重ねて……。転校生、あんたの匂いに包まれてると、本当に幸せよ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……っ、挿れないでイチャイチャするのも、じれったくて甘美ね……♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ……そこ、指で弄られたら……声が出ちゃうじゃない……っ。意地悪ね……♪」
		ELSE
			PRINTFORMW 「ふふん、あんたの愛撫にすっかり蕩かされちゃったわ。……ねぇ、もっと優しく撫でて？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあぁ……っ、挿れてくれないの……？ 焦らしプレイなんて生殺しよぉ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「指や舌先だけでも……こんなに感じちゃうなんて……っ、あたしの身体、変態すぎるわぁ……っ♪」
		ELSE
			PRINTFORMW 「お願い……挿れて……っ！ 擦り合わされるだけじゃ我慢できないのよぉ……っ！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、挿れないならさっさと離れなさいよ！ 抱きつかれてるだけでも暑苦しいわよ！」
		ELSEIF A == 1
			PRINTFORMW 「な、何よそのねっとりした愛撫……！ 挿れなきゃいいって問題じゃないでしょ……っ！」
		ELSE
			PRINTFORMW 「……っ、変なところ弄らないで……！ 声が出ちゃうから……やめなさいよ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 夜這い (TFLAG:13 == 5) ---
IF TFLAG:13 == 5
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……転校生……？ 来ちゃったわ……。あんたの顔が見たくて、眠れなかったの……入れて？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……夜這いなんて、はしたないって怒るかしら？ でも……あんたの温もりが恋しくて……」
		ELSE
			PRINTFORMW 「……今夜は朝まで、ずっとあんたの腕の中にいさせて……。あたしの全部、あげるから……っ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、べ、べつに寂しかったわけじゃないわよ！ あんたが夜更かししてないか見回りに来ただけよ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、深鳥ふみの夜間緊急取材よ！ 取材対象はもちろん……あんたの身体よ♪」
		ELSE
			PRINTFORMW 「……ねぇ、隣、入ってもいい……？ 一人で寝るの、なんだか寒くって……バカ……」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……夜這いに来ちゃったわ♪ 身体の奥が疼いて我慢できないの……あたしを鎮めてぇ……っ」
		ELSEIF A == 1
			PRINTFORMW 「あんたの部屋に忍び込んで……今夜は朝まで搾り取ってあげるわね……っ♪ 覚悟なさい！」
		ELSE
			PRINTFORMW 「んふ……寝込みを襲ってあげる♪ あんたの熱いモノ、あたしの口と蜜壺で迎えてあげるわね……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、何よ、人の部屋に忍び込んでくるなんて……夜這いのつもり!? 警察呼ぶわよ!?」
		ELSEIF A == 1
			PRINTFORMW 「ちょっと、出ていきなさいよ！ 鍵を閉め忘れたあたしも不覚だけど……あんた、最低よ！」
		ELSE
			PRINTFORMW 「……っ、何する気よ……！ こんな夜中に……あたしに指一本触れたら許さないんだから……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 夜這い（派生） (TFLAG:13 == 104) ---
IF TFLAG:13 == 104
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あんたの隣に潜り込めただけで、胸のドキドキが止まらないの……ぎゅってして？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……二人の秘密の夜ね。……転校生、好きよ……何回言っても足りないくらい……」
		ELSE
			PRINTFORMW 「朝が来るまで、ずっと溶け合っていたいわ……。あたしを抱きしめて、離さないでね……っ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……もう、抱きしめる力が強すぎるわよ……。……でも、すっごくあったかい……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……夜更かしした罰として、あたしにたっぷり甘えさせてあげるわね、転校生♪」
		ELSE
			PRINTFORMW 「誰にも言えない秘密の取材ね……。あんたの熱い鼓動、あたしの胸に直に響いてるわ……」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁ……っ、シーツの中で絡み合って……夜の帳が降りるまで貪り合いましょぉ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……暗闇の中で突かれるの、興奮が何倍にも跳ね上がるわぁ……っ！ もっと激しくしてぇ……っ」
		ELSE
			PRINTFORMW 「あんたの種、夜の間中ずっと膣内に注ぎ込まれっぱなし……最高に幸せよぉ……っ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、抱きついてこないでよ！ 息がかかって気持ち悪い……離れなさいよ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、こんな状況で冷静でいられるわけないでしょ……！ あんた、本当に鬼畜ね……っ！」
		ELSE
			PRINTFORMW 「……っ、明日の朝、絶対に告発してやるんだから……覚悟しなさいよね……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- C感覚の敏感化 (TFLAG:13 == 217) ---
IF TFLAG:13 == 217
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃぅっ……!? ちょ、ちょっと触っただけなのに……電気が走ったみたい……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……あんたが開発してくれたおかげで、ここ、すっかり弱点になっちゃったわ……責任取ってよね♪」
		ELSE
			PRINTFORMW 「んく……っ、擦れるだけで声が出ちゃう……。あんたの手先、魔法でもかかってるんじゃないの……？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「な、何よこれ……っ!? 軽く触れられただけで、腰が浮いちゃう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「うそでしょ……こんな敏感になるなんて……！ あんた、あたしの身体に何をしたのよ……っ!?」
		ELSE
			PRINTFORMW 「……っ、触らないで……！ 狂っちゃう……こんなの、あたしの身体じゃないみたいよ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- V感覚の敏感化 (TFLAG:13 == 218) ---
IF TFLAG:13 == 218
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あ……っ、奥が……疼いて疼いてたまらないの……。転校生、あんたので埋めてほしいのよ……っ」
		ELSEIF A == 1
			PRINTFORMW 「んあっ……っ、指が入っただけで……きゅんきゅん締め付けちゃう……っ！ 恥ずかしい……でも、気持ちいい……っ」
		ELSE
			PRINTFORMW 「ふふ……あたしの膣内、あんたの形を覚えて敏感になっちゃったみたい……♪ 責任取って、ずっと愛しなさいよね」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひぃっ……!? な、中が……熱くて痺れるみたい……っ！ 異物感だけでイっちゃいそう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「やめて……っ！ 指を動かさないで……！ 奥がキュウキュウ吸い付いちゃうの……恥ずかしい……っ！」
		ELSE
			PRINTFORMW 「……っ、信じられないわ……！ なんでこんな……牝の身体になっちゃったのよ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- A感覚の敏感化 (TFLAG:13 == 82) ---
IF TFLAG:13 == 82
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「う……っ、こんな不浄な場所まで……敏感にされちゃうなんて……。あんたの変態が移っちゃったわ……」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、お尻の穴がヒクヒク震えてる……っ。転校生の前で、こんな恥ずかしい姿……っ」
		ELSE
			PRINTFORMW 「ふふ……後ろまで開発されちゃって……あたし、もうあんたのおもちゃね……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃあっ!? な、何でそんなとこ弄るのよ！ ゾクゾクして……気持ち悪いくらい感じちゃうじゃない……っ！」
		ELSEIF A == 1
			PRINTFORMW 「うそでしょ……お尻で感じるなんて……！ 悪魔……変態……人間のクズよ……っ！」
		ELSE
			PRINTFORMW 「……っ、触らないでぇ……っ！ お尻が勝手に締め付けちゃうの……許してよぉ……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- B感覚の敏感化 (TFLAG:13 == 220) ---
IF TFLAG:13 == 220
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃんっ……!? 胸の先、つまんだだけで……身体の芯まで痺れちゃう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……慎ましい胸だけど、感度は一級品になっちゃったわね♪ あんた、もっと弄んでいいわよ……っ」
		ELSE
			PRINTFORMW 「んあっ……っ、服が擦れるだけでもビンビンに立っちゃうの……。転校生、あんたが鎮めてよぉ……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ!? 胸を摘まないでよ……っ！ 痛いんじゃなくて……変な痺れが走るじゃない……っ！」
		ELSEIF A == 1
			PRINTFORMW 「う……っ、先っぽが硬くなって……っ！ こんなサイズなのに、ビンビンに感じさせないでよバカ……っ！」
		ELSE
			PRINTFORMW 「……っ、触られるたびに声が出ちゃう……！ あんた、あたしの胸をどう改造したわけ……っ!?」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- [自慰しやすい]取得 (TFLAG:13 == 224) ---
IF TFLAG:13 == 224
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、あんたのこと思い出すだけで……身体が疼いて、指が勝手に下へ伸びちゃうの……責任取ってよね……っ」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……毎晩、あんたの顔を思い浮かべながら慰めてるなんて……口が裂けても言えないわ……♪」
		ELSE
			PRINTFORMW 「自慰しやすい身体になっちゃったわ。でも……あんたの手で直接触れられる方が、百万倍気持ちいいんだからね？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「な、何よこれ……っ！ 一人でいても、身体の奥が疼いて我慢できないなんて……異常よ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「嘘でしょ……あたしが自分で弄びたくなるなんて……！ こんな淫乱な身体、認めないんだから……っ！」
		ELSE
			PRINTFORMW 「……っ、指が勝手に動いちゃう……。誰にも見られたくない……こんな恥ずかしい姿……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- [両刀]取得 (TFLAG:13 == 225) ---
IF TFLAG:13 == 225
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、女の子の魅力にも目覚めちゃったわ♪ でも……転校生、あんたが一番なのは揺るがないわよ？」
		ELSEIF A == 1
			PRINTFORMW 「女同士の愛の形も、文学的には深く探求すべきテーマよ。……あんたも一緒に研究する？ ふふっ♪」
		ELSE
			PRINTFORMW 「視野が広がったってことよ。あんたを愛しながら、女の子とも仲良くできちゃう……無敵でしょ？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、女の子の身体に目が行っちゃうなんて……あたし、どうかしちゃったのかしら……」
		ELSEIF A == 1
			PRINTFORMW 「同性愛の扉が開いちゃったってわけ？ 新聞部部長として、多様性を身をもって体験する羽目になるとはね……」
		ELSE
			PRINTFORMW 「ふ、別に変な目で見ないでよ！ 美しいものを愛でるのは文学少女として当然の感性よ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- [サド]取得 (TFLAG:13 == 222) ---
IF TFLAG:13 == 222
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん……あんたの泣き顔を見てると、心の底からゾクゾクしてきちゃうの……♪ もっと啼かせてあげるわね？」
		ELSEIF A == 1
			PRINTFORMW 「小悪魔リードの極致よ！ あんたをいじめて快感に悶えさせるの、世界で一番楽しいわ……ふふっ♪」
		ELSE
			PRINTFORMW 「ほら、あんたの啼き声をあたしに聞かせなさい。新聞部の鬼編集長がお望みなのよ、逆らえないでしょ？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、やられっぱなしは終わりよ。これからはあたしがあんたをいたぶって楽しむ番ね！」
		ELSEIF A == 1
			PRINTFORMW 「あんたの苦痛と快感が入り混じった顔、最高に傑作ね。特ダネ写真にしてあげようかしら♪」
		ELSE
			PRINTFORMW 「支配する側の快感に目覚めちゃったわ。あんた、あたしの言う通りに動きなさいよね！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 主人公の[マゾ]取得（彼女の反応） (TFLAG:13 == 223) ---
IF TFLAG:13 == 223
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あら、転校生……あたしにいじめられるのがそんなに気持ちよかったわけ？ 可愛いマゾっ子ちゃんね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、あたしの毒舌と愛のムチにすっかり依存しちゃったのね。一生あたしの下僕でいなさいよ♪」
		ELSE
			PRINTFORMW 「あんたがマゾに目覚めたなら、あたしも容赦なく攻めてあげるわ。……ほら、もっとおねだりなさい？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……は？ あんた、いじめられて喜んでるわけ!? 変態にも程があるでしょ、気味が悪いわよ！」
		ELSEIF A == 1
			PRINTFORMW 「ふん、罵られたくてわざと怒らせてたってわけ？ 救いようのないドM男ね……！」
		ELSE
			PRINTFORMW 「調子狂うわね……。あたしが厳しく突っ込むたびに悦ぶなんて、記事にもできない変態よ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- キス夜這い (TFLAG:13 == 76) ---
IF TFLAG:13 == 76
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……ちゅっ……♪ あんたの寝顔見てたら、唇が恋しくて我慢できなかったの……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……夜這いでキスを奪っちゃったわ。……転校生、起きた？ もう一回、深くしましょ……？」
		ELSE
			PRINTFORMW 「んむ……っ、ちゅる……♪ 夜の静寂の中で、あんたの唇を独り占めするの……最高に甘いわ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、ちゅ……。……あ、起きちゃった？ ふふん、盗みキスの現行犯逮捕ね♪」
		ELSEIF A == 1
			PRINTFORMW 「べ、べつにあんたの唇が欲しかったわけじゃないわよ！ モーニングならぬミッドナイトコールよ！」
		ELSE
			PRINTFORMW 「ん……っ、ちゅぷ……。……あんたの寝息、甘くてドキドキしちゃう……。もっとキスして……？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……っ、じゅる……♪ 唇を吸いながら、身体を擦り付けてあげる……。夜の情欲、受け止めなさいよぉ……っ」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……キスだけで下着がぐっしょり濡れちゃったわ♪ ねぇ、このまま奥まで挿れちゃって……？」
		ELSE
			PRINTFORMW 「じゅぷ……っ、んむ……♪ あんたの涎、全部飲み干してあげる……。夜の牝犬にしてちょうだい……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、何よ、寝込みを襲ってキスするなんて！ 卑劣極まりないわよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んむ……っ!? 離しなさいよバカ！ 人の唇を勝手に奪うなんて、訴訟ものよ……っ！」
		ELSE
			PRINTFORMW 「……っ、息が……苦しい……！ 夜這いキスなんて……あんた、本当に恥知らずね……っ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 添い寝 (TFLAG:13 == 80) ---
IF TFLAG:13 == 80
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あったかい……。あんたの胸の中にいると、夜の冷たさも怖さも全部消えていくわ……」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……ぎゅってしててね。朝が来るまで、あんたの鼓動を子守唄にして眠りたいの……」
		ELSE
			PRINTFORMW 「あたしの居場所は、ここよ……。転校生の腕の中以外、どこにも行きたくないわ……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……べ、べつに一人で寝るのが寂しかったわけじゃないわよ！ あんたが寒そうだったからよ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……腕枕、気持ちいいわね。……今夜だけ特別に、添い寝を許可してあげるわ♪」
		ELSE
			PRINTFORMW 「あんたの温もりって、不思議と落ち着くのよね……。……おやすみ、転校生。夢でも会いましょ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふ……肌と肌を密着させて添い寝するだけで……奥が疼いて眠れなくなっちゃうわ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「シーツの中で抱き合って……足も絡め合って……。ねぇ、寝る前に一回だけ交わらない……？」
		ELSE
			PRINTFORMW 「あはぁ……っ、あんたの熱い体温、直に感じてると……朝まで我慢できそうにないわぁ……っ」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、なんであんたが添い寝してくるわけ!? 境界線を引きなさいよ、越えたら叩くわよ！」
		ELSEIF A == 1
			PRINTFORMW 「ちょっと、狭いわよ！ あっち向きなさいよ！ ……って、抱きついてこないでよバカ……っ！」
		ELSE
			PRINTFORMW 「……ふん、寒さ対策よ。変な気起こしたら容赦なく記事にするからね！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

;--- 奉仕事後 (TFLAG:13 == 97) ---
IF TFLAG:13 == 97
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……あんたのために尽くすのって、なんだかすごく満たされるわ……。お礼に、抱きしめて？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……綺麗になったでしょ？ あたしたちの愛の巣、いつでも心地よくしておきたいものね♪」
		ELSE
			PRINTFORMW 「疲れたあんたを癒してあげるのが、あたしの幸せよ。……転校生、いつもありがとね♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はい、お仕事終了よ！ 感謝の言葉と熱いキス、きっちり請求させてもらうわよ、ふふん♪」
		ELSEIF A == 1
			PRINTFORMW 「あんたのためだから張り切っちゃったじゃない……。……べ、べつに健気な彼女アピールじゃないわよ！」
		ELSE
			PRINTFORMW 「ふぅ……一仕事終えたあとの達成感ね！ あんた、あたしの肩くらい揉んでくれたっていいでしょ？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……奉仕で身体を動かしてたら、なんだかムラムラしてきちゃった……。抱いて、転校生……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「あんたに尽くして汚されるの、身体の芯までゾクゾクしちゃう……。もっとご奉仕させてぇ……っ」
		ELSE
			PRINTFORMW 「あはぁ……っ、汗かいて火照った身体……あんたの種で冷ましてちょうだい……っ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ、雑用完了よ！ 労働基準法違反で告発されないよう、あんたも気をつけなさいよね！」
		ELSEIF A == 1
			PRINTFORMW 「新聞部部長をコキ使うなんて、いい度胸ね。この埋め合わせは高くつくわよ！」
		ELSE
			PRINTFORMW 「……ふん、言われた通りやってあげたんだから、文句はないでしょ。あたしは休ませてもらうわ！」
		ENDIF
	ENDIF
	RETURN 1
ENDIF

RETURN 0
'''

with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

start_idx = text.find('@SELF_KOJO_ADD_K68')
end_idx = text.find('@KOJO_FAINT_K68')

assert start_idx != -1 and end_idx != -1, f"Could not find boundaries: {start_idx}, {end_idx}"

new_text = text[:start_idx] + get_self_kojo_add_text().strip() + '\r\n\r\n' + text[end_idx:]
new_text = re.sub(r'\r?\n', '\r\n', new_text)

raw = new_text.encode('cp932')
with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'wb') as f:
    f.write(raw)

print("Applied Group B (SELF_KOJO_ADD_K68) successfully! Written bytes:", len(raw))
