# -*- coding: utf-8 -*-
import os

content = '''@IS_HATED_FEELING_PLEASURE(ARG = -1)
#FUNCTION
;============================================================
; 嫌悪状態において、感覚・技巧・欲情上昇により
; 「意思に反して身体が感じてしまっているか」を判定する関数
; 地の文（TRAIN_MESSAGE_HATED）および口上（KOJO_HATED_COM_K）の双方で使用可能
;============================================================
SIF ARG < 0
	ARG = SELECTCOM

; 既に絶頂に達している、または快感上昇（CUP）が大きい場合（即座に有効）
SIF NOWEX:0 || NOWEX:1 || NOWEX:2 || NOWEX:3
	RETURNF 1
SIF CUP:0 >= 1000 || CUP:1 >= 1000 || CUP:2 >= 1000 || CUP:14 >= 1000
	RETURNF 1

; コマンドごとの感覚・技巧・欲情判定（地の文および口上の双方で判定可能）
SELECTCASE ARG
	CASE 0	;愛撫（C・B）
		SIF ABL:TARGET:3 >= 3 || ABL:TARGET:14 >= 3 || ABL:PLAYER:2 >= 3
			RETURNF 1
		SIF (ABL:TARGET:3 + ABL:PLAYER:2 >= 4) || (ABL:TARGET:14 + ABL:PLAYER:2 >= 4)
			RETURNF 1
		SIF PALAM:TARGET:5 >= 3000 && (ABL:TARGET:3 >= 2 || ABL:TARGET:14 >= 2 || ABL:PLAYER:2 >= 2)
			RETURNF 1
	CASE 1	;クンニ（C）
		SIF ABL:TARGET:3 >= 3 || ABL:PLAYER:2 >= 3
			RETURNF 1
		SIF ABL:TARGET:3 + ABL:PLAYER:2 >= 4
			RETURNF 1
		SIF PALAM:TARGET:5 >= 3000 && (ABL:TARGET:3 >= 2 || ABL:PLAYER:2 >= 2)
			RETURNF 1
	CASE 5	;胸愛撫（B）
		SIF ABL:TARGET:14 >= 3 || ABL:PLAYER:2 >= 3
			RETURNF 1
		SIF ABL:TARGET:14 + ABL:PLAYER:2 >= 4
			RETURNF 1
		SIF PALAM:TARGET:5 >= 3000 && (ABL:TARGET:14 >= 2 || ABL:PLAYER:2 >= 2)
			RETURNF 1
	CASE 8	;指挿入れ（V）
		SIF ABL:TARGET:4 >= 3 || ABL:PLAYER:2 >= 3
			RETURNF 1
		SIF ABL:TARGET:4 + ABL:PLAYER:2 >= 4
			RETURNF 1
		SIF PALAM:TARGET:5 >= 3000 && (ABL:TARGET:4 >= 2 || ABL:PLAYER:2 >= 2)
			RETURNF 1
	CASE 4, 191	;フェラする・手淫する（ターゲットのペニス＝C感覚）
		SIF ABL:TARGET:3 >= 3 || ABL:PLAYER:2 >= 3
			RETURNF 1
		SIF ABL:TARGET:3 + ABL:PLAYER:2 >= 4
			RETURNF 1
		SIF PALAM:TARGET:5 >= 3000 && (ABL:TARGET:3 >= 2 || ABL:PLAYER:2 >= 2)
			RETURNF 1
ENDSELECT

RETURNF 0


@TRAIN_MESSAGE_HATED
;============================================================
; 嫌悪状態（好感度-100以下）用の地の文
; 通常の甘い・受動的な地の文を遮断し、冷淡・嫌悪・意思に反する快感を描写する
;============================================================
SELECTCASE SELECTCOM
;-----------------------------------------------------------
; 会話
;-----------------------------------------------------------
CASE 301
	IF RAND:3 == 0
		PRINTFORMW %CALLNAME:PLAYER%は努めて穏やかに語りかけるが、%CALLNAME:TARGET%は冷淡な眼差しを向け、最低限の短文で機械的に会話を打ち切った…
	ELSEIF RAND:2 == 0
		PRINTFORMW %CALLNAME:PLAYER%が口を開くが、%CALLNAME:TARGET%は吐き気を催すかのように耳を塞ぎ、重苦しい沈黙が二人の間に落ちた…
	ELSE
		PRINTFORMW %CALLNAME:PLAYER%は世間話を試みるが、%CALLNAME:TARGET%は憎悪を込めた瞳で睨みつけるばかりで、一切応じる気配がない…
	ENDIF

;-----------------------------------------------------------
; スキンシップ
;-----------------------------------------------------------
CASE 303
	IF RAND:3 == 0
		PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%に触れようとすると、指先が触れ合う寸前で%CALLNAME:TARGET%は全身を強張らせ、鳥肌を立てて後退った…
	ELSEIF RAND:2 == 0
		PRINTFORMW %CALLNAME:PLAYER%の手が触れると、%CALLNAME:TARGET%はまるで汚らわしいものに触れられたかのように身震いし、露骨に嫌悪して身を引いた…
	ELSE
		PRINTFORMW %CALLNAME:PLAYER%が距離を縮めようとした瞬間、%CALLNAME:TARGET%は凍てつくような拒絶の視線を向け、激しい敵意を剥き出しにして警戒した…
	ENDIF

;-----------------------------------------------------------
; 甘い言葉
;-----------------------------------------------------------
CASE 311
	IF RAND:3 == 0
		PRINTFORMW %CALLNAME:TARGET%は冷ややかな眼差しで%CALLNAME:PLAYER%を見下ろし、紡がれた言葉に嫌悪に歪んだ嘲笑を返した…
	ELSEIF RAND:2 == 0
		PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%に甘い言葉を囁くが、%CALLNAME:TARGET%は虫酸が走るのを堪えるように奥歯を噛み締め、冷酷に睨みつけている…
	ELSE
		PRINTFORMW %CALLNAME:PLAYER%が熱っぽく語りかけるも、%CALLNAME:TARGET%は憐れみと嫌悪が混ざった溜息を吐き、微動だにせず聞き流した…
	ENDIF

;-----------------------------------------------------------
; 愛撫
;-----------------------------------------------------------
CASE 0
	IF IS_HATED_FEELING_PLEASURE(0)
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が巧みに指を這わせると、%CALLNAME:TARGET%は憎悪の言葉を発することもできず、意に反して甘い吐息を漏らしてしまう…
			PRINTFORMW 心では激しく拒絶しながらも、敏感になった身体は快楽に抗えず、ひくひくと肌を震わせて熱を帯びさせている…
		ELSEIF RAND:2 == 0
			PRINTFORMW 執拗な愛撫に曝され、%CALLNAME:TARGET%は憎々しげに唇を噛み締めながら、不本意に熱く蠢く身体を必死に抑え込もうとしている…
			PRINTFORMW 嫌悪に歪む瞳とは裏腹に、触れられる肌は艶やかに紅潮し、指先の刺激に甘い震えを返してしまう…
		ELSE
			PRINTFORMW %CALLNAME:TARGET%は全身を強張らせて抵抗しようとするが、与えられる快楽の波に抗えず、悔しげに震える息を吐き出した…
			PRINTFORMW 憎悪に燃える意識を嘲笑うかのように、身体は快感に押し流され、甘やかな反応を晒してしまっている…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%の肌に手を伸ばすが、%CALLNAME:TARGET%は屈辱と憎悪に奥歯を噛み締め、頑なに全身を強張らせて拒絶している…
		ELSEIF RAND:2 == 0
			PRINTFORMW %CALLNAME:PLAYER%の手が触れるたび、%CALLNAME:TARGET%は汚らわしい汚物を見るかのような目つきで睨みつけ、激しい身震いと共に身を縮めた…
		ELSE
			PRINTFORMW %CALLNAME:TARGET%は石のように冷たく硬直し、%CALLNAME:PLAYER%の愛撫を激しい嫌悪と敵意に満ちた視線で睨み据えている…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; クンニ
;-----------------------------------------------------------
CASE 1
	IF IS_HATED_FEELING_PLEASURE(1)
		IF RAND:3 == 0
			PRINTFORMW 巧妙な舌使いで秘部を刺激されると、%CALLNAME:TARGET%は屈辱に顔を歪めながら、熱を帯びた吐息を必死に押し殺した…
			PRINTFORMW 「触るな」と罵倒しようとするものの、意に反して溢れ出す蜜と痙攣が、身体の快感を物語ってしまっている…
		ELSEIF RAND:2 == 0
			PRINTFORMW 濡れた舌が敏感な突起を絡め取るたび、%CALLNAME:TARGET%は憎悪の涙を浮かべながら、背筋を弓なりに反らして震えた…
			PRINTFORMW 心は激しい拒絶に叫んでいるにも拘わらず、秘唇は熱く蠢き、貪るような舌の熱に溺れかけている…
		ELSE
			PRINTFORMW %CALLNAME:TARGET%はシーツをきつく握りしめ、溢れる快感を否定するように首を振るが、漏れ出る甘い息を止められない…
			PRINTFORMW 嫌悪する相手の舌に身体を蕩かされる屈辱に打ち震えながら、敏感な急所は震えを繰り返している…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が股間に顔を寄せると、%CALLNAME:TARGET%は耐え難い屈辱に顔を歪め、爪が食い込むほどシーツを握りしめて冷たい軽蔑の視線を向けた…
		ELSEIF RAND:2 == 0
			PRINTFORMW %CALLNAME:TARGET%は両脚を固く閉じようと抵抗し、強引に舐め吸われる感触に吐き気を催すかのように顔を背けた…
		ELSE
			PRINTFORMW 秘部を弄ばれながらも、%CALLNAME:TARGET%の瞳には凍りつくような憎悪のみが宿り、一切の感情を殺して侮蔑の視線を注いでいる…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; 胸愛撫
;-----------------------------------------------------------
CASE 5
	IF IS_HATED_FEELING_PLEASURE(5)
		IF RAND:3 == 0
			PRINTFORMW 熟練の手つきで先端を摘み上げられると、%CALLNAME:TARGET%は全身をびくんと跳ね上げ、屈辱に濡れた瞳で睨み据えた…
			PRINTFORMW 頭では拒絶しているにも拘わらず、高まる感覚に抗えない胸の尖りは、恥ずかしく熱く尖り立っている…
		ELSEIF RAND:2 == 0
			PRINTFORMW %CALLNAME:PLAYER%の指が胸を弄るたび、%CALLNAME:TARGET%は憎悪に満ちた呻きを漏らしながらも、敏感に跳ねる身体を止められない…
			PRINTFORMW 触られることへの嫌悪と、身体が勝手に貪ってしまう快感の落差に、%CALLNAME:TARGET%は唇を噛み締めて悔し涙を滲ませた…
		ELSE
			PRINTFORMW 柔らかな胸肉を揉み解され、%CALLNAME:TARGET%は不本意な熱気に息を乱し、羞恥と怒りに顔を紅潮させた…
			PRINTFORMW 敵意に満ちた心とは裏腹に、熱く滾る胸元は快楽の刺激に敏感に反応し、甘い震えを伝えている…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が胸に触れると、%CALLNAME:TARGET%は生理的な嫌悪に顔を歪め、触れられた場所を払いのけるように身を捩った…
		ELSEIF RAND:2 == 0
			PRINTFORMW %CALLNAME:TARGET%は自らの腕で胸を強固に庇い、近づく%CALLNAME:PLAYER%の手を憎悪のこもった鋭い眼光で射抜いた…
		ELSE
			PRINTFORMW 胸をまさぐられながらも%CALLNAME:TARGET%は冷徹に息を殺し、ただただ軽蔑と敵意を込めた瞳で%CALLNAME:PLAYER%を見下ろしている…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; 指挿入れ
;-----------------------------------------------------------
CASE 8
	IF IS_HATED_FEELING_PLEASURE(8)
		IF RAND:3 == 0
			PRINTFORMW 執拗に蠢く指が最奥を抉り上げると、%CALLNAME:TARGET%は屈辱の悲鳴を漏らすまいと必死に堪えるが、不意に沸き立つ熱気に喘ぎ声を漏らしてしまう…
			PRINTFORMW 激しい拒絶の意志に反して肉壁は熱く吸い付き、歓びを貪るかのように蠢く自身の肉体に耐え難い屈辱を覚えている…
		ELSEIF RAND:2 == 0
			PRINTFORMW 胎内を掻き回される感触に、%CALLNAME:TARGET%は激しい憎悪を瞳に宿しながらも、腰をビクビクと震わせて快楽の波に呑まれかける…
			PRINTFORMW 敵意で満ちた心とは裏腹に、溢れ出る愛液が指を濡らし、本能のままに蠢く身体に絶望の呻きを漏らした…
		ELSE
			PRINTFORMW 内部の急所を的確に突かれ、%CALLNAME:TARGET%は激しく首を振って否定するが、漏れ出る吐息は甘く蕩けてしまっている…
			PRINTFORMW 憎むべき相手の指に悦ばされる屈辱に打ち震え、奥歯が砕けんばかりに噛み締めながら、身体は快楽に翻弄されている…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が秘部に指を押し込もうとすると、%CALLNAME:TARGET%は強張らせた身体を強引に閉ざし、殺意を込めた冷酷な眼差しで睨み据えた…
		ELSEIF RAND:2 == 0
			PRINTFORMW 侵入してくる指の感触に%CALLNAME:TARGET%は吐き気と激痛を覚えたように顔を歪め、憎悪と軽蔑をむき出しにして身をよじった…
		ELSE
			PRINTFORMW %CALLNAME:TARGET%は鉄のように固く身体を閉ざし、無機質な氷のような敵意を瞳に湛えて、無言で指の侵入を拒んでいる…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; フェラする（プレイヤーがふたなりターゲットの男根に奉仕）
;-----------------------------------------------------------
CASE 4
	IF IS_HATED_FEELING_PLEASURE(4)
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%のペニスを口に含み、舌先で敏感な先端を舐め回すと、%CALLNAME:TARGET%は耐え難い屈辱に顔を歪めながらも、不本意に熱く硬度を増す男根に息を呑んだ…
			PRINTFORMW 憎悪に満ちた心に反して肉棒はびくんと跳ね上がり、先走り汁を滲ませながら熱狂的な快感に脈打っている…
		ELSEIF RAND:2 == 0
			PRINTFORMW 温かな口腔に包まれ丹念に吸い上げられるたび、%CALLNAME:TARGET%はシーツを爪が食い込むほど握り締め、屈辱の呻き声を漏らした…
			PRINTFORMW 激しい拒絶を叫ぼうとする唇から漏れ出るのは甘く乱れた吐息ばかりで、男らしい怒張を晒す自身の肉体に涙を滲ませている…
		ELSE
			PRINTFORMW 口腔と舌の絶妙な締め付けに晒され、%CALLNAME:TARGET%は頭を振って快感を否定しようとするが、腰が勝手に快楽を求めて跳ねてしまう…
			PRINTFORMW 憎むべき相手の口に歓びを与えられている事実に絶望しながら、敏感な男根は恥ずかしく脈打ち続けている…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%の男根に口を寄せると、%CALLNAME:TARGET%は激しい嫌悪と吐き気に顔を歪め、汚物を見るかのような冷酷な瞳で見下ろした…
		ELSEIF RAND:2 == 0
			PRINTFORMW 咥え込まれる感触に%CALLNAME:TARGET%は生理的な嫌悪感を剥き出しにし、頭を無理やり押しのけようと激しく身を引いた…
		ELSE
			PRINTFORMW %CALLNAME:TARGET%は冷徹な憎悪を湛えた視線を落とし、不快極まりない行為を一切の感情を殺した氷の眼差しで睨み据えている…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; 手淫する（プレイヤーがふたなりターゲットの男根に奉仕）
;-----------------------------------------------------------
CASE 191
	IF IS_HATED_FEELING_PLEASURE(191)
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%のペニスを握り、巧みな手つきで扱き上げると、%CALLNAME:TARGET%は憎悪に満ちた呻きを漏らしながらも、熱く跳ねる男根の感触に全身を震わせた…
			PRINTFORMW 触られるだけで吐き気がするはずの手のひらから伝わる快感に抗えず、竿はびくびくと脈打って熱い快楽を貪ってしまっている…
		ELSEIF RAND:2 == 0
			PRINTFORMW 敏感な雁首を指先で擦り上げられると、%CALLNAME:TARGET%は屈辱に唇を噛み締め、不意に漏れそうになる嬌声を必死に喉の奥で押し殺した…
			PRINTFORMW 心は激しく拒絶しているにも拘わらず、男根は猛々しく反り立ち、意に反して歓びを露わにしている…
		ELSE
			PRINTFORMW %CALLNAME:PLAYER%の執拗なストロークに晒され、%CALLNAME:TARGET%は敵意と羞恥の入り混じった瞳を歪め、荒い呼吸を乱した…
			PRINTFORMW 憎むべき相手の手によって悦ばされる耐え難い恥辱に打ち震えながら、先端からは悔し涙のように先走りが溢れ出している…
		ENDIF
	ELSE
		IF RAND:3 == 0
			PRINTFORMW %CALLNAME:PLAYER%が%CALLNAME:TARGET%のペニスを握り込むと、%CALLNAME:TARGET%は鳥肌を立てて全身を強張らせ、激しい嫌悪の瞳でその手を睨み据えた…
		ELSEIF RAND:2 == 0
			PRINTFORMW %CALLNAME:TARGET%は触れてくる%CALLNAME:PLAYER%の手を払いのけようと身を捩り、汚物を見るかのような冷淡な眼差しで睨みつけた…
		ELSE
			PRINTFORMW 扱き上げられる感触に一切応じることなく、%CALLNAME:TARGET%は冷酷な沈黙を保ち、氷のような敵意を込めた瞳で%CALLNAME:PLAYER%を射抜いている…
		ENDIF
	ENDIF

;-----------------------------------------------------------
; その他のコマンド全般
;-----------------------------------------------------------
CASEELSE
	IF RAND:3 == 0
		PRINTFORMW %CALLNAME:PLAYER%が行為を及ぼそうとしても、%CALLNAME:TARGET%は氷のように冷淡な態度を崩さず、憎悪と軽蔑の視線で身を強張らせている…
	ELSEIF RAND:2 == 0
		PRINTFORMW %CALLNAME:TARGET%は露骨に顔を背け、触れられることすら耐え難いといった様子で、凍てつく沈黙のうちに敵意を滾らせている…
	ELSE
		PRINTFORMW %CALLNAME:PLAYER%の行動を無機質な瞳で見据えながら、%CALLNAME:TARGET%は微動だにせず、ただ底知れぬ嫌悪の眼差しを注ぎ続けている…
	ENDIF
ENDSELECT
RETURN 1
'''

norm = content.strip().replace('\r\n', '\n').replace('\n', '\r\n') + '\r\n'
with open('ERB/TRAIN_MESSAGE_HATED_嫌悪地の文.ERB', 'wb') as f:
    f.write(norm.encode('cp932'))
print('SUCCESS_WRITTEN_TRAIN_MSG')
