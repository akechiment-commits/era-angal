# -*- coding: utf-8 -*-
import sys

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'r', encoding='cp932') as f:
    text = f.read()

# =========================================================
# KOJO_FAINT_K69 (45 blanks)
# =========================================================
faint_old = '''@KOJO_FAINT_K69, ARG
SIF CFLAG:2 <= -100
	RETURN 0
; ◆書き方: 気絶・衰弱の場面。自前のタフさ/脆さで書き分ける。
; ▼具体: ARG=0～6 で状況が分かれる。
SELECTCASE ARG
CASE 0
;--- 気絶の瞬間（限界を迎える直前） ---
; ◆書き方: 力尽きる直前。苦痛か快楽の果てか、消え入る声で。
IF TALENT:85	; 【恋慕（主人公を呼ぶ）】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 1
;--- 目覚め・処女喪失の発覚 ---
; ▼状況: 気絶中に処女を奪われたことに気づいた瞬間。
;   好感度が大きく下がる場面。恋慕があっても動揺が勝つ書き分けを。
; ◆書き方: 喪失の絶望。愛する相手でも「なぜ今」という動揺が混ざる。
; 好感度が大きく下がる場面なので、甘い台詞にはしない。
IF TALENT:85	; 【恋慕（それでも揺れる）】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 2
;--- 目覚め・中出しの発覚 ---
; ▼状況: 気絶中に膣内射精されたことに気づいた瞬間。
; ◆書き方: 腹の奥に残る熱や違和感。望まぬ妊娠への恐れが主軸。
IF TALENT:85	; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 3
;--- 目覚め・痕跡の発覚 ---
; ▼状況: 気絶中に愛撫・調教された痕跡（体液や痛み）に気づいた瞬間。
; ◆書き方: 身体に残る熱や気だるさへの戸惑い。
IF TALENT:85	; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 4
;--- 気絶が絡む妊娠発覚 ---
; ▼状況: 気絶中に仕込まれた子供を妊娠したことが判明した瞬間。
; ◆書き方: 望まぬ妊娠の重み。恋慕があれば母性と葛藤が混ざる。
IF CFLAG:TARGET:104 == 1 && TALENT:85	; 【主人公の子・恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF CFLAG:TARGET:104 == 1	; 【主人公の子・恋慕なし】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 5
;--- 衰弱療養入り ---
; ▼状況: 体力が限界を超え、しばらく休養が必要になった時の別れ際。
; ◆書き方: 申し訳なさや、早く戻りたい焦り。
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASE 6
;--- 療養から復帰 ---
; ▼状況: 衰弱療養から回復し、調教に復帰した瞬間。
; ◆書き方: 回復の報告。待たせた相手への気遣い。
; （※口上テンプレ拡張枠。KOJO_FAINT 呼び出し側に CASE 6 の受け口が必要）
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASEELSE
;--- （台詞を置けない）心身損壊ペナルティ発生時 ---
; ※このCASEはメッセージ不要（システム側で処理）
ENDSELECT
RETURN 0'''

faint_new = '''@KOJO_FAINT_K69, ARG
SIF CFLAG:2 <= -100
	RETURN 0
; ◆書き方: 気絶・衰弱の場面。自前のタフさ/脆さで書き分ける。
; ▼具体: ARG=0～6 で状況が分かれる。
SELECTCASE ARG
CASE 0
;--- 気絶の瞬間（限界を迎える直前） ---
; ◆書き方: 力尽きる直前。苦痛か快楽の果てか、消え入る声で。
IF TALENT:85	; 【恋慕（主人公を呼ぶ）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あ、たまが……ぼんやりして……。ごめんね、転校生くん……わたし、もう……」
	ELSEIF A == 1
		PRINTFORMW 「息が……うまく、吸えないの……。転校生くん、手……握ってて……」
	ELSE
		PRINTFORMW 「視界が、真っ暗になって……。時間切れ、かな……ふふ……っ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「う、そ……もう、立っていられない……。誰か……」
	ELSEIF A == 1
		PRINTFORMW 「だめ……これ以上は、もう無理だよ……っ」
	ELSE
		PRINTFORMW 「身体の力が……抜けちゃう……。助けて……っ」
	ENDIF
ENDIF
CASE 1
;--- 目覚め・処女喪失の発覚 ---
; ▼状況: 気絶中に処女を奪われたことに気づいた瞬間。
;   好感度が大きく下がる場面。恋慕があっても動揺が勝つ書き分けを。
; ◆書き方: 喪失の絶望。愛する相手でも「なぜ今」という動揺が混ざる。
; 好感度が大きく下がる場面なので、甘い台詞にはしない。
IF TALENT:85	; 【恋慕（それでも揺れる）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「痛い……。それに、この血……。嘘……わたし、寝ている間に……？」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん……？ わたし、大事なものをなくしちゃったみたい……どうして……」
	ELSE
		PRINTFORMW 「こんな形で失うなんて……。わたし、ちゃんと覚えているときに……捧げたかったな……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「痛っ……！？ 嘘、血が出てる……！？ わたしに、何をしたの……っ！？」
	ELSEIF A == 1
		PRINTFORMW 「ひどいよ……気絶してる間にこんなことするなんて……あんまりだよ……っ」
	ELSE
		PRINTFORMW 「神さま……わたし、汚されちゃったの……？ どうして……っ」
	ENDIF
ENDIF
CASE 2
;--- 目覚め・中出しの発覚 ---
; ▼状況: 気絶中に膣内射精されたことに気づいた瞬間。
; ◆書き方: 腹の奥に残る熱や違和感。望まぬ妊娠への恐れが主軸。
IF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お腹の奥が、すごく熱くて重たいの……。……中に、注いじゃったんだね……？」
	ELSEIF A == 1
		PRINTFORMW 「こんなにいっぱい……。ねぇ、わたし……あなたの赤ちゃん、できちゃうのかな……」
	ELSE
		PRINTFORMW 「気絶してる隙に注ぎ込むなんて、ずるいよ……。でも、あなたの温もり……すごく感じるよ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「なにか、奥から溢れてきてる……。嘘、中に注いだの……！？ 困るよ、そんなの……っ」
	ELSEIF A == 1
		PRINTFORMW 「どうして避妊してくれなかったの……？ もし子供ができたら、どうするつもりなの……っ」
	ELSE
		PRINTFORMW 「こんなの勝手すぎるよ……。起きてる時なら、絶対に断ったのに……っ」
	ENDIF
ENDIF
CASE 3
;--- 目覚め・痕跡の発覚 ---
; ▼状況: 気絶中に愛撫・調教された痕跡（体液や痛み）に気づいた瞬間。
; ◆書き方: 身体に残る熱や気だるさへの戸惑い。
IF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「う、身体中が痛むよ……。転校生くん、わたしが眠ってる間に……いっぱい悪戯したんだね？」
	ELSEIF A == 1
		PRINTFORMW 「首筋に赤い痕が……。ふふ、まるでわたしに印をつけたみたいだね」
	ELSE
		PRINTFORMW 「少し身体が重たいけど……あなたがずっとそばにいてくれたなら、許しちゃうかな」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「身体が痛くて、あざだらけだよ……。眠ってる無抵抗な相手に、なんてことするの……」
	ELSEIF A == 1
		PRINTFORMW 「こんなひどい痕……学校で誰かに見られたら、どう言い訳すればいいの……」
	ELSE
		PRINTFORMW 「乱暴だよ……。いくらなんでも、やりすぎだと思う……」
	ENDIF
ENDIF
CASE 4
;--- 気絶が絡む妊娠発覚 ---
; ▼状況: 気絶中に仕込まれた子供を妊娠したことが判明した瞬間。
; ◆書き方: 望まぬ妊娠の重み。恋慕があれば母性と葛藤が混ざる。
IF CFLAG:TARGET:104 == 1 && TALENT:85	; 【主人公の子・恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お腹の中に、新しい命が宿ってるの……。ふふ、転校生くんとわたしの、赤ちゃんだね」
	ELSEIF A == 1
		PRINTFORMW 「わたし、お母さんになるんだね……。あなたの子供なら、大切に育てたいな」
	ELSE
		PRINTFORMW 「神さまからの授かりものだね。転校生くん、二人で良いお父さんとお母さんになろうね」
	ENDIF
ELSEIF CFLAG:TARGET:104 == 1	; 【主人公の子・恋慕なし】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「赤ちゃんが、できたみたい……。でも、こんな関係のまま産んでいいのかな……」
	ELSEIF A == 1
		PRINTFORMW 「お腹に命が宿ったのは嬉しいけれど……これからのこと、ちゃんと考えてほしいな」
	ELSE
		PRINTFORMW 「わたし、どうしたらいいんだろ……。親にもいちかにも、まだ言えないよ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「わたしのお腹に……命が……？ 嘘でしょ、誰の子かもわからないなんて……」
	ELSEIF A == 1
		PRINTFORMW 「神さま、どうして……。わたし、どうやって生きていけばいいの……っ」
	ELSE
		PRINTFORMW 「こんなの悪夢だよ……。誰か、嘘だと言って……っ」
	ENDIF
ENDIF
CASE 5
;--- 衰弱療養入り ---
; ▼状況: 体力が限界を超え、しばらく休養が必要になった時の別れ際。
; ◆書き方: 申し訳なさや、早く戻りたい焦り。
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ごめんね、転校生くん……。少しだけ、神社の離れで休ませてもらうね」
	ELSEIF A == 1
		PRINTFORMW 「身体が思うように動かなくて……。早く元気になって、またあなたに会いに来るからね」
	ELSE
		PRINTFORMW 「心配かけてごめんね。わたしがいない間、寂しがっちゃだめだよ？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「もう限界みたい……。しばらく静かに横になって、休ませてほしいな……」
	ELSEIF A == 1
		PRINTFORMW 「だめだな、起き上がれないよ……。少しの間、療養することにするね」
	ELSE
		PRINTFORMW 「ごめんなさい、お役目を果たせそうにないの……。お休みをもらうね」
	ENDIF
ENDIF
CASE 6
;--- 療養から復帰 ---
; ▼状況: 衰弱療養から回復し、調教に復帰した瞬間。
; ◆書き方: 回復の報告。待たせた相手への気遣い。
; （※口上テンプレ拡張枠。KOJO_FAINT 呼び出し側に CASE 6 の受け口が必要）
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ただいま、転校生くん。ふふ、すっかり元気になったよ。会いたかったな」
	ELSEIF A == 1
		PRINTFORMW 「もう大丈夫だよ。待たせちゃってごめんね。またいっぱい、一緒に過ごそうね」
	ELSE
		PRINTFORMW 「神樹の力と、あなたの顔が見たいって気持ちで、早く治っちゃったみたい♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お待たせしました。おかげさまで、体調もすっかり元通りになったよ」
	ELSEIF A == 1
		PRINTFORMW 「心配をかけてごめんね。もう無理のない範囲でお手伝いできると思うよ」
	ELSE
		PRINTFORMW 「お休みをいただいてありがとう。今日からまた、よろしくね」
	ENDIF
ENDIF
CASEELSE
;--- （台詞を置けない）心身損壊ペナルティ発生時 ---
; ※このCASEはメッセージ不要（システム側で処理）
ENDSELECT
RETURN 0'''

assert faint_old in text, 'faint_old not found'
text = text.replace(faint_old, faint_new)

# =========================================================
# KOJO_CLUB_K69 (30 blanks)
# =========================================================
club_old = '''@KOJO_CLUB_K69
;--- 運動系 (TFLAG:82 == 0) ---
; ◆書き方: 運動部での汗を流す場面。爽やかさ・真剣さ・応援の気持ち。
; ※彼女が運動部所属なら自分の部活での姿を、文化部等なら運動に不慣れな様子を書く。
IF TFLAG:82 == 0
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
;--- 表現系 (TFLAG:82 == 1) ---
; ◆書き方: 文化・表現系（美術/演劇/音楽/書道等）での活動。自己表現へのこだわりや恥じらい。
IF TFLAG:82 == 1
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
;--- 知識系 (TFLAG:82 == 2) ---
; ◆書き方: 学問・研究系（文芸/新聞/科学/オカルト等）での活動。探究心や知的なやり取り。
IF TFLAG:82 == 2
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
;--- 一緒に自習 (TFLAG:82 == 3) ---
; ◆書き方: 二人で机を並べての勉強。日常の静かな親密さ。教え合いなど。
IF TFLAG:82 == 3
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
;--- 生活系 (TFLAG:82 == 4) ---
; ◆書き方: 家政・奉仕・生徒会系での活動。手料理や身の回りの世話、実務の様子。
IF TFLAG:82 == 4
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
RETURN 0'''

club_new = '''@KOJO_CLUB_K69
;--- 運動系 (TFLAG:82 == 0) ---
; ◆書き方: 運動部での汗を流す場面。爽やかさ・真剣さ・応援の気持ち。
; ※彼女が運動部所属なら自分の部活での姿を、文化部等なら運動に不慣れな様子を書く。
IF TFLAG:82 == 0
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、弓の引き方を教えてあげるね。背筋をピンと伸ばして……そう、上手だよ」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんと一緒に汗を流すの、すごく楽しいな。次はいっしょに的を狙ってみよっか」
		ELSE
			PRINTFORMW 「わたしの真ん中に当たった矢みたいに、わたしの心もあなたでいっぱいだよ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「弓道は呼吸と精神統一が大事なんだよ。雑念を捨てて、的に集中してみてね」
		ELSEIF A == 1
			PRINTFORMW 「矢を番えるときは、指先の力を抜くのがコツだよ。ふふ、やってみる？」
		ELSE
			PRINTFORMW 「部長として、しっかり指導してあげるね。怪我をしないように気をつけて進めよう」
		ENDIF
	ENDIF
ENDIF
;--- 表現系 (TFLAG:82 == 1) ---
; ◆書き方: 文化・表現系（美術/演劇/音楽/書道等）での活動。自己表現へのこだわりや恥じらい。
IF TFLAG:82 == 1
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「神楽舞の動き、見ててくれた？ あなたに見つめられてると、いつもより心がこもっちゃうな」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、表現するって奥が深いね。今のわたしの気持ち、舞であなたに伝わったかな？」
		ELSE
			PRINTFORMW 「転校生くんの絵や歌、わたしすごく好きだよ。もっと近くで見せてほしいな」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「神社でのお神楽も、一種の表現なのかな。見てくれる人の心が澄むといいな」
		ELSEIF A == 1
			PRINTFORMW 「自分を表現するのって、少し照れくさいね。でも、新しい発見があって楽しいよ」
		ELSE
			PRINTFORMW 「伝統的な所作も、基本を覚えると美しいものだよ。よかったら一緒にやってみない？」
		ENDIF
	ENDIF
ENDIF
;--- 知識系 (TFLAG:82 == 2) ---
; ◆書き方: 学問・研究系（文芸/新聞/科学/オカルト等）での活動。探究心や知的なやり取り。
IF TFLAG:82 == 2
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「二人で調べものしてると、なんだか図書室デートみたいでドキドキしちゃうね」
		ELSEIF A == 1
			PRINTFORMW 「難しい本も、転校生くんが教えてくれるとすんなり頭に入ってくるよ。ふふ、頼もしいな」
		ELSE
			PRINTFORMW 「わたしの知らない世界のこと、もっと教えて？ あなたの言葉で聞きたいの」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「古い文献を読むのは得意だよ。神社の古文書も、よく祖父と読んでいたからね」
		ELSEIF A == 1
			PRINTFORMW 「知識を深めるのは良いことだね。新しいことを知ると、世界が広がる気がするよ」
		ELSE
			PRINTFORMW 「ふふ、熱心にお勉強してるんだね。邪魔にならないように、静かに見守ってるね」
		ENDIF
	ENDIF
ENDIF
;--- 一緒に自習 (TFLAG:82 == 3) ---
; ◆書き方: 二人で机を並べての勉強。日常の静かな親密さ。教え合いなど。
IF TFLAG:82 == 3
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、ノートの端にあなたの似顔絵描いちゃった。……見ちゃだめだよ、恥ずかしいから」
		ELSEIF A == 1
			PRINTFORMW 「隣にあなたがいてくれるだけで、勉強も頑張れちゃうな。休憩に、お茶でも淹れよっか」
		ELSE
			PRINTFORMW 「わからないところがあったら聞いてね？ 先輩だから、一応頼りにしていいんだよ？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「静かに机に向かう時間も大切だね。集中して、予定のところまで終わらせちゃおう」
		ELSEIF A == 1
			PRINTFORMW 「勉強の合間に、深呼吸してみて。頭がすっきりして効率が上がるよ」
		ELSE
			PRINTFORMW 「予習と復習は毎日コツコツやるのが一番だね。一緒に頑張ろうね」
		ENDIF
	ENDIF
ENDIF
;--- 生活系 (TFLAG:82 == 4) ---
; ◆書き方: 家政・奉仕・生徒会系での活動。手料理や身の回りの世話、実務の様子。
IF TFLAG:82 == 4
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「今日はお料理当番だよ。あなたの好物をたくさん作っちゃうから、楽しみにしててね」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、エプロン姿、似合ってるかな？ 新婚さんみたいだねって言われたら照れちゃうな」
		ELSE
			PRINTFORMW 「美化委員の仕事も、あなたと一緒だとあっという間に終わっちゃうね。綺麗になって気持ちいいね」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お掃除や後片付けは美化委員として腕が鳴るよ。隅々までピカピカに磨き上げようね」
		ELSEIF A == 1
			PRINTFORMW 「お料理、得意なんだ。手際よく準備するから、味見のお手伝いをお願いできるかな？」
		ELSE
			PRINTFORMW 「身の回りを整えると、心も清らかになる気がするね。さぁ、もうひと頑張りだよ」
		ENDIF
	ENDIF
ENDIF
RETURN 0'''

assert club_old in text, 'club_old not found'
text = text.replace(club_old, club_new)

with open('ERB/CHAR/CHAR_69_神樹はじめ_新設.ERB', 'w', encoding='cp932', newline='\r\n') as f:
    f.write(text)

print('Applied faint & club successfully!')
