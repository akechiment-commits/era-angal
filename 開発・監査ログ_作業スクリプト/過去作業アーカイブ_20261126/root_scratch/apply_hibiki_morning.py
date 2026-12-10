# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: SELF_KOJO_ADD_K71 朝・日常・スキンシップブロック適用スクリプト
"""
import glob
import re

morning_body = """@SELF_KOJO_ADD_K71
; （2026-10-29変更）: 旧 SELF_KOJO_K には組み込まない。
; 各キャラの独立ファイル CHAR_NN_名前_新設.ERB の @SELF_KOJO_ADD_K{n} に
; この部分を一式置き、EVENT_K の @SELF_KOJO が対象IDを振り分けて呼ぶ。

;--- イベント: 朝キス (TFLAG:13 == 19) ---
; ※ 状況: 朝起きた彼女からのキス。
IF TFLAG:13 == 19
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちゅっ……♪ おはよ、転校生くん。朝一番のキス、プレゼントだっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、まだ眠そうっちね？ キスで起こしてあげたんだから、シャキッとしてっちよ♪」
		ELSE
			PRINTFORMW 「ん……ちゅ……っ。えへへ、転校生くんの寝顔、可愛くて我慢できなかったっち♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん！ えへへ、朝からキスなんてちょっと照れちゃうっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ん、ちゅっ……♪ ふふ、これで今日も一日、お互い頑張れるっちね！」
		ELSE
			PRINTFORMW 「朝の挨拶代わりのキスだっち♪ 転校生くん、顔赤くなってるっちよ～？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ、ちゅ……♪ 朝からこんなに熱いキスされたら、うち、溶けちゃいそうだっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、もっと深くしてほしいっちか？ 朝練サボってイチャイチャしちゃうっち……？」
		ELSE
			PRINTFORMW 「んん……っ、ちゅっ……♪ 転校生くんの息、すごく甘くて頭がぽわぽわするっち……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ……！？ お、おはよっち……！ 急にキスしてくるなんて反則だっちよ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ん……っ！ もー、朝から何するっちか……！ 顔が熱くなっちゃったっちよ……」
		ELSE
			PRINTFORMW 「お、おはよう……っち。朝の挨拶にしては、ちょっと刺激が強すぎるっちよ……！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝フェラ（騎乗） (TFLAG:13 == 3) ---
IF TFLAG:13 == 3
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、おはよっち、転校生くん♪ 朝から元気な君のお世話、うちがしてあげるっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、転校生くんの寝起きの顔、すっごく可愛いっちよ……ん、じっとしててっちね♪」
		ELSE
			PRINTFORMW 「朝一番からこんなに愛し合えるなんて……うち、本当に幸せ者だっち……♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん！ えへへ、朝からいたずらしたくなっちゃったんだっち♪」
		ELSEIF A == 1
			PRINTFORMW 「んむ……っ。ふふ、転校生くんが気持ちよさそうにしてくれると、うちも嬉しいっちよ♪」
		ELSE
			PRINTFORMW 「朝練前のいいウォーミングアップだっちね♪ 転校生くん、力抜いててっち♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……っ♪ 朝からこんなに硬くして……転校生くん、我慢できないっちか……？♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、口の中いっぱいにしてあげるっちね……♪ んく、じゅる……っ♪」
		ELSE
			PRINTFORMW 「あは……っ、すっごくいい味だっち♪ 朝からたっぷりごちそうさまだっちね……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝フェラ（通常） (TFLAG:13 == 87) ---
IF TFLAG:13 == 87
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……っ。おはよっち、転校生くん。うちの奉仕で気持ちよく目覚めてっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝から君を独り占めできるの、最高の時間だっちよ……んむ……っ♪」
		ELSE
			PRINTFORMW 「ほら、もっと腰浮かせていいっちよ？ うちが手取り足取り可愛がってあげるっち♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ 朝からこんなことするの、ちょっとドキドキしちゃうっちね……んっ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、転校生くんの息が荒くなっていくの、すぐわかるっちよ♪」
		ELSE
			PRINTFORMW 「朝の特別サービスだっち！ 転校生くん、気持ちいいっちか……？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んく……っ、じゅ……♪ 朝からこんなに熱いなんて、たまんないっちねぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、もっと激しく吸い上げちゃうっちよ？ 全部うちに出してっち……♪」
		ELSE
			PRINTFORMW 「んむ……っ！ 朝から転校生くんのエキス、いっぱい味わわせてっちね……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝パイズリ (TFLAG:13 == 8) ---
IF TFLAG:13 == 8
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん♪ うちの胸、筋肉質だけど……ぎゅーって挟んであげるっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、胸に顔埋めて甘える転校生くん、すっごく愛おしいっち……よしよしだっち♪」
		ELSE
			PRINTFORMW 「んっ……擦れると、うちまでじんじんしてきちゃうっち……転校生くん、あったかいっちね♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ うちの胸で挟んでほしいっち？ えへへ、任せてっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「んしょ……っ、ちゃんと挟めてるっちか？ 転校生くんが喜んでくれるなら嬉しいっち！」
		ELSE
			PRINTFORMW 「ふふっ、朝からスキンシップ全開だっちね！ 転校生くん、照れてるっち～？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……っ、胸の谷間にすっぽり収まっちゃったっちね♪ ほら、動かしちゃうっちよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……っ！ 擦れ合うたびに先っぽが尖って……うちもすっごく感じちゃうっち……♪」
		ELSE
			PRINTFORMW 「ふふっ、うちの胸で朝からイッちゃいそうっちか？ いいよ、たっぷり挟んであげるっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝セックス (TFLAG:13 == 9) ---
IF TFLAG:13 == 9
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……♪ おはよ、転校生くん……朝の光の中で繋がれるの、すごく幸せだっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝から激しいんだから……っ。でも、うちも転校生くんを感じられて嬉しいっちよ……♪」
		ELSE
			PRINTFORMW 「んっ……ちゅ……っ。大好きだっちよ、転校生くん……今日も一日、ずっと一緒だっちね♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはっ……朝からそんなに求められちゃうと、遅刻しちゃいそうだっち……んっ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、転校生くんの温もり、体いっぱいに染み込んでくるっち……あったかいっちね♪」
		ELSE
			PRINTFORMW 「んんっ……！ 転校生くん、朝から元気いっぱいすぎだっちよ～……でも、好きだっち♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あんっ……♪ 朝からこんなに奥まで突かれちゃうなんて……たまんないっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、目覚めの運動には刺激的すぎるっち……もっと、いっぱい突いてっち……♪」
		ELSE
			PRINTFORMW 「んぎゅっ……！ 朝から頭が真っ白になっちゃうっち……転校生くん、すごすぎだっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝セックス（主導） (TFLAG:13 == 103) ---
IF TFLAG:13 == 103
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、今日はお姉さんなうちからリードしてあげるっち♪ 転校生くん、力抜いててっちね……んっ♪」
		ELSEIF A == 1
			PRINTFORMW 「ほら、うちの腰の動き……気持ちいいっちか？ 転校生くんのこと、いっぱい満たしてあげるっちよ♪」
		ELSE
			PRINTFORMW 「んあぁっ……♪ 繋がったままぎゅーってするの、最高にあったかいっちね……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、朝からうちが上に乗っちゃったっち♪ 転校生くん、驚いたっちか？」
		ELSEIF A == 1
			PRINTFORMW 「んしょ……っ、手取り足取り教えてあげるっちから、じっとしててっちね♪」
		ELSE
			PRINTFORMW 「ふふん、水泳部部長のスタミナ、舐めちゃダメだっちよ～？ ほら、動かすっちね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはぁ……っ♪ 転校生くんの上で腰振るの、すっごく気持ちいいっち……止まんないっちよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ、ふふ……♪ うちが全部搾り取ってあげるっちから、ベッドに縛り付けられててっちね……♪」
		ELSE
			PRINTFORMW 「あんっ、あんっ……♪ 朝からこんなに乱れちゃうなんて、転校生くんのせいだっちよ……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝手コキ (TFLAG:13 == 10) ---
IF TFLAG:13 == 10
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん♪ 朝のむずむず、うちの手で綺麗にスッキリさせてあげるっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、うちの手の中でどんどん熱くなっていくっち……可愛いっちねぇ♪」
		ELSE
			PRINTFORMW 「ん、ビクッとしたっち？ えへへ、気持ちいいところ、ちゃんと分かってるっちよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ 朝からこんなに硬くして……うちの手で優しく扱いてあげるっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、転校生くんのここ、すっかりうちの手に馴染んじゃってるっちね！」
		ELSE
			PRINTFORMW 「朝の手入れだっち♪ 転校生くん、気持ちよかったら声出していいっちよ？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……っ、すっごく硬いっち♪ ほら、先っぽから蜜がいっぱい溢れてきちゃってるっちよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、このスピードはどうっちか？ 朝からドピュッて飛ばしちゃっていいっちよ……♪」
		ELSE
			PRINTFORMW 「んっ、びくびく跳ねて……可愛いっちねぇ♪ 手加減なしでイカせてあげるっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝手コキ（主導） (TFLAG:13 == 86) ---
IF TFLAG:13 == 86
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ほーら、朝だっちよ！ 寝ぼけてる転校生くんを、うちの手で無理やり起こしちゃうっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、うちの手に逆らおうったって無駄だっちよ♪ ほら、素直に気持ちよくなってっちね♪」
		ELSE
			PRINTFORMW 「ん、可愛い声が出たっち♪ 転校生くんのお世話をするの、うちの毎朝の日課だっちよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、手取り足取りリードしてあげるっち！ 転校生くん、降参っちか～？」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、姉御肌なうちのテクニック、たっぷり味わってっちね♪」
		ELSE
			PRINTFORMW 「朝から元気な証拠だっち！ ほらほら、我慢しないでスッキリしちゃってっちよ！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……っ、握り締めてシゴくたびにピクピクしちゃって……すっごく素直だっちねぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、逃がさないっちよ？ うちの手の中で、朝一番の濃いのを出し切ってっち……♪」
		ELSE
			PRINTFORMW 「んっ、もう限界っちか？ いいよ、うちの手に思いっきりぶちまけてっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝主導1 (TFLAG:13 == 88) ---
IF TFLAG:13 == 88
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん♪ ほら、ベッドの上でゴロゴロしてないで、うちと抱き合うっち！」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、上に乗っかっちゃったっち♪ 転校生くんの温もり、朝一番にチャージ完了だっちね！」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんが起きてくるのをずっと待ってたんだっちよ。ぎゅーってしてっち♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよーっち！ 朝からスキンシップ、いっぱいいくっちよー！」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、起きないとお布団剥ぎ取っちゃうっちよ？ ほらほら、起きた起きた！」
		ELSE
			PRINTFORMW 「えへへ、転校生くんの隣、すっごく居心地いいっちね♪ もうちょっとだけこうしてようっち！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……っ、朝から転校生くんの匂いに包まれて、体がうずうずしちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝一番からうちをお腹いっぱいに満たしてっちね……♪」
		ELSE
			PRINTFORMW 「んっ……朝からこんなに絡み合っちゃって……今日も一日、溶けちゃいそうだっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝主導2 (TFLAG:13 == 89) ---
IF TFLAG:13 == 89
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちゅっ。おはよ、転校生くん♪ うちの腕から逃げられると思わないでっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、転校生くんをぎゅーって抱きしめながら迎える朝、最高に幸せだっちよ♪」
		ELSE
			PRINTFORMW 「ほら、うちの胸に顔埋めていいっちよ？ 転校生くんの甘えん坊なところ、大好きだっち♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ 転校生くん、寝癖ついてるっちよ～？ ふふ、直してあげるっち！」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、朝からイチャイチャするの、日課になってきちゃったっちね♪」
		ELSE
			PRINTFORMW 「ふふん、お姉さんなうちがしっかり起こしてあげたっち！ 感謝してっちね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ♪ 朝からこんなに熱くなっちゃって、転校生くんもすけべさんだっちねぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝練サボって、ずっとこうして抱き合っていたいっち……♪」
		ELSE
			PRINTFORMW 「あは……っ、体が擦れ合うだけでビクビクしちゃうっち……たまんないっちね……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝添い寝 (TFLAG:13 == 83) ---
IF TFLAG:13 == 83
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……すぅ……転校生くん……？ えへへ、あったかいっち……もうちょっとだけこのままでいようっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふぁ～……っ。転校生くんの腕枕、すっごく心地いいっち……二度寝しちゃいそうだっちね……」
		ELSE
			PRINTFORMW 「おはよう、転校生くん♪ ぎゅーってしながら迎える朝、一番のお気に入りだっちよ……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぅ……おはよっち。転校生くんが隣にいると、布団から出られなくなっちゃうっちね……」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、一緒にゴロゴロするの幸せだっち♪ あと5分だけ、添い寝してっち？」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんの寝顔、ずっと見てても飽きないっちよ～♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ♪ 布団の中で肌が触れ合って……朝からムラムラしてきちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、添い寝だけで済むと思ってるっちか？ ほら、足絡めちゃうっちよ……♪」
		ELSE
			PRINTFORMW 「あは……っ、転校生くんの体温、熱くて気持ちいいっち……もっと密着してっち……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ふわぁ……。あれ、転校生くん……！？ な、なんで一緒に寝てるっちか……っ！？」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……あったかくてつい二度寝しちゃったっち……。は、早く起きなきゃだっち！」
		ELSE
			PRINTFORMW 「お、おはよっち……。ちょっと距離近すぎないっちか……？ 照れちゃうっちよ……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝起こし (TFLAG:13 == 84) ---
IF TFLAG:13 == 84
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ほらほら、転校生くん！ 朝だっちよー！ 起きないとキスで窒息させちゃうっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「おーきーてーっち♪ ふふ、可愛い寝顔だけど、そろそろ時間だっちよ！」
		ELSE
			PRINTFORMW 「ん、目覚めたっちね？ おはよ、転校生くん♪ 今日も大好きな君のために朝ご飯作ったっちよ！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん！ さぁさぁ、シャキッと起きて顔洗ってくるっち！」
		ELSEIF A == 1
			PRINTFORMW 「起きないとくすぐっちゃうっちよ～？ こちょこちょこちょ～！ あはは、起きた起きた！」
		ELSE
			PRINTFORMW 「ふふっ、水泳部仕込みのモーニングコールだっち！ 今日も元気いっぱいスタートするっちよ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、朝からこんな格好で起こしに来ちゃったっち♪ 転校生くん、目が冴えたっちか……？♪」
		ELSEIF A == 1
			PRINTFORMW 「ほら、早く起きないと……うちがベッドに潜り込んでイタズラしちゃうっちよ……♪」
		ELSE
			PRINTFORMW 「あは……っ、起きた途端にそんな目で見て……朝から元気いっぱいだっちねぇ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ほら、転校生くん！ いつまで寝てるっちか！ 遅刻しちゃうっちよ！」
		ELSEIF A == 1
			PRINTFORMW 「朝だっちよー！ 布団剥ぎ取っちゃうからね！ ほら、一、二、の、三！」
		ELSE
			PRINTFORMW 「おはよっち！ 朝練行かないにしても、朝ご飯はちゃんと食べるっちよ！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝挨拶 (TFLAG:13 == 85) ---
IF TFLAG:13 == 85
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん♪ 今日も隣で君に挨拶できて、胸がいっぱいだっち……！」
		ELSEIF A == 1
			PRINTFORMW 「おはよう、転校生くん！ 今日も一日、うちの最高の笑顔を君にあげるっちね♪」
		ELSE
			PRINTFORMW 「ん、おはよっち♪ 今日も二人で、素敵な一日にしようっちね！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん！ 今日もいい天気だっちね！ 元気にいこうっち！」
		ELSEIF A == 1
			PRINTFORMW 「おはよう、転校生くん♪ 朝から君の顔が見られて、うち、すっごく嬉しいっちよ！」
		ELSE
			PRINTFORMW 「おはよーっち！ 昨日はよく眠れたっちか？ 今日も部活に授業に、張り切っていこうっちね！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おす！ おはよっち、転校生くん！ 今日も一日、元気いっぱいいくっちよ！」
		ELSEIF A == 1
			PRINTFORMW 「おはよーっち！ 朝の空気って清々しくて気持ちいいっちね！」
		ELSE
			PRINTFORMW 「おはよう、転校生くん！ さぁ、今日も張り切っていこうっち！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝抱きつき (TFLAG:13 == 90) ---
IF TFLAG:13 == 90
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ、と！ えへへ、朝一番のハグだっち♪ 転校生くん、ぎゅーってしてっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、転校生くんを充電中だっちよ♪ あったかくて、離したくなくなっちゃうっち……♪」
		ELSE
			PRINTFORMW 「ん……抱きついたときの転校生くんの匂い、すっごく落ち着くっち……大好きだっちよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、朝から抱きついちゃったっち！ 転校生くん、受け止めてくれてありがとっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ぎゅーっ！ ふふ、朝のスキンシップだっち！ 転校生くん、今日もよろしくっちね！」
		ELSE
			PRINTFORMW 「んしょ……っ。こうして抱き合ってると、今日も一日頑張れる気がするっち♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっとっと！ 転校生くん、おはようっち！ 朝から元気いっぱいだっちね！」
		ELSEIF A == 1
			PRINTFORMW 「わっ、急にどうしたっちか！？ でも……まぁ、朝の挨拶なら歓迎だっちよ♪」
		ELSE
			PRINTFORMW 「えへへ、力強いハグだっちね！ 水泳部仕込みのパワーで抱き締め返しちゃうっちよ？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝甘え (TFLAG:13 == 91) ---
IF TFLAG:13 == 91
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ねぇねぇ、転校生くん……もうちょっとだけ頭撫でてっち……。えへへ、気持ちいいっち♪」
		ELSEIF A == 1
			PRINTFORMW 「たまにはうちだって甘えたいっちよ？ ほら、転校生くんの胸、貸してっち♪」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんにぎゅーってされてると、なんだか甘えん坊になっちゃうっちね……♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ……転校生くん、おはよっち。ちょっとだけ甘えてもいいっちか……？」
		ELSEIF A == 1
			PRINTFORMW 「ん……転校生くんの手、大きくてあったかいっちね。すっごく落ち着くっち♪」
		ELSE
			PRINTFORMW 「ふふっ、お姉さんぶってるけど、転校生くんの前では素直になっちゃうっちよ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちょっとだけ肩貸してっち。朝練でちょっと疲れちゃったかもだっち……」
		ELSEIF A == 1
			PRINTFORMW 「ふぁ～……転校生くんの隣って、なんだかすごく落ち着くっちねぇ」
		ELSE
			PRINTFORMW 「えへへ、たまには頼らせてっちよ？ 転校生くんなら安心だっち♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝見つめ (TFLAG:13 == 92) ---
IF TFLAG:13 == 92
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんの目、すごく優しくて……ずっと見ていたくなっちゃうっちね……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、見つめ合ってると、胸の奥がきゅーってなるっち……愛してるっちよ♪」
		ELSE
			PRINTFORMW 「ん？ うちの顔に何かついてるっちか？ ……も、もう、そんなに愛おしそうに見つめないでっちよ……照れるっち……」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「なーにじっと見つめてるっちか？ ……も、もう、そんなに見られたら照れちゃうっちよ！」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、見つめ合いっこっちか？ 負けないっちよ～……って、やっぱり恥ずかしいっち……！」
		ELSE
			PRINTFORMW 「えへへ、転校生くんの瞳にうちが映ってるっちね♪ なんだか嬉しいっち！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん？ なにじっと見てるっちか？ 寝癖でもついてるっち？」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、見つめ合ってどうしたっちか～？ うちの顔に見惚れちゃったっち？」
		ELSE
			PRINTFORMW 「あはは、そんなに見つめられると落ち着かないっちよ！ ほら、朝ご飯食べるっち！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝会話 (TFLAG:13 == 93) ---
IF TFLAG:13 == 93
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「今日の放課後、プール見に来てっちね！ 転校生くんにカッコいいとこ見せたいっち♪」
		ELSEIF A == 1
			PRINTFORMW 「朝ご飯、何がいいっちか？ うち、転校生くんの好きなものなら腕によりをかけて作るっちよ！」
		ELSE
			PRINTFORMW 「今日も一日、ずっと一緒だっちね！ 転校生くんがいてくれるだけで、うち、無敵だっち♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「今日の予定はどうなってるっちか？ 放課後、一緒に帰ろうっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝から転校生くんとおしゃべりできるの、すっごく楽しいっちよ！」
		ELSE
			PRINTFORMW 「今日も一日、お互い頑張ろうっちね！ 転校生くんが応援してくれたら百人力だっち♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「今日の授業、小テストあるっちよ！ 転校生くん、ちゃんと勉強してきたっちか？」
		ELSEIF A == 1
			PRINTFORMW 「朝のランニング、すっごく気持ちよかったっちよ！ 転校生くんも今度一緒に走るっち？」
		ELSE
			PRINTFORMW 「さぁ、今日も元気に学校行くっちよ！ 遅刻しないように急ぐっち！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝主導3 (TFLAG:13 == 105) ---
IF TFLAG:13 == 105
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、朝から転校生くんに甘えられちゃうと、お姉さんなうちもイチコロだっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ほらほら、うちの膝枕でまったりしていいっちよ♪ 頭、優しく撫でてあげるっちね♪」
		ELSE
			PRINTFORMW 「えへへ、転校生くんのお世話をするの、うちの一番の幸せなんだっちよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ ほら、ネクタイ曲がってるっちよ？ うちが直してあげるっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、しっかり者のお姉さんにお任せあれだっち！ 転校生くん、頼っていいっちよ♪」
		ELSE
			PRINTFORMW 「朝から仲良し全開だっちね！ 転校生くん、今日も一日よろしくっち♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……っ、朝からこんなに密着されたら、うちのほうが火照ってきちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝からたっぷりと可愛がってあげるっちね……覚悟してっち……♪」
		ELSE
			PRINTFORMW 「んっ……朝一番のスキンシップ、すっごく濃厚で癖になっちゃうっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝主導4 (TFLAG:13 == 106) ---
IF TFLAG:13 == 106
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちゅっ♪ おはよっち、転校生くん。朝から君に抱きしめられて、最高に幸せだっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、力強いハグだっちね！ 転校生くんの男らしさ、朝から感じられてドキドキするっち……♪」
		ELSE
			PRINTFORMW 「大好きな転校生くん……今日もいっぱい愛してっちね♪ うちもいっぱい愛してあげるっち！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ 転校生くんに抱きしめられるの、すっごく安心するっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、朝からイチャイチャしすぎっちか？ でも、やめられないっちね♪」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんの腕の中、特等席だっち！ ずっとこうしていたいっちね！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あんっ……♪ 朝からそんなに強く抱きしめられたら、奥がキュンってなっちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、そのままベッドに押し倒してくれてもいいっちよ……？♪」
		ELSE
			PRINTFORMW 「あは……っ、熱い息がかかって……朝からたまんないっち……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 朝主導5 (TFLAG:13 == 107) ---
IF TFLAG:13 == 107
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち、転校生くん！ さぁ、今日も一緒に元気に飛び込むっちよー！」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、朝から二人の笑顔がいっぱいで、今日も最高の一日になりそうだっちね♪」
		ELSE
			PRINTFORMW 「大好きな転校生くん、今日もよろしくっち！ うちが全力で支えてあげるっちからね！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよっち！ 転校生くん、今日も元気いっぱい笑顔でいこうっちね！」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、朝から手繋いで登校しようっち♪ 恋人同士なんだから堂々とね！」
		ELSE
			PRINTFORMW 「ふふっ、転校生くんと一緒なら、どんなことでも楽しく乗り越えられるっちよ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、朝からこんなにイチャイチャしちゃって……夜まで待ちきれなくなっちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「あは……っ、今日も一日中、頭の中が転校生くんでいっぱいになりそうだっち……♪」
		ELSE
			PRINTFORMW 「んっ、放課後になったら……またいっぱい可愛がってっちね……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

start_idx = None
end_idx = None

for i, line in enumerate(lines):
    if line.startswith('@SELF_KOJO_ADD_K71'):
        start_idx = i
    if start_idx is not None and i > start_idx:
        if 'IF TFLAG:13 == 28' in line:
            end_idx = i - 1  # その直前のヘッダーコメントの直前まで
            break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in morning_body.split('\n')] + ['\n'] + lines[end_idx:]

# 重複チェック
new_dialogues = []
for l in morning_body.split('\n'):
    m = re.search(r'PRINTFORMW? 「(.*?)」', l)
    if m:
        new_dialogues.append(m.group(1))

print(f"Total new dialogues: {len(new_dialogues)}")

all_other_dialogues = set()
for path in glob.glob('ERB/CHAR/CHAR_*_新設.ERB'):
    if 'CHAR_71' in path:
        continue
    with open(path, 'r', encoding='cp932', errors='ignore') as f:
        for line in f:
            m = re.search(r'PRINTFORMW? 「(.*?)」', line)
            if m:
                all_other_dialogues.add(m.group(1))

dupes = [d for d in new_dialogues if d in all_other_dialogues]
if dupes:
    print(f"WARNING: Found {len(dupes)} duplicate dialogues!")
    for d in dupes:
        print("  DUPE:", d)
    raise Exception("Duplication detected!")
else:
    print("Overlap check passed: 0 duplicate dialogues with other characters!")

for d in new_dialogues:
    if '~' in d:
        raise Exception(f"Found ASCII tilde in dialogue: {d}")
print("Tilde check passed: 0 ASCII tildes!")

with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(new_lines)

print("Successfully written to", target_file)
