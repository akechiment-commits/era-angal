# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 3A 生成スクリプト (朝・日常・スキンシップ・成長)

part3a_code = """
@SELF_KOJO_ADD_K70
; (2026-10-29変更): 旧 SELF_KOJO_K には組み込まない。
; 各キャラの独立ファイル CHAR_NN_名前_新設.ERB の @SELF_KOJO_ADD_K{n} に
; この分岐一式を置き、EVENT_K の @SELF_KOJO から対象IDを振り分けて呼ぶ。

;--- イベント: キス (TFLAG:13 == 19) ---
IF TFLAG:13 == 19
	IF TALENT:89 || TALENT:88	; 【親愛】/【相愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん、ちゅ……♪ おはよ、転校生くん。朝の充電キス、完了ッス♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、まだ寝ぼけてるッスね？ おねえさんのキスで、シャキッと目覚めるッスよ♪」
		ELSE
			PRINTFORMW 「……ちゅっ。転校生くんの寝顔、可愛すぎて我慢できなかったッス……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよッス、転校生くん！ ふふ、朝からキスなんてちょっと照れるッスねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「ん、ちゅ……♪ んふふ、今日も一日、あたしと一緒に省エネでいくッスよ♪」
		ELSE
			PRINTFORMW 「朝の挨拶代わりのちゅーッス♪ 転校生くん、顔赤くなってるっしょ？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ、ちゅる……♪ 朝からこんな熱いキスされたら、体がおっ立っちゃうッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、もっと舌絡めてほしいッスか？ 学校サボって朝からエッチするッスかねぇ……♪」
		ELSE
			PRINTFORMW 「……んっ、は……♪ 転校生くんの唾液、甘くて朝の目覚ましに最高ッスよぉ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむっ!? ……お、おはよッス……。急にキスして起こすなんて、反則ッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「おおうっ!? な、なにするんスか……！ 顔が真っ赤になっちゃったッスよ……」
		ELSE
			PRINTFORMW 「ふあぁ……おはようッス。朝の挨拶にしては、ちょっと刺激が強すぎるッスよ……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: フェラ（朝・強制） (TFLAG:13 == 3) ---
IF TFLAG:13 == 3
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ、じゅる……♪ 転校生くん、朝から元気いっぱいッスねぇ……いっぱい吸ってあげるッス♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝立ちしてるの見たら、我慢できなくなっちゃったッス♪ んちゅ……美味しいッスよぉ」
		ELSE
			PRINTFORMW 「んくっ……じゅぽ……♪ 転校生くんのここ、すっごくカチカチッス。全部飲ませてほしいッスね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむっ……朝から咥えさせられるなんて……っ。早く出して楽にしてほしいッス……」
		ELSEIF A == 1
			PRINTFORMW 「じゅる……っ。ふあ……口が疲れるッスよぉ……。でも、手抜きすると怒られそうッスね……」
		ELSE
			PRINTFORMW 「んぐ……っ、んちゅ……。転校生くん、朝から飛ばしすぎッス……っ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: フェラ（朝・通常） (TFLAG:13 == 87) ---
IF TFLAG:13 == 87
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、おはようッス♪ 朝の目覚ましに、あたしのお口でスッキリさせてあげるッスよ……んちゅ♪」
		ELSEIF A == 1
			PRINTFORMW 「んむ……じゅるる……♪ 転校生くん、ビクッて跳ねたッスね。気持ちいいっしょ？ んふっ♪」
		ELSE
			PRINTFORMW 「ペロ……ちゅっ♪ おねえさんのご奉仕、たっぷり味わうッスよ。そのまま口の中に出していいッスからね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「朝から奉仕ッスかぁ……。顎が疲れるから、手早く済ませてほしいッスよ？ んむ……」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……じゅる……。転校生くんがスッキリするなら、ちょっとくらい頑張るッスかね」
		ELSE
			PRINTFORMW 「ふあ……咥えながら寝ちゃいそうッス……。んぐっ、大きくしちゃダメッスよぉ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: パイズリ (TFLAG:13 == 8) ---
IF TFLAG:13 == 8
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あたしの薄い胸でパイズリとか……転校生くんも物好きッスねぇ。でも、一生懸命挟んであげるッス♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ、よいしょ……擦れるとあたしの先っぽも擦れて、変な感じッス……♪ 転校生くん、あったかいッスよ」
		ELSE
			PRINTFORMW 「ふふっ、胸に挟まれて嬉しそうッスね♪ 小さくても……転校生くんを気持ちよくしてあげたいッスからね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「パイズリッスか……？ あたしの胸、あんまり大きくないから挟みづらいと思うんスけど……」
		ELSEIF A == 1
			PRINTFORMW 「んしょ……これ、腕が疲れるッスねぇ。ちゃんと気持ちよくなってるッスか？」
		ELSE
			PRINTFORMW 「胸の間でゴシゴシするの、くすぐったいッスよぉ……早くスッキリしてほしいッス」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: セックス (TFLAG:13 == 9) ---
IF TFLAG:13 == 9
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……♪ 朝から繋がっちゃったッスね……っ。転校生くんのが奥まで入って、ポカポカするッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁっ……っ、転校生くん、あったかい……っ。このまま抱き合って、二度寝したいッスねぇ……♪」
		ELSE
			PRINTFORMW 「んっ、くぅ……♪ 朝一番のエッチって、なんだかすっごく染みるッス……転校生くん、もっと突いてほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……！ 朝からいきなり入れるなんて、元気すぎるッスよぉ……」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……奥が突かれて、頭がぼーっとするッス……。省エネどころじゃないッスね……」
		ELSE
			PRINTFORMW 「んくっ……っ。激しく動かないでほしいッス……朝から疲れちゃうッスよぉ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: セックス（主導） (TFLAG:13 == 103) ---
IF TFLAG:13 == 103
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、転校生くん、寝起きでぼーっとしてる間に……乗っかっちゃったッス♪ んあぁっ……入ったッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ、ふぅ……♪ 転校生くんの上に跨って動くの、結構カロリー消費するッスけど……気持ちいいから許すッス♪」
		ELSE
			PRINTFORMW 「朝立ちしたモノを放置するのはもったいないっしょ？ ほら、あたしの奥でいっぱい暴れてほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えいっ、と。あたしから挿れちゃうッスよ……んっ、ふぅ。動くの疲れるから、下から突いてほしいッス」
		ELSEIF A == 1
			PRINTFORMW 「跨っちゃったッス♪ 転校生くん、観念してあたしの腰使いに付き合うッスよ〜」
		ELSE
			PRINTFORMW 「ふあぁ……上になると自分のペースでできるから楽ッスね。ゆっくり揺らすッスよ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 手コキ (TFLAG:13 == 10) ---
IF TFLAG:13 == 10
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、あたしの手でシコシコしてあげるッス♪ ほら、だんだん固くなって熱くなってきたっしょ？」
		ELSEIF A == 1
			PRINTFORMW 「んふふ、手抜きに見えて急所は外さないッスよ？ 転校生くんのビクビクしてるとこ、撫で回しちゃうッス♪」
		ELSE
			PRINTFORMW 「朝のお手入れッスね〜♪ 手のひらでぎゅーって包み込んであげるッスから、気持ちよくなってほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「手で擦ればいいんスね？ 省エネストロークで、要領よくイカせてあげるッスよ」
		ELSEIF A == 1
			PRINTFORMW 「ほら、シコシコ……。転校生くん、あんまりビクビク跳ねないでほしいッス、手が滑るッスよ」
		ELSE
			PRINTFORMW 「ふあ……手首が疲れるッスねぇ。もう出そうッスか？ 早く出しちゃうッスよ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 手コキ（主導） (TFLAG:13 == 86) ---
IF TFLAG:13 == 86
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん♪ 転校生くんが起きる前に、手の中でこんなにおっきくしちゃったッスよ〜♪」
		ELSEIF A == 1
			PRINTFORMW 「ほら、先っぽから嬉しそうに汁が出てるッスよ？ おねえさんの手コキ、極楽っしょ♪」
		ELSE
			PRINTFORMW 「ぎゅっと握って、すりすり……♪ 転校生くんが気持ちよさそうに喘ぐ顔、大好物ッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、勝手に弄っちゃったッス。転校生くんのここ、すっかり起き上がってるッスね」
		ELSEIF A == 1
			PRINTFORMW 「握力は控えめに、リズムよく動かすッスよ。省エネでも効果抜群っしょ？」
		ELSE
			PRINTFORMW 「じっとしててほしいッス。あたしが手早くスッキリさせてあげるッスからね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 主導1 (TFLAG:13 == 88) ---
IF TFLAG:13 == 88
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、朝からあたしに甘えたいんスか？ いいッスよ、よしよししてあげるッス♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、無防備な転校生くんを朝からからかうの、最高に楽しいッスねぇ♪」
		ELSE
			PRINTFORMW 「おねえさんが主導権握っちゃうッスよ♪ ほら、あたしの言うこと聞いて、大人しくするッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「朝からご苦労なことッスねぇ。ま、あたしのペースでやらせてもらうッスよ」
		ELSEIF A == 1
			PRINTFORMW 「動くの面倒ッスけど、ちょっとくらいなら相手してあげるッスよ」
		ELSE
			PRINTFORMW 「ふあぁ……転校生くん、ちょっかい出しすぎッス。お返しにツンツンしちゃうッスよ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 主導2 (TFLAG:13 == 89) ---
IF TFLAG:13 == 89
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふふ、今朝はあたしが攻め攻めモードッスよ♪ 転校生くん、逃げられないッスからね♪」
		ELSEIF A == 1
			PRINTFORMW 「ほらほら、どこ触られたら嬉しいんスか？ 正直に言わないと、焦らしちゃうッスよ〜♪」
		ELSE
			PRINTFORMW 「転校生くんを翻弄するの、癖になりそうッスねぇ♪ もっと可愛い声聞かせてほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あたしがリードする番ッスか？ 手加減はするッスけど、文句は受け付けないッスよ」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、どんな反応するか楽しみッスね。省エネイタズラ、開始ッス♪」
		ELSE
			PRINTFORMW 「あんまり暴れないでほしいッス。疲れちゃうっしょ？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 添い寝 (TFLAG:13 == 83) ---
IF TFLAG:13 == 83
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、ぎゅーっ♪ んふふ、世界で一番あったかいお布団ッスねぇ……大好きッスよ」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……転校生くんの胸に顔を埋めると、すっごく落ち着くッス……。このままずっと一緒にいたいッスね」
		ELSE
			PRINTFORMW 「んみゅ……サチエと一緒に寝るのもいいッスけど、転校生くんと添い寝するのが最高の極楽ッスよ……♪」
		ENDIF
	ELSEIF TALENT:153
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、腕枕してほしいッス♪ ふふ、省エネカップルの二度寝タイム、開始ッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「すやぁ……♪ 転校生くんの心臓の音聞いてると、自然と眠くなってくるッスねぇ……」
		ELSE
			PRINTFORMW 「あったかいッスね……。転校生くんの手を握ったまま、もう少しだけ寝かせてほしいッス」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……誰かと一緒に寝るのって、体温が分け合えて省エネになるッスね……すやぁ」
		ELSEIF A == 1
			PRINTFORMW 「むにゃ……転校生くん、寝相悪くしないでほしいッスよ……むにゃむにゃ……」
		ELSE
			PRINTFORMW 「添い寝くらいなら減るもんじゃないッスからね。おやすみなさいッス〜」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 膝枕 (TFLAG:13 == 84) ---
IF TFLAG:13 == 84
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、あたしの膝枕、寝心地はどうッスか？ 転校生くんの頭、優しく撫で撫でしてあげるッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんのお顔、上から見下ろすのすっごく好きッスよ♪ 愛おしくて、ちゅーしたくなっちゃうッスね」
		ELSE
			PRINTFORMW 「お疲れさまッス、転校生くん。あたしの膝の上で、嫌なこと全部忘れちゃうッスよ……♪」
		ENDIF
	ELSEIF TALENT:153
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はい、膝枕ッス♪ 太ももぷにぷにしてるっしょ？ 好きなだけ甘えていいッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、膝枕してあげる代わりに、あとで図書室の本運ぶの手伝ってほしいッスね♪」
		ELSE
			PRINTFORMW 「転校生くんが気持ちよさそうに目を閉じてるの見てると、あたしまで眠くなってくるッス……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「膝枕ッスか？ 脚が痺れるから、短時間限定ッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「はいはい、ゴロンとするッス。たまにはおねえさんらしいことしてあげるッスよ」
		ELSE
			PRINTFORMW 「ふあぁ……頭乗っけられると、ずっしり重みがあるッスねぇ。よしよしッス」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 抱擁 (TFLAG:13 == 85) ---
IF TFLAG:13 == 85
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、ぎゅーっ♪ あたしの全部で抱きしめちゃうッスよ。あったかいッスねぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふっ、抱き合ってると充電されるッスね。転校生くんエネルギー、満タンッス！」
		ELSE
			PRINTFORMW 「……もうちょっと強く抱きしめてほしいッス。転校生くんの匂い、胸いっぱいに吸い込みたいッスよ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっと、ハグッスか？ ふあぁ、あったかくてエコ暖房ッスねぇ」
		ELSEIF A == 1
			PRINTFORMW 「ぎゅー……。転校生くん、落ち着くッスね。このまま動きたくないッスよ」
		ELSE
			PRINTFORMW 「急に抱きついてきてどうしたんスか？ ま、あたしは拒まないッスけどね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 見つめる (TFLAG:13 == 90) ---
IF TFLAG:13 == 90
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じーっ……♪ 転校生くんのお顔、じっと見つめてるだけで幸せな気分になるッスよ」
		ELSEIF A == 1
			PRINTFORMW 「おやぁ？ 目が合っちゃったッスね♪ 見つめ合い勝負ッスか？ 負けないッスよ〜」
		ELSE
			PRINTFORMW 「……転校生くんの瞳、綺麗ッスね。夜空の星を映してるみたいで、見惚れちゃうッス」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じーーっ……。なんスか？ あたしの顔になにかついてるッスかね？」
		ELSEIF A == 1
			PRINTFORMW 「見つめ返してみるッス。ふあぁ……瞬き我慢すると目が乾くッスよ」
		ELSE
			PRINTFORMW 「あんまりジロジロ見られると、さすがのあたしも照れるッスよ〜」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 頬を撫でる (TFLAG:13 == 91) ---
IF TFLAG:13 == 91
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふっ、転校生くんの手、ひんやりしてて気持ちいいッス……♪ すりすり……」
		ELSEIF A == 1
			PRINTFORMW 「頬っぺた撫でられるの、サチエの気分がよくわかるッスねぇ……喉がゴロゴロ鳴っちゃいそうッス♪」
		ELSE
			PRINTFORMW 「転校生くんに優しく触れられると、それだけで全身の力が抜けちゃうッスよぉ……♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおう、頬っぺたつままないでほしいッスよ？ 伸びちゃうっしょ」
		ELSEIF A == 1
			PRINTFORMW 「ふあ……撫でられると眠気倍増ッスねぇ。催眠術ッスか？」
		ELSE
			PRINTFORMW 「ん〜？ スキンシップッスね。よしよし、されるがままになっておくッス」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 手をつなぐ (TFLAG:13 == 92) ---
IF TFLAG:13 == 92
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ぎゅっ♪ 恋人繋ぎッスね！ 転校生くんの手、大きくてすっごく安心するッスよ」
		ELSEIF A == 1
			PRINTFORMW 「手ぇ繋いで歩くと、転校生くんに引っ張ってもらえるから省エネになるッスねぇ♪ えへへ」
		ELSE
			PRINTFORMW 「……指先から、転校生くんのドキドキが伝わってくるッスね。あたしも……同じッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はい、お手手繋ぐッス。迷子にならないようにするッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんの手、あったかいッスね。カイロ代わりに握っておくッスよ」
		ELSE
			PRINTFORMW 「ふあぁ……繋いだ手をぶんぶん振って歩くの、ちょっと楽しいッスね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 会話 (TFLAG:13 == 93) ---
IF TFLAG:13 == 93
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんと喋ってると、時間があっという間に過ぎちゃうッスね。もっともっとお話したいッス♪」
		ELSEIF A == 1
			PRINTFORMW 「星の話、聞いてくれるッスか？ 昔、るりと一緒に見つけた星があって……あ、転校生くんとも探したいッスね♪」
		ELSE
			PRINTFORMW 「くだらない雑談も、転校生くんと一緒なら最高のエンタメッスよ。ひゅうひゅう♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「最近、うちのサチエがコタツから出てこないんスよねぇ。完全に同類ッスよ」
		ELSEIF A == 1
			PRINTFORMW 「図書室のあの棚の裏、知る人ぞ知る昼寝の聖地なんスよ。転校生くんだけには教えてあげるッス」
		ELSE
			PRINTFORMW 「ふあぁ……よく喋ったら喉が渇いたッスね。転校生くん、ジュース買ってきてくれないッスかね？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 主導3 (TFLAG:13 == 105) ---
IF TFLAG:13 == 105
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、おねえさんの攻めはまだまだこれからッスよ♪ 転校生くん、覚悟するッス♪」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんの弱点、全部メモしてあるッスからね〜。ここ弄られたらイチコロっしょ？」
		ELSE
			PRINTFORMW 「あんまり可愛い声出すと、省エネ返上でいじめ倒しちゃうッスよ〜♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ほら、あたしのペースに巻き込んであげるッスよ。観念するッス♪」
		ELSEIF A == 1
			PRINTFORMW 「要領よく攻めるのがあたしの流儀ッス。無駄な動きは一切ナシッスよ」
		ELSE
			PRINTFORMW 「ふふん、いい反応ッスね。からかいがいがあって満足ッスよ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 主導4 (TFLAG:13 == 106) ---
IF TFLAG:13 == 106
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはっ♪ 転校生くん、もうメロメロっしょ？ あたしに全部委ねちゃえば楽になれるッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふっ、ビクビク震えちゃって……そんなに気持ちいいんスかねぇ？ もっと撫でてあげるッス♪」
		ELSE
			PRINTFORMW 「転校生くんのトロけた顔、独り占めッス！ 誰にも見せられないくらい可愛がっちゃうッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お、ギブアップッスか？ まだまだ手加減してるんスけどねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「あたしに主導権握らせたらこうなるッスよ。勉強になったっしょ？」
		ELSE
			PRINTFORMW 「ふあ……結構動いたッスね。でも、転校生くんが大人しくなったから作戦成功ッス」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 主導5 (TFLAG:13 == 107) ---
IF TFLAG:13 == 107
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ……完全にあたしの虜ッスね♪ 転校生くん、離してあげないッスよ〜♪」
		ELSEIF A == 1
			PRINTFORMW 「おねえさんからのご褒美ッス。たっぷり甘やかして、骨抜きにしてあげるッスねぇ♪」
		ELSE
			PRINTFORMW 「んちゅ……♪ あたしが主導権握るの、癖になりそうッスね。転校生くん、降参っしょ？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「これでフィニッシュッス！ ふぅ、要領よく制圧完了ッスね」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、お疲れさまッス。あたしの完全勝利ってことでいいッスね？」
		ELSE
			PRINTFORMW 「ふあぁぁ……ひと仕事終えたッス。倒れ込むように寝るッスよ、すやぁ……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 体力の成長 (TFLAG:13 == 28) ---
IF TFLAG:13 == 28
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおっ？ なんだか体力がついてきた気がするッス！ 転校生くんとお散歩できる距離が伸びたッスね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、省エネ主義のあたしがパワーアップッスよ。転校生くんと長く一緒にいられるなら、体力つくのも悪くないッスね」
		ELSE
			PRINTFORMW 「エネルギーの最大容量が増加したッス！ 転校生くん、これで夜更かしして天体観測できるッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おやぁ？ ちょっと体が軽くなった気がするッスね。望遠鏡運ぶのも楽になりそうッス」
		ELSEIF A == 1
			PRINTFORMW 「体力がつくのはいいことッス。無駄な疲労が減って、より省エネに生きられるッスからね」
		ELSE
			PRINTFORMW 「ふあぁ……体力増えても、寝る時間は減らさないッスよ？ それとこれとは別ッス！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 気力の成長 (TFLAG:13 == 29) ---
IF TFLAG:13 == 29
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「気力が湧いてきたッス！ 転校生くんがそばにいてくれると、なんだか何でもできそうな気がしてくるッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、心のバッテリーが強化されたッスね。転校生くんの笑顔が一番の充電器ッスからね♪」
		ELSE
			PRINTFORMW 「いつもサボりたいあたしだけど……転校生くんのためなら、やる気ゲージが限界突破しちゃうッスよ！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふむ……集中力が長持ちするようになった気がするッス。赤点回避の勉強が捗るッスね」
		ELSEIF A == 1
			PRINTFORMW 「メンタルの省エネ効率が上がったッス。ちょっとやそっとじゃ動じないッスよ〜」
		ELSE
			PRINTFORMW 「気力充実ッス！ ま、やる気が出たところで、まずはお昼寝するんスけどね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- エンゲージリング贈呈（指輪） (TFLAG:13 == 7) ---
IF TFLAG:13 == 7
	IF TALENT:89 || TALENT:88	; 【親愛】/【相愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……これ、指輪……ッスか？ 転校生くん……あたし、夢見てるんじゃないッスよね……？」
			PRINTFORMW 「指にはめてくれるッスか……？ ……っ、ぴったりッス……すっごく綺麗……星の光みたい……」
			PRINTFORMW 「あたし、面倒くさがりでサボってばかりだけど……転校生くんのことだけは、一生愛し続けるッスよ……！ 誓うッス！」
		ELSEIF A == 1
			PRINTFORMW 「おおうっ!? こ、これって……プロポーズってやつッスか……!?」
			PRINTFORMW 「……ふふっ、ずるいッスよ。こんな素敵な指輪渡されたら、一生転校生くんから離れられないっしょ……」
			PRINTFORMW 「喜んでお受けするッス！ あたしの隣の特等席……永遠に転校生くんに予約完了ッスからね♪」
		ELSE
			PRINTFORMW 「……あぁ……指輪がキラキラ輝いてるッス……。夜空の一番星より、ずっと眩しいッスよ……」
			PRINTFORMW 「転校生くん、あたしを選んでくれて本当にありがとッス……っ。ぎゅーってしてほしいッス……大好きッスよ……！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「指輪……ッスか!? 転校生くん、これ、本気なんスよね……？ ……すごく嬉しいッスよ」
		ELSEIF A == 1
			PRINTFORMW 「おおう……あたしなんかにこんな高価なもの……。大切に大切にするッスね！」
		ELSE
			PRINTFORMW 「ふふっ、指輪もらったからには、簡単には逃げ出せないッスね。覚悟を決めるッスよ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 妊娠可能になった瞬間 (TFLAG:13 == 31) ---
IF TFLAG:13 == 31
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん、なんだか体がぽかぽかして、不思議な感じッス……。あたし、赤ちゃんができる準備が整ったんスかね……？」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ……転校生くんの子供なら、あたし、喜んで産みたいッスよ。どんな子が生まれるか楽しみッスねぇ♪」
		ELSE
			PRINTFORMW 「体が大人になった証拠ッスかね……。転校生くん、あたしの体……優しく大切にしてほしいッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おやぁ……？ なんだか体の奥が疼くような、変な感覚があるッスね……」
		ELSEIF A == 1
			PRINTFORMW 「人体のバイオリズムってやつッスかね。無理せず大人しく過ごすッスよ」
		ELSE
			PRINTFORMW 「ふあぁ……体調の変化に敏感になると疲れちゃうッス。普段通りごろごろするッスね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- おもらし (TFLAG:13 == 49) ---
IF TFLAG:13 == 49
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んひっ!? ……や、やだぁ……っ！ トイレ行くの面倒で我慢してたら……漏らしちゃったッス……っ！」
			PRINTFORMW 「転校生くん……見ないでぇ……っ、恥ずかしすぎて消えちゃいたいッスよぉ……うぅ……っ」
		ELSEIF A == 1
			PRINTFORMW 「じょわわ……っ。あ、足元が……温かい……っ!? 嘘っしょ……あたし、お漏らししちゃったッス……!?」
			PRINTFORMW 「転校生くん、お願いだから誰にも言わないでほしいッス……！ サチエにも秘密ッスよ……っ！」
		ELSE
			PRINTFORMW 「うわぁぁん！ 転校生くんの前でお漏らしなんて、最大の失態ッス……っ！ ぎゅって隠してほしいッス……っ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおうっ!? な、なにこれ……っ、漏れちゃったッス……!? 最悪ッスよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……下着もズボンもびしょびしょッス……。着替えるのめちゃくちゃ面倒ッスよぉ……」
		ELSE
			PRINTFORMW 「……っ、何も見なかったことにしてほしいッス……。記憶消去ビームを要求するッス……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- ふたつ名取得 (TFLAG:13 == 100) ---
IF TFLAG:13 == 100
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふたつ名がついたッス！ 転校生くん、どうッスかね？ なかなかカッコいいっしょ♪」
		ELSEIF A == 1
			PRINTFORMW 「へぇ〜、あたしにそんな異名が……。転校生くんの自慢のパートナーになれるよう、頑張るッスよ♪」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんとお揃いの二つ名も欲しいッスねぇ。ひゅうひゅう♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「二つ名ッスか？ 目立つのは面倒なんスけど……ま、名誉なことッスかね」
		ELSEIF A == 1
			PRINTFORMW 「仰々しい名前がついちゃったッスねぇ。実態はただの省エネ人間なんスけど」
		ELSE
			PRINTFORMW 「ふあぁ……名前に恥じないように、これからも堂々と居眠りするッスよ〜」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 恋慕獲得（心の変化・目覚め） (TFLAG:13 == 36) ---
IF TFLAG:13 == 36
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あぁ、なんだか胸がすっごく温かいッス……。あたし、いつの間にか転校生くんのことばかり目で追ってるッスね」
		PRINTFORMW 「面倒くさがりなあたしが、誰かのために動きたいって思うなんて……。転校生くん、これって……恋ッスよね？」
	ELSEIF A == 1
		PRINTFORMW 「……転校生くん。いつもだらしないあたしの隣にいてくれて、ありがとッス」
		PRINTFORMW 「あたし、決めたッスよ。転校生くんの一番星になるッス。ずっとずっと、そばにいさせてほしいッスね♪」
	ELSE
		PRINTFORMW 「ふふっ、降参ッスよ。転校生くんに、完全にハートを撃ち抜かれちゃったッス♪」
		PRINTFORMW 「おねえさん、転校生くんに本気で惚れちゃったッスよ。責任取って、一生可愛がってほしいッスね♪」
	ENDIF
	RETURN 0
ENDIF

;--- 淫乱獲得 (TFLAG:13 == 77) ---
IF TFLAG:13 == 77
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはぁ……っ♪ 体じゅうが疼いて、じっとしてられないッス……。エッチなこと、もっともっとしたいッスよぉ……♪」
	ELSEIF A == 1
		PRINTFORMW 「省エネのあたしが……快楽のためならいくらでも動けちゃう体になっちゃったッス♪ 転校生くん、責任取って犯してほしいッスねぇ♪」
	ELSE
		PRINTFORMW 「んふふっ、頭の中がピンク色で蕩けそうッス……♪ 転校生くん、あたしをめちゃくちゃに開発してくれて、ありがとッス♪」
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（激しい） (TFLAG:13 == 1) ---
IF TFLAG:13 == 1
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……はぁ……っ！ 激しすぎるッスよぉ……転校生くん、あたしの体力ゼロになっちゃったッス……おんぶ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……汗びっしょりッス。転校生くん、シャワー浴びるついでに背中流してくれないッスかね？」
		ELSE
			PRINTFORMW 「限界突破ッス……！ でも、転校生くんと汗流すの、意外と嫌いじゃないッスよ……へへ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「息が……切れたッス……。だから運動は嫌だったんスよぉ……」
		ELSEIF A == 1
			PRINTFORMW 「バタンキューッス。もう指一本動かないッスよ、放置していかないでほしいッス……」
		ELSE
			PRINTFORMW 「ふあぁ……これ絶対、明日は筋肉痛で動けないパターンッスね……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（穏やか） (TFLAG:13 == 2) ---
IF TFLAG:13 == 2
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「これくらいの軽いストレッチなら、転校生くんと一緒にやるの気持ちいいッスね♪ ふふっ」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、体固いっしょ？ ほら、あたしが後ろから押してあげるッスよ〜♪ ぎゅーっ」
		ELSE
			PRINTFORMW 「ふあぁ、心地よい疲労感ッスね。芝生の上に転がって、ふたりで雲を眺めるッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふむ、これくらいなら省エネの範囲内ッスね。程よい運動ッス」
		ELSEIF A == 1
			PRINTFORMW 「伸びをするとポキポキ鳴るッスねぇ。体がほぐれて極楽ッスよ」
		ELSE
			PRINTFORMW 「さ、運動も終わったことだし、予定通り昼寝に突入するッス！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- サドチェック (TFLAG:13 == 211) ---
IF TFLAG:13 == 211
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、転校生くんが痛がったり恥ずかしがったりする顔……なんだかゾクゾクするッスねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「ほらほら、もっといじめてほしいっしょ？ おねえさんの小悪魔スイッチ、押しちゃったッスよ♪」
		ELSE
			PRINTFORMW 「泣きそうな転校生くんもすっごく可愛いッスよ♪ もっとイタズラしちゃおうッスかねぇ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おやぁ？ 転校生くん、ちょっといじわるされた方が喜ぶタイプッスかね？」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、ちょっとイジめてみたッスけど……癖になりそうッスね」
		ELSE
			PRINTFORMW 「あんまり調子に乗らせると、容赦なく責め立てちゃうッスよ？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- マゾチェック (TFLAG:13 == 212) ---
IF TFLAG:13 == 212
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……転校生くんに意地悪されるの、なんだかすっごく快感になってきたッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁっ……叱られたり弄られたりすると、体が熱くなっちゃうッス……もっといじめてほしいッスよぉ♪」
		ELSE
			PRINTFORMW 「転校生くんに支配されるの、最高に楽ちんで気持ちいいッス……ぜんぶ委ねちゃうッスね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「痛いのは嫌ッスけど……転校生くんに強く迫られると、ちょっとドキッとするッスね」
		ELSEIF A == 1
			PRINTFORMW 「んん……っ、強引にされるの、案外嫌いじゃないかもしれないッス……」
		ELSE
			PRINTFORMW 「おおう……あたしの中に眠るマゾ心が目覚めそうッスよ、手加減してほしいッス……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（添い寝） (TFLAG:13 == 215) ---
IF TFLAG:13 == 215
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「運動はお休みして、転校生くんとゴロゴロ添い寝ッス♪ これ以上の贅沢はないッスよ〜、ぎゅーっ♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふ、食後の添い寝こそが至高の省エネアクティビティッスね。転校生くん、あったかいッス♪」
		ELSE
			PRINTFORMW 「転校生くんの腕の中、居心地よすぎて離れられないッスよぉ……一緒にすやすやするッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「やっぱり食後は寝るに限るッス！ 転校生くんも一緒に横になるッスよ、すやぁ……」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁぁ……ふたりで寝転がってると、まるで日向ぼっこする猫の気分ッスねぇ」
		ELSE
			PRINTFORMW 「無駄なカロリー消費は避けるッス。転校生くん、クッション代わりに枕にするッスよ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（散歩） (TFLAG:13 == 216) ---
IF TFLAG:13 == 216
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「食後のお散歩ッスね♪ 転校生くんと一緒なら、ちょっとくらい歩くのも楽しいッスよ」
		ELSEIF A == 1
			PRINTFORMW 「風が気持ちいいッスねぇ〜。転校生くん、手ぇ繋いで歩くッスよ♪ えへへ」
		ELSE
			PRINTFORMW 「ふあぁ、歩いてたら眠気が覚めてきたッス。転校生くん、あの木陰でちょっと座るッスかね？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「トボトボ……歩くの疲れるッス〜。転校生くん、早くベンチ見つけてほしいッスよ」
		ELSEIF A == 1
			PRINTFORMW 「腹ごなしの散歩ッスね。カメさんペースでゆっくり進むッスよ」
		ELSE
			PRINTFORMW 「あ、中庭の花壇に蝶々がいるッスね。平和で何よりッス〜」
		ENDIF
	ENDIF
	RETURN 0
ENDIF
"""

with open('scratch/part3a_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part3a_code)
print('Part 3A saved to scratch/part3a_hotori_utf8.txt')
