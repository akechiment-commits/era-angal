# -*- coding: utf-8 -*-
import sys, re

group_a_text = '''@KOJO_FAINT_K68, ARG
SIF CFLAG:2 <= -100
	RETURN 0
; （共通）: 意識のある場面のみ対象（気絶中の台詞は仕様上出ない）。目覚め時は「気付き過程」を丁寧に。
SELECTCASE ARG

CASE 0
;--- 気絶の瞬間（エネミー・倒れる直前） ---
; ★ 状況: 体力が尽き、意識を失う直前の一言。短く、息切れするように。
; 恋慕: 倒れる直前の一言。相手の名前を呼ぶ、謝る、縋りつく形。短く。
IF TALENT:85	; 【恋慕（相手の名前を呼ぶ）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生……ごめん、あたし……視界が……真っ白に……」
	ELSEIF A == 1
		PRINTFORMW 「あんたの顔、ぼやけて……っ……倒れるなんて、不覚……よ……」
	ELSE
		PRINTFORMW 「……あ……手……離さないで……転校生……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「嘘でしょ……こんな……ところで……意識が……っ……」
	ELSEIF A == 1
		PRINTFORMW 「くっ……立ってられない……っ……あんた、笑い者に……しないでよ……」
	ELSE
		PRINTFORMW 「……っ、目の前が……真っ暗……に……」
	ENDIF
ENDIF

CASE 1
;--- 目覚め・処女の喪失 ---
; ★ 状況: 目覚めたら、意識のない間に処女を奪われていたと気づく場面（AFTERTRA の破魔1）。
;   重要度の大きい場面。怒りと戸惑い・絶望。
; 恋慕: 相手への失望と情けなさ。台詞は「あんたに捧げたかった」の無念。通常側は憎悪と怒り。
; 重要度の大きい場面なので、軽い台詞にはしない。
IF TALENT:85	; 【恋慕（それでも絶望）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あ……れ……？ あたし……寝てた……？ って、下半身が……嘘……あんた、あたしの……っ!?」
	ELSEIF A == 1
		PRINTFORMW 「う……ん……っ、痛っ……？ ……転校生、あたしが気を失ってる間に……初めてを……奪ったの……？」
	ELSE
		PRINTFORMW 「……これ……血……？ 信じられない……あんた……あたしが寝てる隙に……っ、最低……でも……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ!? な、何よこれ……！ あたしの身体、痛んで……っ、あんた、気絶したあたしに手を出したわけ!?」
	ELSEIF A == 1
		PRINTFORMW 「うそでしょ……っ！ 処女が……あたしの初めてが……っ！ 悪魔……鬼畜……絶対に許さないわよ……っ！」
	ELSE
		PRINTFORMW 「……っ、汚らわしい……！ 倒れた女を襲うなんて……マスメディアどころか人間のクズよ……っ！」
	ENDIF
ENDIF

CASE 2
;--- 目覚め・精液の残留 ---
; ★ 状況: 胎内に残る精液の感触で、気絶中の行為に気づく場面（AFTERTRA の破魔2）。
; 恋慕: 体内の異物感に気づく場面。不信感と諦め。妊娠への恐怖があってもよい。
IF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ん……っ……お腹の中、なんだか……熱い……？ 転校生、あんた……中で出したの……？」
	ELSEIF A == 1
		PRINTFORMW 「ふぅ……っ、身体が重いわ……。太ももに垂れてるこれ……あんたの……でしょ……？ もう……」
	ELSE
		PRINTFORMW 「……っ、動くと、奥から溢れてくる……。気を失わせたうえに、こんなに注ぎ込むなんて……欲張りね……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ!? な、何これ……ドロドロして……っ！ あんた、気絶してる間に何回出したのよ……っ!?」
	ELSEIF A == 1
		PRINTFORMW 「気持ち悪い……っ！ 奥にいっぱい溜まってるじゃない……！ 訴えてやるわよ……っ！」
	ELSE
		PRINTFORMW 「……っ、中から垂れてくる……！ 最低……あんたの種なんか、全部掻き出してやるんだから……っ！」
	ENDIF
ENDIF

CASE 3
;--- 目覚め・傷痕の残留 ---
; ★ 状況: 身体の傷痕から、気絶している間の行為に気づく場面（AFTERTRA の破魔3）。
; 恋慕: 身体の傷痕を確かめる場面。処女・精液の残留に比べ、痛みと不信感は共通。
IF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……痛っ……！ 肌にこんなに痕をつけて……。転校生、あんたあたしをどうするつもりだったのよ……」
	ELSEIF A == 1
		PRINTFORMW 「う……身体中、痣だらけじゃない……。あんたの印だとしても……ちょっと乱暴すぎるわよ……馬鹿……」
	ELSE
		PRINTFORMW 「……っ、服を着るのも擦れて痛いわ……。でも、あんたが夢中だった証拠……なのかしらね……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、痛……っ！ な、何よこの酷い傷……！ 倒れてる間に虐待でもしたわけ!?」
	ELSEIF A == 1
		PRINTFORMW 「全身ミミズ腫れじゃない……っ！ 鏡も見られないわよ……！ あんた、サディストもいいとこね……！」
	ELSE
		PRINTFORMW 「……っ、痛くて起き上がれない……。こんな暴力、絶対に許さない……新聞部の名にかけて告発してやるわ……！」
	ENDIF
ENDIF

CASE 4
;--- 気絶中懐妊発覚 ---
; ★ 状況: 気絶中の性交で妊娠したと知らされた場面。CFLAG:104 で精液提供者を分ける（NINSINと同様）。
; 恋慕: 気絶中の子宿りを知る。提供者と心情で意味が全く変わる。相手の子+恋慕=複雑の中の受容。他人の子=絶望。
IF CFLAG:TARGET:104 == 1 && TALENT:85	; 【相手の子・恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……嘘……でしょ……？ あたしのお腹に……転校生の赤ちゃんが……？ あの倒れた時に……できたの……？」
	ELSEIF A == 1
		PRINTFORMW 「……あんたの子を……身籠もったの……？ 信じられない……でも、あたし……あんたの子なら……っ」
	ELSE
		PRINTFORMW 「ふふ……特ダネどころの騒ぎじゃないわね……。あたしたちの命が……ここに宿ってるのよ……？」
	ENDIF
ELSEIF CFLAG:TARGET:104 == 1	; 【相手の子・恋慕なし】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……な、何かの間違いよ……！ あたしがあんたの子を妊娠……!? 意識のない間に孕まされただなんて……っ！」
	ELSEIF A == 1
		PRINTFORMW 「うそ……うそでしょ……っ!? あんたの遺伝子があたしの身体に……!? どう責任取ってくれるのよ……っ！」
	ELSE
		PRINTFORMW 「……っ、最悪のスクープね……。気絶中に仕込まれたなんて……こんなの、悪夢よ……！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ!? あたしのお腹に……知らない男の……!? やめて……嘘って言ってよ……っ!!」
	ELSEIF A == 1
		PRINTFORMW 「うわああああっ！ 気持ち悪い……！ 誰の子供よこれ……！ 消えてしまいたいわ……っ！」
	ELSE
		PRINTFORMW 「……っ、あたし……誰に孕まされたの……？ こんな身体……もう壊れちゃえばいいのに……っ」
	ENDIF
ENDIF

CASE 5
;--- 療養中 ---
; ★ 状況: 体力を使い果たして療養（休み）に入っている際の一言。
; 恋慕: 療養中の一言。相手への感謝か、心配させまいとする強がりのどちらか。
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……転校生……？ 来てくれたの……。ふふ、病弱な美少女の取材でもしにきたわけ……？」
	ELSEIF A == 1
		PRINTFORMW 「……あんたの顔を見たら、少し落ち着いたわ……。べ、べつに心細かったわけじゃないんだからね……！」
	ELSE
		PRINTFORMW 「……あんたの手、握っててもいいかしら……？ ……あったかい……これなら、すぐ治りそうよ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……何よ、見舞いにでもきたの？ あたしをこんな目に遭わせた張本人が、よく顔を出せるわね……」
	ELSEIF A == 1
		PRINTFORMW 「……まだ起き上がれないわよ。弱ったあたしを見て満足？ 悪趣味な趣味ね……」
	ELSE
		PRINTFORMW 「……ふん、放っておいてよ。あたし一人で静かに休みたいんだから……」
	ENDIF
ENDIF

CASE 6
;--- 療養復帰 ---
; ★ 状況: 療養を終えて復帰した際の一言。
; 恋慕: 復帰の一言。相手への感謝、心配させた詫び、元気のアピール。
IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん！ 見ての通り、完全復活よ！ ……心配かけたわね、転校生。ありがと」
	ELSEIF A == 1
		PRINTFORMW 「新聞部部長、深鳥ふみ、復帰完了よ！ さあ、あんたとの特ダネ探しを再開しましょ♪」
	ELSE
		PRINTFORMW 「もう大丈夫よ。あんたが看病してくれたおかげ……って言ったら、調子に乗るかしら？ ふふっ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……ふん、いつまでも寝込んでるわけにはいかないのよ。新聞部の仕事も溜まってるしね」
	ELSEIF A == 1
		PRINTFORMW 「一応、動けるようにはなったわ。あんたに借りができたみたいで癪だけど……」
	ELSE
		PRINTFORMW 「復帰したからって油断しないでよね。あんたの悪行、いつでも記事にしてやるんだから！」
	ENDIF
ENDIF

CASEELSE
;--- （口上置かない）心身損壊ペナルティ ---
RETURN 0

ENDSELECT
RETURN 1


;=========================================================
; 第5部 部活動（KOJO_CLUB）
; 呼び出し元: DO_ACTIVITY （TFLAG:82 に活動ジャンルが入る）
; 0=運動系（汗、爽やか、肉体労働）
; 1=表現系（文化、芸術、音楽、演劇）
; 2=知性系（学問、科学、研究、読書）
; 3=自習系（黙々と机に向かう）
; 4=奉仕系（奉仕活動、清掃、料理）
;=========================================================
@DO_ACTIVITY
; 共通ラッパ。本体の DO_ACTIVITY から呼ばれる。
; ここにキャラ固有の処理を入れたい場合に使う。
TRYCALLFORM KOJO_CLUB_K{NO:TARGET}
RETURN 0

@KOJO_CLUB_K68
;--- 運動系 (TFLAG:82 == 0) ---
; 恋慕: 一緒に汗を流す。爽やかさと、運動の得意・不得意なりの素が出る。相手の頑張りを認める一言を混ぜると良い。
; （共通）: キャラ自身の運動能力に、相手と一緒であることの感情を重ねると良い。（新聞部・運動苦手）
IF TFLAG:82 == 0
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……はぁ……っ、もう無理！ あたしを走らせるなんて、愛のムチにも程があるわよ……転校生っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぅ……っ、汗かいてベタベタじゃない……。あんたがタオルで拭いてくれなきゃ、一歩も動かないからね！」
		ELSE
			PRINTFORMW 「あたしは文科系なのよ……っ！ でも……あんたと一緒なら、もう少しだけ付き合ってあげてもいいけど……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……っ、死ぬかと思ったわ……！ なんであたしがこんな筋肉バカみたいなことしなきゃいけないのよ!?」
		ELSEIF A == 1
			PRINTFORMW 「運動なんて非生産的よ……！ 足が棒みたい……あんた、まさかあたしをイジメて楽しんでるんじゃないでしょうね？」
		ELSE
			PRINTFORMW 「もう一歩も走らないわよ！ これ以上やらせるなら、明日の新聞で告発記事を組んでやるんだから！」
		ENDIF
	ENDIF
ENDIF

;--- 表現系 (TFLAG:82 == 1) ---
; 恋慕: 絵・歌・文芸など表現の活動。芸術への向き合い方と、一緒に楽しむ空気。
IF TFLAG:82 == 1
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、言葉や表現の力を見くびらないでよね。……あんたへの想いだって、文字にしたら本が一冊書けちゃうんだから♪」
		ELSEIF A == 1
			PRINTFORMW 「どう？ あたしのこの文章。……ふふ、あんたの胸に直接刺さるように、心を込めて推敲したんだからね」
		ELSE
			PRINTFORMW 「表現っていうのは魂を削る作業よ。……でも、あんたが隣で見ててくれるなら、いくらでもいい言葉が湧いてくるわ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、文章力と表現力なら誰にも負けないわ。あんたの拙い感想文とはレベルが違うのよ」
		ELSEIF A == 1
			PRINTFORMW 「言葉の選び方ひとつで世界は変わるの。あんたも少しは語彙力を磨いたらどうなの？」
		ELSE
			PRINTFORMW 「悪くない出来ね。新聞の文芸欄に載せてあげてもいいわよ？ もちろん、あたしの厳しい校閲が入るけどね」
		ENDIF
	ENDIF
ENDIF

;--- 知性系 (TFLAG:82 == 2) ---
; 恋慕: 勉強・研究。知的な魅力。教える側/教わる側の絡みを含める。
IF TFLAG:82 == 2
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、知性で挑もうなんて百万年早いわよ、転校生♪ ……負けた罰ゲームは、あたしにキスすることね！」
		ELSEIF A == 1
			PRINTFORMW 「勉強に関しては抜群にできるのよ、あたしは。……教えてほしいなら、素直に『ふみちゃん先生』って呼びなさい♪」
		ELSE
			PRINTFORMW 「頭を使うのって気持ちいいでしょ？ あんたとこうして知的な時間を共有できるの、あたし……結構好きなのよ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、論理的思考力でこの深鳥ふみに敵うと思って？ 最初の一章を読めばオチまで全部お見通しよ」
		ELSEIF A == 1
			PRINTFORMW 「あんたって意外と抜けてるわね。ほら、ここ矛盾してるじゃない。あたしが添削してあげたんだから感謝なさい」
		ELSE
			PRINTFORMW 「事実を客観的に分析する……それがマスメディアの基本よ。あんたの浅知恵じゃスクープは掴めないわね」
		ENDIF
	ENDIF
ENDIF

;--- 一緒に自習 (TFLAG:82 == 3) ---
; 恋慕: 静かな部屋で並んで勉強。穏やかで短い一言。
IF TFLAG:82 == 3
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……静かにしなさいよ、図書室なんだから。……手、机の下で握るくらいなら……許してあげるけど……」
		ELSEIF A == 1
			PRINTFORMW 「べ、べつにあんたの顔が見たくて自習に誘ったわけじゃないわよ？ ……集中できないのは、あんたのせいなんだからね」
		ELSE
			PRINTFORMW 「ふふ……並んで本を読んでるだけで、なんだか胸がくすぐったいわね。……転校生、好きよ……なんてね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「静かにしなさいよね。あたしは活字中毒なの、読書の邪魔をしたら容赦なく記事にするわよ」
		ELSEIF A == 1
			PRINTFORMW 「自習するなら真面目にやりなさいよ。チラチラこっち見てないで、問題集と向き合いなさい」
		ELSE
			PRINTFORMW 「ふぅ……ちょっと休憩。あんた、あたしが読んでる本に興味あるの？ 貸してあげないこともないけど」
		ENDIF
	ENDIF
ENDIF

;--- 奉仕系 (TFLAG:82 == 4) ---
; 恋慕: 共同作業で誰かの手伝い。家庭的な一面と、二人の共同作業の楽しさ。
IF TFLAG:82 == 4
	IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お茶淹れてあげたわよ。……べ、べつにあんたのために腕を磨いたわけじゃないんだから！ 美味しく飲みなさいよね！」
		ELSEIF A == 1
			PRINTFORMW 「家庭的なふみちゃん、どうかしら？ ……ふふん、あんたのお嫁さん候補の筆頭にノミネートしてあげるわ♪」
		ELSE
			PRINTFORMW 「はい、あんたの肩揉んであげる。……毎日あたしに付き合ってくれてる、お礼よ。……あんまり見つめないでよ、照れるじゃない……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「なんであたしがこんな雑用……。まあいいわ、これも取材の一環として体験しておいてあげる」
		ELSEIF A == 1
			PRINTFORMW 「お茶くらい淹れられるわよ、子供扱いしないで。……ほら、熱いから気をつけて飲みなさいよね」
		ELSE
			PRINTFORMW 「労働の対価はきっちり請求するわよ。あたしをタダ働きさせようなんて思わないことね！」
		ENDIF
	ENDIF
ENDIF

RETURN 1

;=========================================================
; 第6部 パートナーターン / リバースモード
; 引数: (ARG, ARG:1)  ARG=実行コマンド（SELECTCOM / 前コマンド PREVCOM）
;       ARG:1=段階（ACTIVEPHASE=REACTION: COM500-508 の番号 0-8 に対応、
;       PASSIVEPHASE=呼び出し元の段階）。
; 地の文 TRAIN_MESSAGE_〜 と台詞 KOJO_MESSAGE_〜 の2系統。
; コマンド番号は通常調教（_COM）と同じ系列。細かく分ける場合は CASE を増やす。
; 【パートナーターン（PASSIVEMODE）】通常調教の合間に挟まる相手の追加ターン。
;  相手の「誘い」提示 → プレイヤーアクション → 相手が再実行。
; 【リバースモード（REVMODE）】主客が逆転するモード。全ターン相手
;  が主体的に行動、プレイヤーはリアクション側になる。カウンター強化版。
;  どちらのモードでも、相手の行動は通常コマンド番号に変換して実行。
;=========================================================
@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K68, ARG, ARG:1
;--- パートナーターン・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=結果） ---
; ※ ARG:1（プレイヤーのリアクション結果）: 0=キス 1=クンニ 2=フェラ 3=愛撫
;   4=性交する 5=消極的にする 6=快感に耐える 7=受け入れる 8=逃げる。
;   ARG は相手実行コマンド番号（通常 _COM と同じ番号の系列）。
; 恋慕: パートナーターンで相手を攻める側の台詞。通常と主客逆になる点に注意。からかい・誘惑・主導の楽しさ。
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4	; 積極的・従順
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、あたしに触れられてそんなに気持ちいいの？ 可愛い顔見せてごらんなさいよ♪」
	ELSEIF A == 1
		PRINTFORMW 「交換条件よ。あたしが気持ちよくしてあげるから、あんたは記事に協力なさい？ ふふっ」
	ELSE
		PRINTFORMW 「ほら、力を抜いて……あたしが主導権を握るのも、悪くないでしょ？」
	ENDIF
ELSE	; 消極的・耐える
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あら、我慢比べのつもり？ 強がってても身体は正直じゃないの、ふふん♪」
	ELSEIF A == 1
		PRINTFORMW 「抵抗するならもっと強くしなさいよ。それとも……本当は感じて動けないのかしら？」
	ELSE
		PRINTFORMW 「目を逸らさないで、こっちを見なさいよ。あたしの観察眼からは逃げられないわよ？」
	ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、今度はあたしの番よ！ あんたの秘密、身体で全部暴いてあげるわ♪」
	ELSEIF A == 1
		PRINTFORMW 「転校生、あんたの弱点なんて最初からお見通しよ。覚悟なさい？」
	ELSE
		PRINTFORMW 「あたしの小悪魔リードに降伏しなさい。……ほら、もっと声を聞かせて？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「主導権は渡さないわよ。あたしのペースに巻き込んであげる！」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、やられっぱなしの深鳥ふみじゃないのよ。取材する側の力、見せてあげるわ」
	ELSE
		PRINTFORMW 「あんたの反応を克明に記録してあげる。……ほら、変な声漏れてるわよ？」
	ENDIF
ENDIF
ENDSELECT
RETURN 1

@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K68, ARG, ARG:1
;--- パートナーターン・PASSIVEPHASE（ARG=PREVCOM / ARG:1=相手の誘い内容） ---
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4	; 積極的受容
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んっ……ふふ、あんたのタッチ、嫌いじゃないわ……もっと触っていいわよ」
	ELSEIF A == 1
		PRINTFORMW 「あ……っ、上手じゃない……。あたしを蕩けさせようなんて、生意気ね……♪」
	ELSE
		PRINTFORMW 「んんっ……そこ、弱いの知っててやってるでしょ……？ 意地悪……っ」
	ENDIF
ELSE	; 初心な動揺
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃっ……!? ちょ、ちょっと、急に触らないでよ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「ん……っ、く……っ、べ、べつに感じてなんかないんだからね……っ！」
	ELSE
		PRINTFORMW 「な、何よ……っ、そんな熱い目で触られたら……調子が狂うじゃない……っ」
	ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生……あんたの誘いなら、乗ってあげるわよ。……優しくしなさいよね」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、あんたがそこまで言うなら……あたしの身体、預けてあげるわ♪」
	ELSE
		PRINTFORMW 「あ……っ、あんたに触れられると、胸が苦しくなるくらい……好きになっちゃうじゃない……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、あんたの好きにはさせないわよ。……でも、触るなら手加減しなさいよね」
	ELSEIF A == 1
		PRINTFORMW 「ふん、調子に乗らないでよ。あたしが許してあげてるだけなんだから」
	ELSE
		PRINTFORMW 「んっ……ちょっと、強引すぎるんじゃない……？ ……文句、言わせなさいよ……」
	ENDIF
ENDIF
ENDSELECT
RETURN 1

@PASSIVE_NAME, ARG
; システム用ディスパッチ。誘い文句の表示。
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K68, ARG, ARG:1
RETURN 0
SELECTCASE ARG
CASE 0
	PRINTFORML 
CASEELSE
	PRINTFORML 
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K68, ARG, ARG:1
RETURN 0
SELECTCASE ARG
CASE 0
	PRINTFORML 
CASEELSE
	PRINTFORML 
ENDSELECT
RETURN 0

@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K68, ARG, ARG:1
;--- リバースモード・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=結果） ---
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4	; 積極
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、主客転倒ね！ あたしが満足するまで、たっぷり可愛がってあげる♪」
	ELSEIF A == 1
		PRINTFORMW 「ほら、あんたは大人しくされるがままになってなさい。気持ちよくしてあげるから♪」
	ELSE
		PRINTFORMW 「あは♪ あんたの啼き声、最高にそそるわ。記事にはできない裏の顔ね！」
	ENDIF
ELSE	; 消極・耐える
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、耐えたって無駄よ。あんたの感じる場所は全部把握してるんだから♪」
	ELSEIF A == 1
		PRINTFORMW 「そんなに唇噛みしめて……。降参するなら今のうちよ、転校生？」
	ELSE
		PRINTFORMW 「強がりなところも可愛いわよ。もっと声を漏らさせてあげるわ」
	ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、あたしから攻められるのがそんなに嬉しいの？ 素直になりなさいよ♪」
	ELSEIF A == 1
		PRINTFORMW 「あんたを独り占めして弄ぶの、すっごく楽しいわ……♪ 覚悟してね！」
	ELSE
		PRINTFORMW 「転校生、もっとあたしに夢中になりなさい……。全部あたし色に染めてあげる」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「今度はあたしのルールで動いてもらうわよ。文句は言わせないんだから！」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、どんな反応するかじっくり観察させてもらうわ。これも取材よ♪」
	ELSE
		PRINTFORMW 「ほら、抵抗しないで。あたしの手の中で大人しく鳴いてなさい！」
	ENDIF
ENDIF
ENDSELECT
RETURN 1

@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K68, ARG, ARG:1
;--- リバースモード・PASSIVEPHASE（ARG=PREVCOM / ARG:1=相手の行動番号） ---
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4	; 積極
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ん……っ、攻められてるのに、あたしの方が感じてきちゃうなんて……ズルいわよ」
	ELSEIF A == 1
		PRINTFORMW 「あ……っ、ふふ、あんたの身体、熱いわ……。もっとあたしに触れなさいよ」
	ELSE
		PRINTFORMW 「んんっ……♪ そこ、いい……。あたしが主導権を握ってるはずなのに……っ」
	ENDIF
ELSE	; 消極
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃっ……!? な、何よ急に反撃してくるなんて……っ！」
	ELSEIF A == 1
		PRINTFORMW 「く……っ、あたしが攻める番なのに……身体が、言うこと聞かない……っ」
	ELSE
		PRINTFORMW 「んっ……あっ……！ （ど、どどど、ど〜しよ、あたしが蕩けちゃいそう……っ）」
	ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85	; 【[恋人] / [恋慕]】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生……あんたのそんな熱い視線で見つめられたら、攻めきれないじゃない……」
	ELSEIF A == 1
		PRINTFORMW 「あ……っ、あたしの身体、あんたの反応ひとつでこんなに疼いちゃうなんて……っ」
	ELSE
		PRINTFORMW 「ふふ……お互いに求めてるのが伝わってくるわ……。もっと、深く抱きしめて……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、あたしを翻弄し返そうなんて、百年早いのよ！」
	ELSEIF A == 1
		PRINTFORMW 「ふん、生意気ね。でも……そのくらいの手応えがあった方が面白いわ」
	ELSE
		PRINTFORMW 「んっ……ちょっと、あたしのペースを乱さないでよ……っ！」
	ENDIF
ENDIF
ENDSELECT
RETURN 1

@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K68, ARG, ARG:1
RETURN 0
SELECTCASE ARG
CASE 0
	PRINTFORML 
CASEELSE
	PRINTFORML 
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K68, ARG, ARG:1
RETURN 0
SELECTCASE ARG
CASE 0
	PRINTFORML 
CASEELSE
	PRINTFORML 
ENDSELECT
RETURN 0


;=========================================================
; 第7部 その他の休眠ディスパッチ
;=========================================================
@KOJO_TAIKI_CHECK
; システム側が呼び出す判定関数。
; この関数が存在することで、待機口上の表示候補に含まれるようになる。
RETURN 0

@KOJO_TAIKI
; 共通ラッパ。本体の KOJO_TAIKI から呼ばれる。
TRYCALLFORM KOJO_TAIKI_K{NO:TARGET}
RETURN 0

@KOJO_TAIKI_K68
TFLAG:120 = 1	; 【申告（SYSTEM の待機チェック用）: 明示的に残す】
;--- 体力低下時 ---
IF BASE:0 * 4 <= MAXBASE:0
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、ちょっと原稿の書きすぎかしら……眩暈が……」
	ELSEIF A == 1
		PRINTFORMW 「ふぅ……少し休ませて……。体力が底をついちゃったみたい……」
	ELSE
		PRINTFORMW 「……っ、立ってるのがやっとよ……。あんた、肩貸しなさいよね……」
	ENDIF
;--- 通常 ---
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、次のスクープ記事の構想を練ってたところよ」
	ELSEIF A == 1
		PRINTFORMW 「活字を追ってると時間を忘れちゃうわね。……あんた、何か用かしら？」
	ELSE
		PRINTFORMW 「ネタなら山ほどあるわよ。あんたの秘密も、そろそろ暴いてあげようかしら♪」
	ENDIF
ENDIF
RETURN 1

@KOJO_PUSH_OVER_68
;--- 発情エフェクト（TFLAG:48 == 1） ---
IF TFLAG:48 == 1
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……っ、身体の奥が……疼いて止まらないの……。転校生……あたしを、めちゃくちゃにして……っ」
		ELSEIF A == 1
			PRINTFORMW 「あ……っ、あんたの匂いだけで……濡れちゃう……っ。責任……取りなさいよ……っ」
		ELSE
			PRINTFORMW 「……我慢できない……っ。あんたのせいよ、あたしをこんな淫らにしたんだから……っ！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「な、何よこれ……っ!? 身体がカッカして……っ、あんた、何か薬でも盛ったんじゃないでしょうね!?」
		ELSEIF A == 1
			PRINTFORMW 「息が……苦しい……っ。触らないでよ、こんな……恥ずかしいところ……っ！」
		ELSE
			PRINTFORMW 「う……っ、下着がぐっしょり濡れて……っ、押し倒すなんて……やめなさいよ……っ！」
		ENDIF
	ENDIF
;--- 通常押し倒し ---
ELSE
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ……!? ちょ、ちょっと転校生……急に押し倒すなんて……心の準備が……っ」
		ELSEIF A == 1
			PRINTFORMW 「ふふ……強引なんだから。……でも、あんたになら、押し倒されるのも……嫌じゃないわよ」
		ELSE
			PRINTFORMW 「ん……っ、そんなに早くあたしを抱きたかったわけ？ ……可愛いとこあるじゃない♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ!? な、何するのよバカ！ 押し倒すなんて、暴行罪で記事にするわよ!?」
		ELSEIF A == 1
			PRINTFORMW 「ど、どきなさいよ！ 重いわよ！ ……って、そんな真剣な目で迫らないでよ……っ」
		ELSE
			PRINTFORMW 「ちょっと……離しなさいよ！ いくらあんたでも、許されると思ってるの!?」
		ENDIF
	ENDIF
ENDIF
RETURN 1

@PUSH_OVER
TRYCALLFORM KOJO_PUSH_OVER_{NO:TARGET}
RETURN 0

@KOJO_EVENT_COM
TRYCALLFORM KOJO_EVENT_COM_{NO:TARGET}
RETURN 0

@KOJO_EVENT_COM_68
SELECTCASE SELECTCOM
CASE 0
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ん……っ、不意打ちで触るなんて卑怯よ……！」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、あたしの反応を見て楽しんでるわけ？ いい趣味ね」
	ELSE
		PRINTFORMW 「あっ……ちょっと、いきなりそんなとこ……っ」
	ENDIF
ENDSELECT
RETURN 1

@KOJO_TRAIN_MESSAGE
TRYCALLFORM KOJO_TRAIN_MESSAGE_K{NO:TARGET}
RETURN 0

@KOJO_TRAIN_MESSAGE_K68
TFLAG:99 = 0
RETURN 0
SELECTCASE SELECTCOM
CASE 300
	PRINTFORML 
ENDSELECT
RETURN 0

@COUNTER_KOJO
TRYCALLFORM COUNTER_KOJO_K{NO:TARGET}
RETURN 0

@COUNTER_KOJO_K68
IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、油断大敵よ、転校生♪ 今度はあたしから仕掛けてあげるわ！」
	ELSEIF A == 1
		PRINTFORMW 「あんたばっかり攻めてズルいわ。……ほら、あたしの反撃、受けてみなさい？」
	ELSE
		PRINTFORMW 「隙だらけよ？ ……ぎゅってしてあげる。ふふ、あんたの動揺する顔、可愛いわね♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「やられっぱなしは性分に合わないのよ。……ほら、覚悟しなさい！」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、驚いた？ あたしだって反撃くらいできるんだからね！」
	ELSE
		PRINTFORMW 「ちょっと仕返しよ。あんたのペースを崩してやるんだから！」
	ENDIF
ENDIF
RETURN 1

@LOOK_VIDEO
TRYCALLFORM LOOK_VIDEO_KOJO_K{NO:TARGET}
RETURN 0

@LOOK_VIDEO_KOJO_K68
IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、こんな破廉恥な映像、二人で見るなんて……っ！ 顔から火が出そうよ……！」
	ELSEIF A == 1
		PRINTFORMW 「う……っ、あたし、こんなにみっともない声出してたの……!? 消して……お願いだから消してよぉ……っ」
	ELSE
		PRINTFORMW 「……あんたの顔、すっごく嬉しそうに映ってるじゃない……。……ふふ、宝物の記録ね♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ!? な、何よこれ！ 悪趣味の極みね！ 今すぐテープを破棄しなさいよ！」
	ELSEIF A == 1
		PRINTFORMW 「うそでしょ……こんなの残されたら、あたしの社会的信用が失墜するわ……！ 消しなさい！」
	ELSE
		PRINTFORMW 「……っ、あんたって本当に最低の男ね……！ こんな脅迫材料、絶対に渡さないんだから……！」
	ENDIF
ENDIF
RETURN 1

@KOJO_LUNCH
TRYCALLFORM KOJO_LUNCH_K{NO:TARGET}
RETURN 0

@KOJO_LUNCH_K68
IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お弁当作ってきたわよ。……べ、べつにあんたのために早起きしたわけじゃないんだからね！ 残さず食べなさい！」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、文学少女の作るお弁当、味には自信があるわよ。……ほら、あーんしてあげよっか♪」
	ELSE
		PRINTFORMW 「……口に合うかしら？ あんたの好みをリサーチして作ったんだから……美味しくなかったら怒るわよ？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「余ったから分けてあげるだけよ。勘違いしないでよね」
	ELSEIF A == 1
		PRINTFORMW 「ほら、食べなさいよ。栄養バランスは新聞部が保証してあげるわ」
	ELSE
		PRINTFORMW 「毒なんて入ってないわよ！ 失礼ね、人がせっかく作ってきてあげたのに……！」
	ENDIF
ENDIF
RETURN 1

@KOJO_LUNCH_EXERCISE_K68
IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「食後の軽い運動よ。……あんたと散歩するの、あたし結構好きだったりするのよね♪」
	ELSEIF A == 1
		PRINTFORMW 「ちょっと、歩くの早いわよ転校生！ ……手、繋いで引っ張ってくれてもいいけど？」
	ELSE
		PRINTFORMW 「ふぅ……いい腹ごなしになったわね。芝生に座って、少し寄り添ってもいいかしら……？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「食後すぐに激しい運動は消化に悪いのよ。常識でしょ？」
	ELSEIF A == 1
		PRINTFORMW 「散歩しながら校内のネタ探しよ。あんた、面白い噂話とか知らないの？」
	ELSE
		PRINTFORMW 「ふぅ、ちょっと歩き疲れたわね。ベンチで休ませなさいよ」
	ENDIF
ENDIF
RETURN 1

@DATE_DATE
TRYCALLFORM DATE_DATE_K{NO:TARGET}
RETURN 0

@DATE_DATE_K68
IF TALENT:85
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、あたしとデートできるなんて光栄に思いなさいよね、転校生♪」
	ELSEIF A == 1
		PRINTFORMW 「取材の名目で来たけど……べ、べつに二人っきりでお出かけしたかったわけじゃないんだからね！」
	ELSE
		PRINTFORMW 「あんたと並んで歩いてると……胸がドキドキして、記者の冷静さが保てないわ……バカ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あくまで校外取材への同行よ。デートだなんて変な色気出さないでよね」
	ELSEIF A == 1
		PRINTFORMW 「あんたのエスコート次第で、今日の取材成果が決まるんだからね。しっかりなさい」
	ELSE
		PRINTFORMW 「ふん、たまには街を散策するのも悪くないわね。特ダネの匂いがプンプンするわ」
	ENDIF
ENDIF
RETURN 1

@COSTUME_SHOW
TRYCALLFORM COSTUME_SHOW_K{NO:TARGET}
RETURN 0

@COSTUME_PLAY_SHOW
TRYCALLFORM COSTUME_PLAY_SHOW_K{NO:TARGET}
RETURN 0

@COSTUME_SHOW_K68
IF TALENT:85
	PRINTFORMW 「……っ、どうかしら？ 似合ってる……？ ……べ、べつにあんたに可愛いって言わせたいわけじゃないんだからねっ！」
ENDIF
RETURN 1

@COSTUME_PLAY_SHOW_K68
IF TALENT:85
	PRINTFORMW 「ひゃっ……！ な、何よこの際どい衣装……っ！ 転校生、あんたあたしにこんな恥ずかしい格好させて……満足なわけ!?」
ENDIF
RETURN 1

@KOJO_MESSAGE_COM
RETURN 0

@KOJO_TEQUIP_ABLE_K68
RETURN 0

@KOJO_MESSAGE_COM_MASTER_68
RETURN 0

@KOJO_MESSAGE_COM_ASSI_68
RETURN 0

;=========================================================
; 第8部 校内定期戦（新規ディスパッチ）
;=========================================================
@KOJO_DECK_BATTLE_K68, ARG
SELECTCASE ARG

CASE 0
;--- 戦前（意気込み） ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生、あたしたちのコンビネーション、完璧に見せつけてやりましょ！ ふふん♪」
	ELSEIF A == 1
		PRINTFORMW 「あんたが背中を預けてくれるなら、どんな相手だって怖くないわ。勝利の号外を刷りましょ！」
	ELSE
		PRINTFORMW 「二人の絆を証明する絶好の舞台ね。あたしの戦略とあんたの力で、圧倒してやるわ！」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、あたしたちが負けるわけないでしょ？ しっかりサポートしなさいよね、転校生！」
	ELSEIF A == 1
		PRINTFORMW 「あんたのカッコいいところ、特等席で見せてもらうわよ♪ 期待してるんだから！」
	ELSE
		PRINTFORMW 「勝ったらご褒美、おねだりしちゃおうかしら？ ふふっ、負けられないわね！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、この深鳥ふみの情報網と分析力を舐めないことね。相手の弱点は把握済みよ！」
	ELSEIF A == 1
		PRINTFORMW 「定期戦ね。新聞部の一面を飾るにふさわしい快勝を収めてあげるわ！」
	ELSE
		PRINTFORMW 「あんた、足引っ張らないでよね。あたしの作戦通りに動きなさい！」
	ENDIF
ENDIF

CASE 1
;--- 圧勝 ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「勝ったわね、転校生！ ふふ……あんたが隣にいてくれたからよ、ありがと♪」
	ELSEIF A == 1
		PRINTFORMW 「完全勝利よ！ 今夜は二人でお祝いね。……一面トップは『愛の完全勝利』で決まりかしら？」
	ELSE
		PRINTFORMW 「最高のパートナーね、あんたは。……ふふ、あんたの胸に飛び込んでもいいかしら？」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん、当然の結果ね！ ……でも、あんたの活躍、結構見惚れちゃったかも♪」
	ELSEIF A == 1
		PRINTFORMW 「やったわね！ 約束のご褒美、楽しみにしてるんだから……ふふっ」
	ELSE
		PRINTFORMW 「勝利のスクープよ！ ……あんたの誇らしげな笑顔、あたしの目に焼き付けておくわね」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん！ 言ったでしょ、最初からオチまでお見通しだったってね！」
	ELSEIF A == 1
		PRINTFORMW 「勝負ありね。新聞部部長の頭脳戦に敵う相手なんて、そうそういないわよ」
	ELSE
		PRINTFORMW 「まあ、あんたも少しは役に立ったんじゃない？ 記事で褒めてあげてもいいわよ」
	ENDIF
ENDIF

CASE 2
;--- 辛勝 ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……はぁ……っ、危なかったわね……。でも、あんたが無事でよかった……！」
	ELSEIF A == 1
		PRINTFORMW 「ふぅ……冷や汗かいちゃったわ。転校生、怪我はない……？ 見せてごらんなさい」
	ELSE
		PRINTFORMW 「ギリギリだったけど……二人の力で掴んだ勝利よ。……抱きしめてくれてもいいわよ？」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふぅ……っ、心臓が止まるかと思ったわよ！ あんたが踏ん張ってくれたおかげね」
	ELSEIF A == 1
		PRINTFORMW 「辛勝ね……。反省会が必要よ、転校生。あたしの部屋で、二人きりでじっくりね♪」
	ELSE
		PRINTFORMW 「なんとか勝てたわね……。ふふ、あんたの必死な顔、すっごく頼もしかったわよ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、予想以上に手強かったわね。でも、勝ちは勝ちよ！」
	ELSEIF A == 1
		PRINTFORMW 「ふぅ……綱渡りだったわね。データの見直しが必要だわ」
	ELSE
		PRINTFORMW 「辛勝ね。美しくないけど、泥臭く勝つのも記事のネタとしては面白いかしら」
	ENDIF
ENDIF

CASE 3
;--- 惜敗 ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「くっ……あと一歩だったのに……！ ……ごめんね、転校生。あたしのミスよ……」
	ELSEIF A == 1
		PRINTFORMW 「負けちゃった……悔しいわね……。でも、次は絶対に勝つわ。あんたと二人なら……！」
	ELSE
		PRINTFORMW 「……あんたの悔しそうな顔、見てられないわ……。あたしがぎゅってしてあげるから……」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「悔しい……っ！ あともう少しだったのに……！ あんた、落ち込まないでよね！」
	ELSEIF A == 1
		PRINTFORMW 「負けは負けだけど……あんたの戦いぶりは立派だったわ。あたしが保証するわよ！」
	ELSE
		PRINTFORMW 「次は絶対にリベンジよ！ ……それまで、二人で特訓付き合ってあげるからね」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「くっ……読みが甘かったわね……。この深鳥ふみが負けるなんて不覚だわ……！」
	ELSEIF A == 1
		PRINTFORMW 「惜敗ね……。悔しいけど、相手の作戦が一枚上手だったって認めざるを得ないわ」
	ELSE
		PRINTFORMW 「ちっ……！ 記事のタイトルは『惜しくも敗北、雪辱を誓う』に差し替えね！」
	ENDIF
ENDIF

CASE 4
;--- 惨敗 ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……っ、完敗ね……。転校生、大丈夫……？ 怪我はない……？ あたしは平気だから……っ」
	ELSEIF A == 1
		PRINTFORMW 「う……手も足も出なかったわ……。でも、あんたと一緒だったから、心は折れてないわよ！」
	ELSE
		PRINTFORMW 「惨敗ね……。情けないけど、今はあんたのぬくもりで……慰めてほしいかも……」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ぐ……っ、酷い負け方ね……。でも、あんたのせいじゃないわよ、自分を責めないで」
	ELSEIF A == 1
		PRINTFORMW 「完膚なきまでにやられたわね……。でも次は灰も残さず灼き尽くしてやるわ！」
	ELSE
		PRINTFORMW 「……うぅ、惨めね……。転校生、恥ずかしいからあんまり見ないでよ……っ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「な、何よこれ……！ まるで歯が立たなかったじゃない……！ 信じられないわ……っ」
	ELSEIF A == 1
		PRINTFORMW 「完敗よ……ぐうの音も出ないわね……。データが根本から間違ってたのかしら……」
	ELSE
		PRINTFORMW 「……っ、屈辱的ね……！ こんな醜態、新聞に書けるわけないでしょ……！」
	ENDIF
ENDIF

CASEELSE
;--- 敗北後・陵辱/ペナルティ（ARG=5） ---
IF TALENT:88 || TALENT:89	; 【親愛・相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生……っ、見ないで……！ こんな……無様なところ、あんたに見られたくない……っ！」
	ELSEIF A == 1
		PRINTFORMW 「く……っ、身体を弄ばれるなんて……！ でも、あたしの心は……あんたのものだから……っ！」
	ELSE
		PRINTFORMW 「あ……っ、転校生……助けて……っ！ あたし、壊されちゃう……っ！」
	ENDIF
ELSEIF TALENT:76	; 【淫乱】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふ……っ、敗者にこんな罰を与えるなんて……身体が疼いちゃうじゃない……っ♪」
	ELSEIF A == 1
		PRINTFORMW 「ああっ……っ、見せ物にされて弄ばれて……っ、感じちゃうなんて……変態ね、あたし……」
	ELSE
		PRINTFORMW 「んんっ……もっと乱暴にしていいわよ……っ、敗者の悦び、教えてちょうだい……っ♪」
	ENDIF
ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「やめて……っ！ 触らないで……！ 転校生の前で、こんな恥ずかしい真似……っ！」
	ELSEIF A == 1
		PRINTFORMW 「う……っ、こんな罰ゲーム……あんたに見られるのが一番耐えられないわ……っ」
	ELSE
		PRINTFORMW 「……っ、悔しい……っ！ 身体が勝手に震えて……助けてよ、転校生……っ！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「な、何するのよ離しなさい！ 負けたからって、こんなことして許されると思って!?」
	ELSEIF A == 1
		PRINTFORMW 「きゃっ……!? やめなさいよ！ 訴えてやるわ……校内から追放してやるんだから……っ！」
	ELSE
		PRINTFORMW 「くっ……屈辱よ……！ あたしの身体に気安く触るな……この下劣な豚どもが……っ！」
	ENDIF
ENDIF

ENDSELECT
RETURN 1


;=========================================================
; 第9部 無自覚処女喪失の発覚
;=========================================================
@CHAR_UNAWARE_VIRGIN_68
;--- 発覚本人の台詞 ---
IF TALENT:88 || TALENT:89	; 【親愛/相愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……え……？ 血……？ あたしの処女膜……破れてる……？ 転校生、あたし……知らない間に……っ」
	ELSEIF A == 1
		PRINTFORMW 「嘘でしょ……あたしの初めて、あんたにちゃんと捧げたかったのに……いつの間に失ってたの……っ？」
	ELSE
		PRINTFORMW 「……っ、記憶がないの……？ あたしの処女が……ないなんて……そんな……転校生……っ」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あ……れ……？ 痛まない……？ 処女膜が……ない……!? 嘘でしょ、いつの間に……っ!?」
	ELSEIF A == 1
		PRINTFORMW 「信じられない……あたしの初めて、どこで失くしたの……？ あんた、何か知ってるの……!?」
	ELSE
		PRINTFORMW 「……っ、あたし……処女じゃなかったの……？ 誰かに……奪われてたっていうの……っ!?」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……は……？ 処女膜が……破れてる……!? な、何かの間違いでしょ!? あたしが処女じゃないなんて……！」
	ELSEIF A == 1
		PRINTFORMW 「嘘よ……いつの間に破れたのよ!? 激しい運動もしてないのに……まさか、眠ってる間に……っ!?」
	ELSE
		PRINTFORMW 「……っ、あり得ないわ……！ あたしの初めてが……知らないうちに消えてるなんて……悪夢よ……！」
	ENDIF
ENDIF
RETURN 0

@TRAIN_MESSAGE_UNAWARE_VIRGIN_68
RETURN 0
IF TALENT:88 || TALENT:89	; 【親愛/相愛】
	A = RAND:3
	IF A == 0
		PRINTFORML 
	ELSEIF A == 1
		PRINTFORML 
	ELSE
		PRINTFORML 
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORML 
	ELSEIF A == 1
		PRINTFORML 
	ELSE
		PRINTFORML 
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORML 
	ELSEIF A == 1
		PRINTFORML 
	ELSE
		PRINTFORML 
	ENDIF
ENDIF
RETURN 0

;=========================================================
; 第10部 調合（COM310）
;=========================================================
@COM310_K68
;--- 成功 ---
IF TFLAG:18 >= 0	; 【成功（失敗ではない）】
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、調合完了よ！ あんたのために配合を工夫した特製ドリンクなんだから、感謝して飲みなさいよね♪」
		ELSEIF A == 1
			PRINTFORMW 「科学と知性の結晶よ！ 転校生、あたしと一緒に飲んで……もっと元気になっちゃいましょ♪」
		ELSE
			PRINTFORMW 「どうかしら、この色と香り！ ……ふふ、あんたが美味しそうに飲んでくれると、作った甲斐があるわね」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふん、文献通りの完璧な調合よ。新聞部を舐めないことね、リサーチ力は一級品なんだから」
		ELSEIF A == 1
			PRINTFORMW 「はい、完成よ。怪しい薬品じゃないから安心して飲みなさいよね」
		ELSE
			PRINTFORMW 「調合成功ね。あんたで効果を検証してあげるから、感想を言いなさい」
		ENDIF
	ENDIF
;--- 失敗（大失敗） ---
ELSE	; TFLAG:18 == -1
	IF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「きゃっ……!? 煙が……！ ご、ごめん転校生、配合を間違えちゃったみたい……っ！」
		ELSEIF A == 1
			PRINTFORMW 「う……どす黒い液体になっちゃった……。飲まなくていいわよ、危ないから……っ」
		ELSE
			PRINTFORMW 「失敗しちゃった……。あんたにいいところ見せようと焦ったのかしら……反省ね……」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ゲホッ、ゲホッ……！ な、何よこの爆発！ 文献に書いてある手順通りにやったのに……！」
		ELSEIF A == 1
			PRINTFORMW 「……っ、失敗ね。この禍々しい色は飲むべきじゃないわ。処分しなさい」
		ELSE
			PRINTFORMW 「ちっ、不覚だわ……。あんた、笑ってないで換気しなさいよ！」
		ENDIF
	ENDIF
ENDIF
RETURN 1
'''

with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

start_idx = text.find('@KOJO_FAINT_K68')
end_idx = text.find(';=========================================================\r\n; 第11部 嫌悪分岐')
if end_idx == -1:
    end_idx = text.find('; 第11部 嫌悪分岐')
if end_idx == -1:
    end_idx = text.find('@KOJO_HATED_COM_K68')

assert start_idx != -1 and end_idx != -1, f"Could not find boundaries: {start_idx}, {end_idx}"

# Make sure group_a_text ends with a clean newline
new_text = text[:start_idx] + group_a_text.strip() + '\r\n\r\n' + text[end_idx:]

# Ensure CRLF line endings
new_text = re.sub(r'\r?\n', '\r\n', new_text)

# Check encode
raw = new_text.encode('cp932')
with open('ERB/CHAR/CHAR_68_深鳥ふみ_新設.ERB', 'wb') as f:
    f.write(raw)

print("Applied Group A successfully! Written bytes:", len(raw))
