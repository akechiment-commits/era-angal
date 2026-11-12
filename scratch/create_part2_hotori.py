# -*- coding: utf-8 -*-
# 神無月ほとり (CHAR_70) 新設口上 Part 2 生成スクリプト

part2_code = """
;==================================================
; 11. デッキバトル口上
;==================================================
@KOJO_DECK_BATTLE_K70, ARG
SELECTCASE ARG

CASE 0
	;--- 戦闘前（意気込み） ---
	IF TALENT:88 || TALENT:89	; 【相愛】/【親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんとなら、どんな強敵が相手でも負ける気しないッスね。パパッと勝って、ふたりで昼寝するッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「あたしたちのコンビネーション、見せつけてやるッス！ 転校生くん、最高の指示を頼むッスね♪」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんと背中合わせで戦えるなんて最高ッス。省エネ返上で、全力でいくッスよ！」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんが組んでくれたデッキッスからね。信用して全軍突撃するッスよ〜！」
		ELSEIF A == 1
			PRINTFORMW 「バトルも要領の良さが肝心ッス。転校生くんにいいところ見せたいから、ちょっと本気出しちゃうッスかね♪」
		ELSE
			PRINTFORMW 「ふあぁ……相手の人、気合入ってるッスねぇ。あたしたちもサクッと勝って終わらせるッスよ！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「バトルとか面倒ッスけど……やるからにはサクッと勝って、早く座りたいッスねぇ」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、指示は手短に頼むッスよ。頭使うとエネルギー消費が激しいんスから」
		ELSE
			PRINTFORMW 「ういッス、対戦よろしくッス。省エネ戦法で省力勝利を目指すッスよ〜」
		ENDIF
	ENDIF

CASE 1
	;--- 勝利時 ---
	IF TALENT:88 || TALENT:89
		A = RAND:3
		IF A == 0
			PRINTFORMW 「完全勝利ッス！ 転校生くんの采配、完璧だったッスね♪ ご褒美に、頭撫でてほしいッス！」
		ELSEIF A == 1
			PRINTFORMW 「やったぁ♪ 転校生くん、ハイタッチッス！ ……からの、ぎゅーっ♪ あたしたち、最強ッスね！」
		ELSE
			PRINTFORMW 「ふふん、あたしたちの愛の力に敵うわけないっしょ♪ 転校生くん、一緒に帰って祝杯あげるッスよ！」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「勝った勝った〜♪ ほら、あたしもやればできるっしょ？ 転校生くん、褒めてくれてもいいッスよ？」
		ELSEIF A == 1
			PRINTFORMW 「ふぅ、要領よく勝てたッスね！ 転校生くんのナイスサポートのおかげッスよ、ありがとッス♪」
		ELSE
			PRINTFORMW 「勝利の美酒……じゃなくて、甘いジュースで乾杯したいッスね。転校生くん、奢ってほしいッス〜♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ、勝ててよかったッス。これでやっと図書室に戻って寝られるッスねぇ」
		ELSEIF A == 1
			PRINTFORMW 「お疲れさまッス。頭使ったら急にお腹が減ってきたッスよ……購買いくッスかね」
		ELSE
			PRINTFORMW 「勝敗は兵家の常ッス。無駄な体力を使わずに勝てて何よりッスよ」
		ENDIF
	ENDIF

CASE 2
	;--- 敗北時 ---
	IF TALENT:88 || TALENT:89
		A = RAND:3
		IF A == 0
			PRINTFORMW 「負けちゃったッス……ごめんね、転校生くん。次は絶対リベンジするッスから……ぎゅってして慰めてほしいッス」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……悔しいッスね。でも、転校生くんと一緒に戦えたから、後悔はないッスよ……次は勝つッス！」
		ELSE
			PRINTFORMW 「ふあ……転校生くん、落ち込まないでほしいッス。あたしが膝枕してあげるッスから、元気を出すッスよ」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぇぇ、負けちゃったッス……。手抜きしすぎたッスかねぇ。転校生くん、次は本気でいくッスよ！」
		ELSEIF A == 1
			PRINTFORMW 「惜しかったッスね……！ 転校生くん、反省会は図書室のソファで横になりながらやるッスよ」
		ELSE
			PRINTFORMW 「負けて悔しいって感情、久しぶりに湧いたッスよ。転校生くんと一緒だと、あたしも熱くなっちゃうッスね」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あちゃー、完敗ッスね。ま、省エネできたと思えば儲けものッスかねぇ……すやぁ」
		ELSEIF A == 1
			PRINTFORMW 「相手が一枚上手だったッス。敗因を分析するのも面倒だし、今日はもう寝るッスよ」
		ELSE
			PRINTFORMW 「ふあぁ……負けた分、どっと疲れが出たッス。転校生くん、おんぶして連れて帰ってほしいッス……」
		ENDIF
	ENDIF

CASE 3
	;--- ピンチ時 ---
	IF TALENT:88 || TALENT:89
		A = RAND:3
		IF A == 0
			PRINTFORMW 「くっ……ピンチッスけど！ 転校生くんが隣にいる限り、あたしは絶対に諦めないッスよ！」
		ELSEIF A == 1
			PRINTFORMW 「大丈夫、まだ逆転の手はあるッス！ 転校生くん、あたしを信じて指示を出してほしいッス！」
		ELSE
			PRINTFORMW 「ここが踏ん張りどころッスね……！ 転校生くんのためなら、あたしの底力、見せてやるッス！」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおう、結構削られたッスね……！ でも、転校生くんにカッコ悪いとこ見せられないッスよ！」
		ELSEIF A == 1
			PRINTFORMW 「うひゃぁ、手痛い一撃ッス！ 転校生くん、起死回生の策を頼むッスよ〜！」
		ELSE
			PRINTFORMW 「ふあ……冷や汗出たッス。ここから要領よくひっくり返してやるッスかね♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うへぇ、大ピンチッス……。このまま負けたら怒られるッスかねぇ」
		ELSEIF A == 1
			PRINTFORMW 「ぐぬぬ……相手、容赦ないッスね。なんとか凌ぐッスよ！」
		ELSE
			PRINTFORMW 「省エネモード解除ッス！ ここで倒れたら余計に面倒なことになるッスからね！」
		ENDIF
	ENDIF

CASE 4
	;--- カード使用・必殺技時 ---
	IF TALENT:88 || TALENT:89
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、いくッスよ！ あたしたちの絆の星、輝かせて見せるッス――いっけぇぇ！」
		ELSEIF A == 1
			PRINTFORMW 「この一撃に、転校生くんへの想いを全部乗せるッス！ くらいなさいッス〜！」
		ELSE
			PRINTFORMW 「星降る夜空の奇跡、見せてあげるッス！ フィニッシュッスよ、転校生くん♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「秘策炸裂ッス！ 転校生くん直伝のスペシャルコンボ、受けてみるッスよ〜♪」
		ELSEIF A == 1
			PRINTFORMW 「あたしのとっておき、見せてあげるッス！ 一気に決着をつけるッスよ！」
		ELSE
			PRINTFORMW 「要領よく急所を突くッス！ このカードで逆転満塁ホームランッスよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「このカードで一気に決めるッス！ 省エネフィニッシュッスよ♪」
		ELSEIF A == 1
			PRINTFORMW 「手早く片付けるッスよー！ 切り札発動ッス！」
		ELSE
			PRINTFORMW 「これで終わりにするッス！ 早く座って休ませてほしいッスよ〜！」
		ENDIF
	ENDIF
ENDSELECT
RETURN 1


;==================================================
; 12. 無自覚処女喪失
;==================================================
@CHAR_UNAWARE_VIRGIN_70
IF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あれ？ シーツに血が……？ あたし、いつの間にか破れちゃってたんスかね……」
		PRINTFORMW 「転校生くんに、ちゃんと最初をあげたかったのに……ごめんね、転校生くん……」
	ELSEIF A == 1
		PRINTFORMW 「……ん？ 痛くないッスけど……これ、破瓜の血ッスよね……」
		PRINTFORMW 「昔、自転車で転んだときかなぁ……。でも、あたしの心の中の初めては、全部転校生くんのものッスよ」
	ELSE
		PRINTFORMW 「……うぅ、気づかないうちに処女なくなってたなんて、あたしらしいといえばあたしらしいッスけど……」
		PRINTFORMW 「転校生くん……幻滅しないでほしいッス……。ぎゅってして、安心させてほしいッスよぉ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……ん？ なんだか血が出てるッスね。どこかで擦りむいたッスかね……？」
		PRINTFORMW 「あ、処女膜ってやつッスか。激しく動いたときに自然に切れちゃったんスかねぇ……痛くなくてよかったッス」
	ELSEIF A == 1
		PRINTFORMW 「おやぁ……？ 知らない間に膜が破れてたみたいッスね。全然気づかなかったッスよ」
		PRINTFORMW 「まあ、形だけのものッスからね。気にしても仕方ないッス、すやぁ……」
	ELSE
		PRINTFORMW 「ふあぁ……処女膜消失事件ッスね。いつ無くなったのかサッパリ見当がつかないッスよ」
		PRINTFORMW 「転校生くん、そんな不思議そうな顔で見ないでほしいッスよ。人体の神秘ッス〜」
	ENDIF
ENDIF
RETURN 0

@TRAIN_MESSAGE_UNAWARE_VIRGIN_70
RETURN 0


;==================================================
; 13. 散歩 (COM310)
;==================================================
@COM310_K70
IF TFLAG:18 >= 0	; 成功（通常）
	IF TALENT:153 || TALENT:85	; 【恋人】/【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんとお散歩ッスね♪ 歩くのは疲れるッスけど……手ぇ繋いでくれるならどこまでも付き合うッスよ」
		ELSEIF A == 1
			PRINTFORMW 「いいお天気ッスねぇ〜。転校生くん、あのベンチでちょっと休憩するッス♪ 膝枕してあげるッスよ」
		ELSE
			PRINTFORMW 「ふふっ、ふたりで並んで歩いてると、通りすがりの人にカップルだと思われてるっしょ？ 嬉しいッスねぇ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……散歩とか、省エネ主義のあたしに一番向いてないアクティビティッスよ〜」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん、歩くペース早いッス！ もっとのんびり、カメさんペースで進むッスよ」
		ELSE
			PRINTFORMW 「あそこに野良猫がいるッスねぇ。うちのサチエに似てるッス……ちょっと撫でていくッスかね」
		ENDIF
	ENDIF
ELSE	; 失敗
	IF TALENT:153 || TALENT:85
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おおうっ!? 急に雨が降ってきたッス……！ 転校生くん、雨宿りするッス！ ぎゅってくっつくッスよ！」
		ELSEIF A == 1
			PRINTFORMW 「いたたた……新しい靴だったから、靴擦れしちゃったッス……。転校生くん、おんぶしてほしいッス〜♪」
		ELSE
			PRINTFORMW 「わわっ、石につまずいたッス……！ ……ふぅ、転校生くんに抱き留めてもらって助かったッス、ドキドキしたぁ」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うへぇ……急な土砂降りッス。だから散歩なんて行きたくなかったんスよぉ……」
		ELSEIF A == 1
			PRINTFORMW 「足が棒になったッス……もう一歩も歩けないッスよ。ここで野宿するッス、すやぁ……」
		ELSE
			PRINTFORMW 「道に迷ったッスかね……？ 散歩で遭難とか、笑えない冗談ッスよ、転校生くん」
		ENDIF
	ENDIF
ENDIF
RETURN 1
"""

with open('scratch/part2_hotori_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(part2_code)
print('Part 2 saved to scratch/part2_hotori_utf8.txt')
