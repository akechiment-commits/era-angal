# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 1 生成スクリプト

part1_code = """
;==================================================
; 1. 裏カジノ生贄口上
;==================================================
@KOJO_CASINO_SACRIFICE_K70, ARG
SELECTCASE ARG
CASE 0
	;--- 生贄に選ばれた／連行 ---
	IF TALENT:89 || TALENT:88	; 【親愛】/【相愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……うへぇ、面倒なことに巻き込まれたッスね。でも……転校生くんのためなら、あたし、耐えてみせるッス」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、心配そうな顔しないでほしいッス。あたし、要領よくやり過ごしてくるッスから……信じて待っててね」
		ELSE
			PRINTFORMW 「……大丈夫ッスよ。どんなところでも、空を見上げれば同じ星があるッスから……転校生くんのところへ、必ず戻るッス」
		ENDIF
	ELSEIF TALENT:85	; 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「生贄とか……映画の見過ぎじゃないッスかね。ま、転校生くんの役に立てるなら、一肌脱ぐッスよ」
		ELSEIF A == 1
			PRINTFORMW 「……ちょっと怖くないって言ったら嘘になるッスけど。転校生くんがあたしを見ててくれるなら、頑張れるッス」
		ELSE
			PRINTFORMW 「ふあぁ……連行されるのも足が疲れるッスね。転校生くん、あとで絶対おんぶしてほしいッスよ〜」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「へぇ……裏カジノの生贄ッスか。たくさんの人にジロジロ見られて……なんだか体が疼いてきちゃうッスね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、どんなエッチな見世物にされるんスかねぇ。面倒なのは嫌ッスけど、気持ちいいことなら大歓迎ッスよ♪」
		ELSE
			PRINTFORMW 「あはっ、檻に入れられて運ばれるの、なんだか興奮するッス……♪ あたしをどんなふうにオモチャにするんスか？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……うわ、なにこれ。めちゃくちゃ面倒なことに巻き込まれた気がするッス……帰って寝たいッスよ」
		ELSEIF A == 1
			PRINTFORMW 「生贄って……冗談キツいッスね。あたしみたいな省エネ人間、見世物にしても面白くないッスよ？」
		ELSE
			PRINTFORMW 「ひっぱらないでほしいッス……歩くの疲れるんスから。まったく、とんだ災難ッスね……」
		ENDIF
	ENDIF

CASE 1
	;--- ステージ1: 衣装剥奪ランウェイ（服を剥ぐ／ハサミで切る／下着晒し） ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んひっ!? ……服、ハサミで切られちゃってるッス……っ。転校生くん以外に見せるなんて、すっごく嫌なのに……っ」
		ELSEIF A == 1
			PRINTFORMW 「や、破かないで……っ。これ、転校生くんが褒めてくれた服なんスよ……っ、やめて……っ」
		ELSE
			PRINTFORMW 「下着姿で歩かされるなんて……っ。転校生くん……あたし、恥ずかしくて消えちゃいたいッス……っ」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおうっ!? ちょ、服ビリビリにするのやめてほしいッス！ 布地の無駄遣いッスよ……っ」
		ELSEIF A == 1
			PRINTFORMW 「ひゃうっ……風がスースーして寒いッス……。転校生くん、あんなところで見てるなんて……恥ずかしすぎるッスよぉ……」
		ELSE
			PRINTFORMW 「……っ、下着まで丸見えッスかね……。転校生くん、あんまりジロジロ見ないでほしいッス……顔から火が出そうッス」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁん♪ 服を切られるたびに、冷たい刃先と視線が肌に刺さって……すっごくゾクゾクしちゃうッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「んふっ……下着姿でライトを浴びるの、なんだか開放感あって癖になりそうッスねぇ……♪ もっと見たいッスか？」
		ELSE
			PRINTFORMW 「布切れ一枚になっちゃったッス♪ 観客の人たち、すごい息荒くしてあたしの体を見てるッスよ……たまんないッスね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおうっ!? な、何するんスか！ 服を切るとか、完全に器物損壊ッスよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ひゃっ……！ ちょ、引っ張らないで……っ。下着が見えちゃうッス……っ、やめてほしいッス！」
		ELSE
			PRINTFORMW 「……っ、こんな大勢の前で脱がされるなんて、悪趣味にも程があるッス……最悪ッスよ……」
		ENDIF
	ENDIF

CASE 2
	;--- ステージ2: 緊縛拘束＋愛撫見せもの（ベルト大の字／吊るし／枷＋電流） ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……ベルトで大の字に縛られて……動けないッス……っ。転校生くん、助けて……っ、変なところ触られてるッス……っ」
		ELSEIF A == 1
			PRINTFORMW 「んひぃっ!? で、電流……っ、ビリビリきて頭が真っ白になるッス……っ！ 転校生くん……っ、転校生くん……っ！」
		ELSE
			PRINTFORMW 「吊るされて……みんなに指を突っ込まれて……っ。あたしのこんな姿、見ないでほしいッス……転校生くん……っ」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあぁっ……！ 縛られてるから、身を捩ることもできないッス……っ！ 転校生くん、見ちゃダメッスよぉ……っ」
		ELSEIF A == 1
			PRINTFORMW 「ひわっ!? な、感電……っ!? 痺れて……体が勝手にビクビク跳ねちゃうッス……っ、やめてぇ……っ」
		ELSE
			PRINTFORMW 「ふあぁっ……っ、そんな敏感なとこ、代わる代わる弄られたら……っ。声、我慢できないッスよ……っ」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んんっ……♪ 吊るされたまま弄られるの、すっごく効くッス……っ！ あたしの体、勝手にビクついてるッスよぉ♪」
		ELSEIF A == 1
			PRINTFORMW 「あひゃぁっ♪ 電流で胸の先がビリビリして……っ、すっごい快感ッス……っ！ もっと、もっと痺れさせてぇ♪」
		ELSE
			PRINTFORMW 「拘束されて逃げられないの……たまんないッスねぇ♪ ほら、あたしのいやらしい喘ぎ声、たっぷり聞いてほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「痛っ……！ こんなガチガチに縛られたら、息するのも苦しいッスよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んぎゃっ!? な、何これ、ビリビリする……っ！ 電流とか拷問ッスか!? 勘弁してほしいッス……っ！」
		ELSE
			PRINTFORMW 「……っ、あちこちベタベタ触らないでほしいッス……っ。鳥肌立って、吐きそうッスよ……っ」
		ENDIF
	ENDIF

CASE 3
	;--- ステージ3: 公開開帳・強制自慰オークション（ガラス床・入札連動バイブ） ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ガラスの床の下から、みんなが見上げてるッス……っ。転校生くん……あたし、機械でおかしくされちゃうッス……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んひぃっ！ 入札のランプがつくたびに、バイブが激しくなって……っ！ やだ、転校生くんの前で、イッちゃう……っ！」
		ELSE
			PRINTFORMW 「自分で広げろだなんて……っ。転校生くん、お願い……っ、見ないで……あたしの奥、丸見えになっちゃうッス……っ」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃうんっ!? ガラス越しに股の間を覗かれるなんて……っ！ 転校生くん、助けてぇ……っ、恥ずかしすぎて死んじゃうッス！」
		ELSEIF A == 1
			PRINTFORMW 「んあぁぁっ！ な、何このバイブ、暴れすぎッス……っ！ 入札しないで……っ、あたしを競り落とさないでほしいッス……っ！」
		ELSE
			PRINTFORMW 「ふあぁっ……強制的にオモチャでイかされるなんて……っ！ 転校生くん、あたし……もうダメッス……っ、んひぃっ！」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁっ♪ ガラス床に蜜がべったり張り付いて……みんなに見せつけるの、すっごく気持ちいいッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「もっと入札してぇ♪ お金が吊り上がるほど、オモチャが奥深くまでガガガって震えて……っ、イクぅ、イっちゃうッス♪」
		ELSE
			PRINTFORMW 「ほらほら、あたしの奥のヒクヒクしてるとこ、よく見えるっしょ？ 欲しいなら、どんどん値をつけてほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「下から丸見えとか……悪夢ッスよ……っ。お願いだから、もう見ないでほしいッス……っ」
		ELSEIF A == 1
			PRINTFORMW 「んぐぅっ……！ オモチャ勝手に突っ込まれて……っ、う、動けないッス……っ！」
		ELSE
			PRINTFORMW 「……っ、入札額が上がるたびに……ひどい目に遭わされるなんて……冗談じゃないッスよ……っ」
		ENDIF
	ENDIF

CASE 4
	;--- ステージ4: VIP乱交フィナーレ（全穴・心身損壊） ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「いやぁっ……！ ぜんぶの穴、知らない人たちに……っ！ 転校生くん……っ、転校生くん……あたしを壊さないでぇ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「あぐっ……っ、口も、前も、後ろも……っ！ 転校生くんの顔が、見えない……っ、息が……できないッス……っ！」
		ELSE
			PRINTFORMW 「……っ、ん、ふ……っ。転校生くん……ごめんね……あたし、もう……汚れちゃったッス……っ」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひぎぃっ……!? 代わる代わる入ってきて……っ、頭の中がぐちゃぐちゃになるッス……っ！ 転校生くん……っ！」
		ELSEIF A == 1
			PRINTFORMW 「あはっ……っ、もう、誰が何してるのかもわからないッス……っ。転校生くん……あたし、どうなっちゃうの……っ」
		ELSE
			PRINTFORMW 「んぶっ……っ、奥まで突かれて……お腹が破けそうッス……っ！ 助けて……転校生くん……っ！」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あひゃぁぁっ♪ ぜんぶの穴を男の人たちで埋め尽くされて……っ、最高の極楽ッス……っ！ もっと犯してぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「んほぉぉっ♪ 同時に貫かれるの、すごすぎるッス……っ！ あたしを肉便器にして、いっぱい射精してほしいッス♪」
		ELSE
			PRINTFORMW 「あはっ、あははっ♪ 体じゅうドロドロのザーメンまみれッス……♪ 極上の快楽で、頭が蕩けちゃうッスよぉ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ぎぃっ……！ やめて……っ、何人入ってくるんスか……っ！ 裂けちゃうッス……っ！」
		ELSEIF A == 1
			PRINTFORMW 「うぐぅ……っ、お腹が……苦しい……っ。もう……許してほしいッス……っ」
		ELSE
			PRINTFORMW 「……っ、ん……っ。こんなの……人間にすることじゃないッスよ……っ」
		ENDIF
	ENDIF

CASE 5
	;--- ステージ5: 最終儀式／壊れた後の繰り返し執行 ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あぅ……てんこーせー、くん……？ あたし……まだ、生きてるッスかね……？」
		ELSEIF A == 1
			PRINTFORMW 「……うふふ……ほしぞら、きれいッスねぇ……転校生くん、どこ……？ あたしの手、にぎってほしいッス……」
		ELSE
			PRINTFORMW 「……んぁ……もう、からだ……うごかないッス……。でも……こころは……転校生くんのものッスよ……」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ふあ……頭がぼーっとして……何も考えられないッス……。転校生くん……帰りたいッスよぉ……」
		ELSEIF A == 1
			PRINTFORMW 「……んひ……もう、好きにしていいッスよ……。あたし……省エネモードのまま、起き上がれないッス……」
		ELSE
			PRINTFORMW 「……あは……転校生くんの声が……遠くで聞こえる気がするッス……幻聴ッスかね……」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あへぇ♪ まだ……まだヤれるッスよぉ……。もっとあたしの穴、ぐちゃぐちゃにかき混ぜてほしいッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「うふふっ……体ぜんぶがオモチャになっちゃったッス……♪ 何度イカされても、快感が止まらないッスよぉ……♪」
		ELSE
			PRINTFORMW 「んひぃっ♪ 壊れても壊れても気持ちいいッス……♪ ずっとこのステージで……犯され続けてたいッスねぇ……♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あ……う……もう……勘弁して……ほしいッス……」
		ELSEIF A == 1
			PRINTFORMW 「……ピクリとも……動けないッス……。息するのも……だるい……ッス……」
		ELSE
			PRINTFORMW 「……うぅ……誰か……たすけて……サチエ……母さん……」
		ENDIF
	ENDIF

CASE 6
	;--- ステージ6: 廃棄処分ステージへ運ばれる ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ゴミみたいに運ばれてるッスね……。でも、転校生くんが生きてるなら……あたし、それだけでいいッス……」
		ELSEIF A == 1
			PRINTFORMW 「……転校生くん……どこにいるんスか……？ 置いていかないで……あたしを……見つけてほしいッス……」
		ELSE
			PRINTFORMW 「……暗いところ、行くッスか……。星も見えないなんて……寂しいッスね……転校生くん……」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……廃棄処分ッスか……。省エネが行き届いて……本当にスクラップになっちゃったッスね……」
		ELSEIF A == 1
			PRINTFORMW 「……転校生くん……あたしのこと、探してくれたりするんスかね……。会いたいッスよぉ……」
		ELSE
			PRINTFORMW 「……ふあぁ……揺られてると……眠くなってきたッス……。このまま寝かせて……ほしいッスね……」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……あはっ、ボロボロに使い潰されちゃったッス♪ 廃棄先でも……男の人、いっぱいいるんスかねぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んふぅ……まだ下腹部がヒクついてるッス……。次の場所でも……もっと酷く犯してほしいッスね……♪」
		ELSE
			PRINTFORMW 「捨てられるのも……なんだか背徳的でゾクゾクするッスよぉ……♪ あたし、どこへ連れて行かれるんスか？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……もう……どうにでも……好きにすればいいッス……」
		ELSEIF A == 1
			PRINTFORMW 「……運ばれるのも……揺れて……気持ち悪いッス……」
		ELSE
			PRINTFORMW 「……あたしの人生……こんなところで……終わりッスかね……」
		ENDIF
	ENDIF

CASE 7
	;--- ステージ7: 精算・帰還 ---
	IF TALENT:89 || TALENT:88
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……転校生くん！ よかった……無事に戻ってこれたッス……！ ぎゅって、ぎゅってしてほしいッス……！」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……転校生くんの顔見たら、急に涙が出てきたッス……。もう絶対、離れないでほしいッスよぉ……」
		ELSE
			PRINTFORMW 「ふあぁ……生きて星空を見上げられるって、最高ッスね。転校生くん、あたしをおんぶして部屋まで運んでほしいッス♪」
		ENDIF
	ELSEIF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ただいまッス、転校生くん……。生きて帰れて本当によかったッスよ。めちゃくちゃ疲れたッス……」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、出迎えありがとッス。……膝枕してくれないッスかね？ 転校生くんの匂い嗅ぎながら寝たいッス」
		ELSE
			PRINTFORMW 「ふぅ……とんでもないバイトだったッスね。転校生くん、あとでたっぷり甘えさせてくれないと割に合わないッスよ？」
		ENDIF
	ELSEIF TALENT:76 || TALENT:70 || TALENT:80
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んふふっ、帰ってきたッスよ♪ すごい体験だったッスねぇ……転校生くん、あたしの体、まだ火照ってるッスよ？」
		ELSEIF A == 1
			PRINTFORMW 「ただいまッス〜♪ あんなに大勢に犯されたのに、転校生くんの顔見たらまた疼いてきちゃったッス……続き、するッスか？」
		ELSE
			PRINTFORMW 「あははっ、たっぷり精算されてきたッス♪ でも、あたしの一番のお気に入りは転校生くんッスからね……構ってほしいッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ふあぁぁぁ。やっと解放されたッス……。もう一歩も歩けないッスよ、即座に寝るッス」
		ELSEIF A == 1
			PRINTFORMW 「……帰ってこれたッスね。二度とあんな面倒で恐ろしい場所には行きたくないッスよ、まったく……」
		ELSE
			PRINTFORMW 「……疲労困憊ッス。一週間くらい図書室のソファで冬眠する許可を要求するッス……」
		ENDIF
	ENDIF
ENDSELECT
RETURN 1


;==================================================
; 2. 気絶・療養口上
;==================================================
@KOJO_FAINT_K70, ARG
; 嫌悪時は口上を出さない二重ガード
SIF CFLAG:2 <= -100
	RETURN 0
SELECTCASE ARG

CASE 0
	;--- 体力・気力限界・失神 ---
	IF TALENT:85	; 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん……ごめん、あたし……もう……限界……ッス……」
		ELSEIF A == 1
			PRINTFORMW 「ふあ……視界が、真っ暗に……転校生くん、あとは……頼む……ッス……」
		ELSE
			PRINTFORMW 「省エネモード……強制シャットダウン……ッス……転校生、くん……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、もう……無理……ッス……」
		ELSEIF A == 1
			PRINTFORMW 「だめ……立ってられない……ッス……」
		ELSE
			PRINTFORMW 「ふあぁ……充電……切れた……ッス……」
		ENDIF
	ENDIF

CASE 1
	;--- 精神的ショック・恐怖気絶 ---
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ!? な、なに、これ……っ。転校生くん……たすけ……っ」
		ELSEIF A == 1
			PRINTFORMW 「息が……できないッス……っ。転校生、くん……こわい……っ」
		ELSE
			PRINTFORMW 「……っ、頭が……割れそうッス……っ、転校生……くん……っ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、ひっ……!? な、なに……っ」
		ELSEIF A == 1
			PRINTFORMW 「いや……っ、もう……やめて……っ」
		ELSE
			PRINTFORMW 「……っ、あ……目の前が……真っ暗……っ」
		ENDIF
	ENDIF

CASE 2
	;--- 絶頂・過剰快感による失神 ---
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んひぃっ……！ イキすぎて……あたま、蕩けちゃうッス……っ、転校生、くん……っ！」
		ELSEIF A == 1
			PRINTFORMW 「あはぁっ……！ もう、感じすぎて……息が……っ、ん、あぁぁっ……！」
		ELSE
			PRINTFORMW 「きもちよすぎて……しんじゃうッス……っ！ 転校生くん……っ、ふあぁぁ……っ！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んあぁぁっ……！ だめ……もう……イキ壊れちゃう……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ひゃうんっ……！ あたま……まっしろ……っ、ふあ……っ！」
		ELSE
			PRINTFORMW 「んぎぃっ……！ 強すぎる……ッス……っ、もう……っ！」
		ENDIF
	ENDIF

CASE 3
	;--- 激しい苦痛・消耗による気絶 ---
	IF TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ぐっ……痛……っ！ 転校生くん……っ、あたし……もう……っ」
		ELSEIF A == 1
			PRINTFORMW 「息が……つらいッス……っ。転校生、くん……ごめん……ね……」
		ELSE
			PRINTFORMW 「……っ、からだが……ちぎれそう……ッス……っ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「痛っ……！ う……うぅ……っ」
		ELSEIF A == 1
			PRINTFORMW 「……っ、もう……かんべん……して……っ」
		ELSE
			PRINTFORMW 「ぐぅ……っ、息が……止まりそう……ッス……」
		ENDIF
	ENDIF

CASE 4
	;--- 療養室へ運ばれる ---
	IF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん……おんぶして運んでくれてるんスね……ありがとッス……すやぁ……」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……転校生くんの背中、あったかいッスね……このまま保健室までよろしくッス……」
		ELSE
			PRINTFORMW 「心配かけちゃってごめんッス……。転校生くんが付き添ってくれるなら、すぐ治るッスよ……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……運んでもらってすまないッス……。足がまるで動かないッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「ふあ……ベッド……早く横になりたいッス……」
		ELSE
			PRINTFORMW 「情けないッスね……。ちょっと休ませてもらうッスよ……」
		ENDIF
	ENDIF

CASE 5
	;--- 療養中 ---
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んみゅ……転校生くん、ずっと手ぇ握っててくれたんスか……？ 嬉しいッス……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……よく寝たッス。転校生くんの顔見たら、だいぶ元気出てきたッスよ」
		ELSE
			PRINTFORMW 「転校生くん、お見舞いありがとッス。……もうちょっとだけ、隣で頭撫でててくれないッスかね？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあ……天井が見慣れないッスね。まだ体が重いッスよ……」
		ELSEIF A == 1
			PRINTFORMW 「すぅ、すぅ……むにゃ、サチエ……そこ乗ったら重いッス……むにゃ……」
		ELSE
			PRINTFORMW 「ん〜……まだ微熱があるッスかね。もう一眠りするッスよ……」
		ENDIF
	ENDIF

CASE 6
	;--- 療養室からの復帰（完全回復） ---
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、お待たせッス！ 完全復活ッスよ〜♪ 心配かけて悪かったッスね、ぎゅーっ♪」
		ELSEIF A == 1
			PRINTFORMW 「充電完了ッス！ 転校生くんの看病のおかげで、エネルギー満タンッスよ。さ、一緒に帰るッス♪」
		ELSE
			PRINTFORMW 「ただいまッス、転校生くん！ やっぱり転校生くんの隣が一番落ち着くッスね。またよろしくッス♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁぁ、生き返ったッス！ たっぷり寝たから体力全快ッスよ。さて、だらだらするッスかね」
		ELSEIF A == 1
			PRINTFORMW 「お待たせッス。すっかり元気になったッスよ。心配してくれてありがとッスね」
		ELSE
			PRINTFORMW 「復活ッス！ いやぁ、療養室のベッドも捨てがたかったッスけど、やっぱりいつものソファが一番ッスね」
		ENDIF
	ENDIF
ENDSELECT
RETURN 1


;==================================================
; 3. 部活口上 (天文部)
;==================================================
@KOJO_CLUB_K70
IF TALENT:89 || TALENT:88	; 【親愛】/【相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くん、屋上に天体望遠鏡運ぶの手伝ってほしいッス♪ 終わったら……ふたりっきりで星を見上げるッスよ」
	ELSEIF A == 1
		PRINTFORMW 「天文部の活動、サボってないッスよ？ 転校生くんと一緒に星座を探すのが、あたしの一番の観測任務ッスからね♪」
	ELSE
		PRINTFORMW 「ほら、望遠鏡覗いてみるッス。あの青白い星……綺麗っしょ？ あたしにとっては、転校生くんの隣が一番の特等席ッスよ」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふあぁ……部活の時間ッスね。転校生くんが来てくれるなら、あたし、ちょっとくらい真面目に天体観測するッスよ？」
	ELSEIF A == 1
		PRINTFORMW 「望遠鏡のセッティング、手際よく終わらせちゃいましょう。浮いた時間は……転校生くんとお喋りするッス♪」
	ELSE
		PRINTFORMW 「星を見るのって、準備が面倒なんスけど……転校生くんと一緒なら、不思議と苦にならないんスよねぇ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ういッス、天文部の活動ッスね。あたしは副部長として……部室のソファの寝心地を観測するッスよ、すやぁ」
	ELSEIF A == 1
		PRINTFORMW 「望遠鏡運ぶの、めちゃくちゃ重いんスよね……。転校生くん、ちょっと手伝ってくれないッスかね？」
	ELSE
		PRINTFORMW 「今日は曇ってるから星は見えないッスね！ よし、堂々とサボってごろごろするッス〜♪」
	ENDIF
ENDIF
RETURN 1


;==================================================
; 4. パッシブモード口上（受動調教）
;==================================================
@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K70, ARG, ARG:1
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んふふっ、転校生くんに全部お任せするッス♪ あたしはされるがまま、極楽極楽ッスねぇ……♪」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんの手、あったかくて気持ちいいッス……。もっと好きにしていいッスよ♪」
	ELSE
		PRINTFORMW 「ふあぁ……脱力しちゃうッスね。転校生くんになら、どこ触られても安心ッスよ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お好きにどうぞッス。あたしは省エネモードでじっとしてるッスよ……」
	ELSEIF A == 1
		PRINTFORMW 「ん〜……優しくしてくれるなら、文句は言わないッスよ」
	ELSE
		PRINTFORMW 「されるがままって、動かなくていいから楽でいいッスねぇ」
	ENDIF
ENDIF
RETURN 1

@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K70, ARG, ARG:1
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んひっ……！ 転校生くん、急にそこ弄るのは反則ッスよ……っ、声が出ちゃうッス……♪」
	ELSEIF A == 1
		PRINTFORMW 「あぁん……っ、転校生くんの攻め方、どんどん上手になってるッスね……たまんないッス……♪」
	ELSE
		PRINTFORMW 「ふあぁっ……♪ 体がとろけちゃいそうッス……転校生くん、もっと……っ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おおうっ!? そこ、ちょっとくすぐったいッスよ……」
	ELSEIF A == 1
		PRINTFORMW 「んん……っ、あんまり変な声出させないでほしいッス……」
	ELSE
		PRINTFORMW 「ふあ……なんだか体がぽかぽかしてきたッスね……」
	ENDIF
ENDIF
RETURN 1

@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K70, ARG, ARG:1
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K70, ARG, ARG:1
RETURN 0


;==================================================
; 5. リバースモード口上（主導権・能動調教）
;==================================================
@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K70, ARG, ARG:1
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふっ、たまにはあたしがリードするッスよ♪ 転校生くん、おねえさんに身を委ねてみるッス♪」
	ELSEIF A == 1
		PRINTFORMW 「ほらほら、転校生くんの可愛いとこ、あたしがたっぷり可愛がってあげるッスねぇ♪」
	ELSE
		PRINTFORMW 「省エネのあたしがわざわざ動いてあげるんスから、感謝するッスよ？ ひゅうひゅう♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あたしから攻めるんスか？ 働くの面倒ッスけど……ま、適当に手加減してあげるッスよ」
	ELSEIF A == 1
		PRINTFORMW 「ほら、じっとしてるッス。暴れたら余計に体力使っちゃうっしょ？」
	ELSE
		PRINTFORMW 「ふふん、どんな反応するか見てみるッスかね。ちょっとくすぐっちゃうッスよ♪」
	ENDIF
ENDIF
RETURN 1

@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K70, ARG, ARG:1
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはっ、転校生くん、すっごくいい顔してるッス♪ 気持ちいいんスか？ もっとイジめちゃうッスよ〜♪」
	ELSEIF A == 1
		PRINTFORMW 「んふふっ、ビクビク跳ねちゃって可愛いッスねぇ。おねえさんのこと、好きにしていいって言ったっしょ？」
	ELSE
		PRINTFORMW 「転校生くんがトロけた顔見せてくれるなら、ちょっとくらい動くのも悪くないッスね♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お、いい声出たッスね。要領よく気持ちいいところ見つけられたッスかね？」
	ELSEIF A == 1
		PRINTFORMW 「そんなに感じてくれるなら、手抜きせずに続けてあげるッスよ♪」
	ELSE
		PRINTFORMW 「ふふっ、転校生くんって意外と初心ッスねぇ。からかいがいがあるッスよ」
	ENDIF
ENDIF
RETURN 1

@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K70, ARG, ARG:1
RETURN 0

@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K70, ARG, ARG:1
RETURN 0


;==================================================
; 6. 待機中つぶやき
;==================================================
@KOJO_TAIKI_K70
A = RAND:3
IF A == 0
	PRINTFORMW 「ふあぁぁ……図書室のソファ、今日も最高の寝心地ッス……すやぁ……」
ELSEIF A == 1
	PRINTFORMW 「うちのサチエ、今頃コタツで丸くなってるんスかねぇ……あたしも猫になりたいッス……」
ELSE
	PRINTFORMW 「昼寝するのにもエネルギーがいるッスからね……転校生くん、あったかいお茶淹れてほしいッス〜」
ENDIF
RETURN 1


;==================================================
; 7. 押し倒し口上（女の子側から主人公を押し倒す視点！）
;==================================================
@KOJO_PUSH_OVER_70
IF TFLAG:48 == 1	; ムード・エフェクト
	IF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……転校生くん。なんだかすっごく、いい雰囲気ッスね……♪」
			PRINTFORMW 「ふふっ、ごろごろするついでに……転校生くんに乗っかっちゃうッス♪」
			PRINTFORMW 「動かないでほしいッスよ？ たまにはあたしから……全部奪っちゃうッスからね♪」
		ELSEIF A == 1
			PRINTFORMW 「えいっ、と♪ ……捕獲完了ッス！ 転校生くん、床に押し倒しちゃったッスよ」
			PRINTFORMW 「ふあぁ、転校生くんの体の上って、クッションより落ち着くッスねぇ……」
			PRINTFORMW 「このまま離さないッスよ？ おねえさんに……たっぷり甘えてほしいッス♪」
		ELSE
			PRINTFORMW 「……ねぇ、転校生くん。あたしの目、じっと見てほしいッス」
			PRINTFORMW 「いつもサボってばかりのあたしだけど……転校生くんのことだけは、本気ッスから」
			PRINTFORMW 「覚悟するッスよ〜♪ 今夜は省エネ返上で……転校生くんを寝かせないッス！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「とうっ！ ……ふふっ、転校生くん押し倒しちゃったッス♪」
			PRINTFORMW 「床が固いから、転校生くんをクッション代わりにするッスよ。動いちゃダメッスからね？」
		ELSEIF A == 1
			PRINTFORMW 「おっとっと……あはは、勢いあまって乗っかっちゃったッス！」
			PRINTFORMW 「……でも、たまにはこういうのも悪くないッスね。ちょっとイタズラしちゃうッスよ♪」
		ELSE
			PRINTFORMW 「転校生くん、無防備すぎッスよ〜。ほら、あたしの下敷きになって観念するッス♪」
		ENDIF
	ENDIF
ELSE
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、ちょっとこっち来てほしいッス……えいっ♪」
			PRINTFORMW 「ふふ、押し倒し大成功ッス！ 転校生くんの温もり、全部独り占めするッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「ごろごろ〜、からの……ドスンッス♪」
			PRINTFORMW 「あはっ、転校生くんの上に乗ると極楽ッスねぇ……このままエッチなことしちゃうッスか？」
		ELSE
			PRINTFORMW 「……もう我慢できないッスよ。転校生くん、あたしに押し倒される覚悟はできたッスかね？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えいっ♪ 転校生くんゲットッス！ 人間ベッドの完成ッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、押し倒してみたッスけど……転校生くん、案外抵抗しないッスね？ 調子に乗っちゃうッスよ♪」
		ELSE
			PRINTFORMW 「おねえさんに押し倒されてドキドキしたっしょ？ ほら、からかってあげるッスよ♪」
		ENDIF
	ENDIF
ENDIF
RETURN 1


;==================================================
; 8. イベント終了後
;==================================================
@KOJO_EVENT_COM_70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふあぁぁ……すっごく気持ちよかったッス……。転校生くん、このまま一緒に昼寝するッスよ……すやぁ」
	ELSEIF A == 1
		PRINTFORMW 「んふふっ、転校生くんとスキンシップすると、HPもMPも全回復ッスねぇ♪ ぎゅーってしてほしいッス」
	ELSE
		PRINTFORMW 「お疲れさまッス、転校生くん。……あたしの髪、優しく梳いてくれないッスかね？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふぅ……ひと仕事終えたッスね。あたしはもう一歩も動かないッスよ、省エネ開始ッス」
	ELSEIF A == 1
		PRINTFORMW 「お疲れッス。転校生くんもよく休むッスよ〜」
	ELSE
		PRINTFORMW 「ふあ……体がぽかぽかして、猛烈に眠くなってきたッス……」
	ENDIF
ENDIF
RETURN 1

@KOJO_TRAIN_MESSAGE_K70
RETURN 0

@COUNTER_KOJO_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おやぁ？ 転校生くんから仕掛けてくるなんて、珍しいッスねぇ♪ いいッスよ、お相手するッス♪」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、積極的な転校生くんも大好物ッスよ。ほら、もっとこっちにおいでッス♪」
	ELSE
		PRINTFORMW 「んひっ♪ 不意打ちはズルいッスよ……でも、すっごく嬉しいッス♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おおうっ!? 急になにするんスか、びっくりしたッスよ」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、あたしにちょっかい出すなんて、いい度胸ッスねぇ♪」
	ELSE
		PRINTFORMW 「ん〜？ なにかご用ッスかね、転校生くん」
	ENDIF
ENDIF
RETURN 1

@LOOK_VIDEO_KOJO_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うへぇ……撮られたビデオをふたりで鑑賞会とか、どんな羞恥プレイッスか……顔から火が出るッスよぉ……」
	ELSEIF A == 1
		PRINTFORMW 「んひっ!? あ、あたし、こんなにだらしない顔してイッてたんスか……!? 転校生くん、消去してぇ……っ」
	ELSE
		PRINTFORMW 「……もうっ、転校生くんが嬉しそうに見てるから、怒るに怒れないッスよ……。ぎゅってして隠してほしいッス」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おおう……自分で自分のエッチな姿見るの、めちゃくちゃ気まずいッスね……」
	ELSEIF A == 1
		PRINTFORMW 「これ、絶対に外部流出させないでほしいッスよ？ 猫のサチエにも見せられないッス……」
	ELSE
		PRINTFORMW 「ふあぁ……画面見つめるのも目が疲れるッス。早送りでいいんじゃないッスかね？」
	ENDIF
ENDIF
RETURN 1


;==================================================
; 9. 昼食・昼食後の運動
;==================================================
@KOJO_LUNCH_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くん、お昼ご飯ッス！ 購買で焼きそばパン買ってきたッスよ、半分こするッス♪」
	ELSEIF A == 1
		PRINTFORMW 「はい、転校生くんのぶんのお弁当ッス。手抜きで冷凍食品多めッスけど……愛情はたっぷり詰めたッスよ♪」
	ELSE
		PRINTFORMW 「ふあぁ、お腹いっぱいになったら眠くなってきたッス……。転校生くんの膝を枕にしていいッスかね？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お昼ッスね。購買のパン争奪戦は面倒だから、昨日の残りのパン持ってきたッスよ」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん、お弁当美味しそうッスねぇ……。一口くれたら、あたしのたまご焼きあげるッスよ？」
	ELSE
		PRINTFORMW 「もぐもぐ……やっぱりご飯食べるときが一番幸せッスねぇ。省エネのエネルギー補給ッス」
	ENDIF
ENDIF
RETURN 1

@KOJO_LUNCH_EXERCISE_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「食後の運動とか……一番面倒なやつッスよぉ……。転校生くん、おんぶでグラウンド一周してほしいッス♪」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……転校生くんと一緒じゃなきゃ絶対やらないッスよ。ストレッチだけで勘弁してほしいッス〜」
	ELSE
		PRINTFORMW 「ふあぁ、ちょっと動いただけで汗かいちゃったッス。転校生くん、タオルで拭いてくれないッスかね？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「食後に運動したら盲腸になるって迷信、あたしは信じるッスよ！ だから寝るッス！」
	ELSEIF A == 1
		PRINTFORMW 「走るのとか無理ッス……。歩くだけで精一杯ッスよ、はふぅ……」
	ELSE
		PRINTFORMW 「省エネのあたしに運動を強要するとは、とんだ鬼教官ッスね……」
	ENDIF
ENDIF
RETURN 1


;==================================================
; 10. デート・衣装披露
;==================================================
@DATE_DATE_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くんとデートッスね♪ 人混みは面倒ッスから、プラネタリウムか静かな公園でごろごろしたいッス！」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、今日のためにちょっとだけお洒落してきたッスよ。転校生くん、似合ってるッスかね？」
	ELSE
		PRINTFORMW 「手ぇ繋いで歩くッスよ♪ 転校生くんに引っ張ってもらえば、歩くエネルギーが半分で済むッスからね〜♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お出かけッスか？ 遠出は疲れるから近場で済ませたいッスよ……」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん、荷物持ってくれるッスか？ さすが気が利くッスね、助かるッス！」
	ELSE
		PRINTFORMW 「疲れたらすぐ喫茶店入って休憩するッスよ。それがデートの基本ッス！」
	ENDIF
ENDIF
RETURN 1

@COSTUME_SHOW_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「じゃーん、着替えてみたッスよ♪ 転校生くん、どうッスかね？ 似合ってるッスか？」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、転校生くん好みの服選んでみたッス。ジロジロ見られると照れるッスねぇ……♪」
	ELSE
		PRINTFORMW 「着替えるのって結構面倒なんスけど……転校生くんが喜んでくれるなら大満足ッスよ♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「こんな感じッスかね？ 動きやすくて着崩れないのが一番ッスよ」
	ELSEIF A == 1
		PRINTFORMW 「どうッスか？ 奇抜すぎないッスかね……まあ、転校生くんが満足ならいいッスけど」
	ELSE
		PRINTFORMW 「ふあぁ、脱ぎ着するだけで体力使ったッスよ。早く座りたいッス」
	ENDIF
ENDIF
RETURN 1

@COSTUME_PLAY_SHOW_K70
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「おおう……こんなコスプレさせられるとは……っ。転校生くん、あたし、変じゃないッスかね……？」
	ELSEIF A == 1
		PRINTFORMW 「んふふっ、猫耳と尻尾つけてみたッスよ♪ 『にゃーん、ご主人様、省エネ猫ちゃんッス』……なーんてね♪」
	ELSE
		PRINTFORMW 「露出度高すぎてスースーするッスよぉ……。転校生くん、あんまり興奮しないでほしいッス……照れるッス」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うへぇ……とんでもない格好させられたッスね。誰にも見られたくないッスよ……」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんって、こういう趣味あったんスねぇ……。ほほう、覚えておくッス♪」
	ELSE
		PRINTFORMW 「寒くて風邪引きそうッスよ……早くいつものジャージに戻りたいッス」
	ENDIF
ENDIF
RETURN 1

@KOJO_TEQUIP_ABLE_K70
RETURN 0

@KOJO_MESSAGE_COM_MASTER_70
RETURN 0

@KOJO_MESSAGE_COM_ASSI_70
RETURN 0
"""

with open('scratch/part1_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part1_code)
print('Part 1 saved to scratch/part1_hotori_utf8.txt')
