# -*- coding: utf-8 -*-
# 棗ひびき (CHAR_71) 百合口上 (KOJO_ASSI_COM_K71) 全コマンド3ランダム分岐完全実装

assi_code = """@KOJO_ASSI_COM_K71
CALL AITE_YOBI, 71, ASSI
LOCALS '= @"%RESULTS%"
SELECTCASE SELECTCOM
	;--- 接触・愛撫系 ---
	CASE 0	; 愛撫
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「あ、ちょっと待って……！ %LOCALS%に触られるの、なんや変な感じするわ……！」
			ELSEIF A == 1
				PRINTFORMW 「ふあぁ……女の子の手ぇって、めっちゃ柔らかくてドキドキするわ……」
			ELSE
				PRINTFORMW 「ん、くすぐったいって……！ そんな優しく撫でられたら、力抜けちゃうやん……」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ふふん、%LOCALS%の手つき、めっちゃ上手やなぁ……んっ、気持ちええわ♪」
			ELSEIF A == 1
				PRINTFORMW 「へへ、女の子同士のスキンシップやもんね……もっとぎゅーって触ってええよ♪」
			ELSE
				PRINTFORMW 「んあぁ……肌と肌が触れ合うと、体じゅうポカポカしてあったかいわぁ……♪」
			ENDIF
		ENDIF

	CASE 1	; クンニ（局所愛撫・される側）
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ひゃぅ……っ!? %LOCALS%、そんなとこ……あかんって、恥ずかしすぎるわ……っ！」
			ELSEIF A == 1
				PRINTFORMW 「ん、あぁ……っ！ 女の子に舐められるなんて……息が、止まりそうや……っ！」
			ELSE
				PRINTFORMW 「待って、待ってぇな……っ！ 刺激強すぎて、頭真っ白になっちゃう……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んふぅ……っ♪ %LOCALS%の舌づかい、めっちゃ優しくて……蕩けそうやわ……♪」
			ELSEIF A == 1
				PRINTFORMW 「あぁん……っ、そこ敏感やねん……っ！ 声、我慢できへんくなっちゃう……♪」
			ELSE
				PRINTFORMW 「ふふっ、%LOCALS%の息づかいが当たって……ゾクゾクして止まらへんわぁ……♪」
			ENDIF
		ENDIF

	CASE 2	; アナル愛撫
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「うわっ!? そ、そこはあかんって……！ めっちゃ変な声出ちゃうやんか……！」
			ELSEIF A == 1
				PRINTFORMW 「ひゃんっ……！ %LOCALS%、そんなとこ触ったらあかんよぉ……っ！」
			ELSE
				PRINTFORMW 「お尻のほうは勘弁してぇな……っ、恥ずかしゅうて顔から火が出るわ……！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んぁっ……！ そんなとこまで弄られたら……体が勝手に跳ねちゃうわ……っ」
			ELSEIF A == 1
				PRINTFORMW 「ふあぁっ……不思議な感覚やね……。%LOCALS%に全部預けちゃうわ……♪」
			ELSE
				PRINTFORMW 「んくっ……くすぐったいような、熱いような……変な気分になってまうわ……♪」
			ENDIF
		ENDIF

	CASE 3	; 自慰
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「えっ、%LOCALS%の前で自分で触るん……!? そんなん、恥ずかしすぎて無理やわ……！」
			ELSEIF A == 1
				PRINTFORMW 「見んといてぇな……。じっと見つめられながらなんて、指が震えてまうわ……っ」
			ELSE
				PRINTFORMW 「うぅ……女の子に見られながら自慰なんて、どんな罰ゲームなんよぉ……っ」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んふっ……%LOCALS%が見ててくれるなら、ちょっと大胆になっちゃうかも……♪」
			ELSEIF A == 1
				PRINTFORMW 「ほら、うちの感じてるとこ……見つめられたら、いつもより興奮しちゃうわぁ……♪」
			ELSE
				PRINTFORMW 「あぁんっ……指を動かすたびに、%LOCALS%の視線が熱くて……たまらへんわ……♪」
			ENDIF
		ENDIF

	CASE 4	; クンニ（相手から受ける側）
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ひゃぅっ!? %LOCALS%、お口で……っ!? 恥ずかしいからやめてぇな……っ！」
			ELSEIF A == 1
				PRINTFORMW 「ん、あぁ……っ！ 息が当たって……ゾクゾクって鳥肌立っちゃうわ……っ」
			ELSE
				PRINTFORMW 「うちのこんなとこ、じっくり見んといて……っ、ほんまに照れるやんか……！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んふぅ……っ♪ %LOCALS%のお口、あったかくて……めっちゃ気持ちええわ……♪」
			ELSEIF A == 1
				PRINTFORMW 「あはぁん……っ、吸い付かれるたびに……お腹の奥がきゅーって締め付けられるわ……♪」
			ELSE
				PRINTFORMW 「ふふっ、%LOCALS%の顔が間近にあって……恥ずかしいけど、すっごく嬉しいわぁ♪」
			ENDIF
		ENDIF

	CASE 5	; 胸愛撫
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ひゃぁっ!? %LOCALS%、急にお胸揉むなんて反則やわ……っ！」
			ELSEIF A == 1
				PRINTFORMW 「うちの胸、水泳やってるから筋肉質で固いやろ？ 揉んでも面白ないで……っ」
			ELSE
				PRINTFORMW 「んっ、先っぽツンツンせんといて……！ 声が出ちゃうやんか……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んあぁ……♪ %LOCALS%の優しい手つき、めっちゃ好きやわ……もっと揉んでぇ♪」
			ELSEIF A == 1
				PRINTFORMW 「ふふっ、手のひらで包み込まれると、安心感あってトロけちゃいそうやわぁ……♪」
			ELSE
				PRINTFORMW 「んっ、ふぅ……♪ 先っぽがピンって立ってきちゃった……照れくさいけど幸せやわ♪」
			ENDIF
		ENDIF

	CASE 6	; キス
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んむっ……!? %LOCALS%、急にキスするなんて……びっくりしたわ……！」
			ELSEIF A == 1
				PRINTFORMW 「ふあ……女の子同士で唇重ねるの、柔らかくて……不思議な甘さがあるわね……」
			ELSE
				PRINTFORMW 「ちゅ……っ。顔が近すぎて、どこ見たらええかわからんくなっちゃうわ……」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ん、ちゅぅ……じゅる……♪ %LOCALS%の唇、ぷるぷるでめっちゃ甘いわぁ……♪」
			ELSEIF A == 1
				PRINTFORMW 「ふふっ、舌絡め合っちゃったね……♪ 息が苦しいくらい夢中になっちゃうわ……♪」
			ELSE
				PRINTFORMW 「ちゅっ、んっ……♪ おねだりするように見つめられたら、何度もキスしたくなるやん♪」
			ENDIF
		ENDIF

	CASE 8	; 指挿入
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んぁっ……!? ゆ、指……ゆっくり入れてな、%LOCALS%……っ！」
			ELSEIF A == 1
				PRINTFORMW 「ふあぁ……奥のほうまで届いて……なんや胸が苦しいくらいドキドキするわ……っ」
			ELSE
				PRINTFORMW 「んくっ……っ！ 女の子の細い指やのに、こんなに満たされるなんて……っ」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んあぁっ……♪ %LOCALS%の指、中を優しくかき回して……たまらへんわ……っ♪」
			ELSEIF A == 1
				PRINTFORMW 「ふふっ、ぎゅーって締め付けちゃってごめんな……っ、気持ちよすぎて力入るねん♪」
			ELSE
				PRINTFORMW 「あぁん……っ！ もっと奥まで……%LOCALS%の指でかき混ぜてほしいわぁ……♪」
			ENDIF
		ENDIF

	;--- 道具・刺激系 ---
	CASE 10	; ローター
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ひゃうんっ!? な、何その震える機械……っ、くすぐったいってばぁ……っ！」
			ELSEIF A == 1
				PRINTFORMW 「んひっ……！ ブブブって振動がダイレクトに来て……力抜けちゃうわ……っ！」
			ELSE
				PRINTFORMW 「や、やめてぇな%LOCALS%……っ！ そんな敏感なとこ当てられたら、耐えられへん……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「あひゃぁっ♪ 振動が奥までビリビリ響いて……すっごく効くわぁ……っ♪」
			ELSEIF A == 1
				PRINTFORMW 「んんっ……♪ 押し当てられるたびに、頭がフワフワしてきちゃう……っ♪」
			ELSE
				PRINTFORMW 「ふふっ、%LOCALS%にいじわるされて……うち、もうビクビク震えっぱなしやわ♪」
			ENDIF
		ENDIF

	CASE 11	; バイブ
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「うわっ、おっきい……っ！ %LOCALS%、ほんまにそれ入るん……!?」
			ELSEIF A == 1
				PRINTFORMW 「んぐぅっ……！ ゆっくり、ゆっくり入れてな……っ、お腹が張る感じするわ……っ」
			ELSE
				PRINTFORMW 「ふあぁ……機械に中を広げられるの、めっちゃ恥ずかしいわぁ……っ！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んあぁぁっ♪ 奥までズブズブ入ってきて……お腹の芯が熱いよぉ……っ♪」
			ELSEIF A == 1
				PRINTFORMW 「ふふっ、%LOCALS%が動かしてくれると、機械なのにすっごく温かく感じるわ……♪」
			ELSE
				PRINTFORMW 「あぁんっ！ スイッチ強にされたら……イッちゃう、イッちゃうよぉ……っ♪」
			ENDIF
		ENDIF

	CASE 14	; クリップ
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「痛っ……！ 挟むの、ちょっと刺激強すぎるってばぁ……っ！」
			ELSEIF A == 1
				PRINTFORMW 「んひっ……！ つまみ上げられてるみたいで、落ち着かへんわ……っ！」
			ELSE
				PRINTFORMW 「%LOCALS%、あんまり引っ張らんといてな……？ じわじわ熱くなってきちゃうから……」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んんっ……♪ 痛痒い刺激が、じんわり快感に変わってきちゃったわぁ……♪」
			ELSEIF A == 1
				PRINTFORMW 「挟まれたとこがツンって尖って……恥ずかしいけど、めっちゃゾクゾクするわ♪」
			ELSE
				PRINTFORMW 「ふふっ、%LOCALS%の悪戯っ子な顔……たまらんくらい可愛いわぁ♪」
			ENDIF
		ENDIF

	CASE 18	; シャワー
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「わわっ、温かいシャワーが当たって……くすぐったいような気持ちええような……！」
			ELSEIF A == 1
				PRINTFORMW 「水泳部やから水には慣れてるけど……こんなとこに水流当てられるのは別物やわ……っ」
			ELSE
				PRINTFORMW 「ふあぁ……お湯の勢いで、全身がぽかぽかしてきちゃうわぁ……」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んふぅ……♪ お湯の水圧が急所に当たって……すっごく感じちゃうわぁ……♪」
			ELSEIF A == 1
				PRINTFORMW 「あぁんっ、水流で蜜が洗い流されて……また溢れてきちゃうやんか……♪」
			ELSE
				PRINTFORMW 「ふふっ、ふたりでシャワー浴びながらイチャイチャするの、最高の極楽やね♪」
			ENDIF
		ENDIF

	;--- 体位・密着系 ---
	CASE 20	; 正常位（密着正面）
		A = RAND:3
		IF A == 0
			PRINTFORMW 「正面からぎゅーって抱き合えるの、一番落ち着くわ……♪ %LOCALS%、あったかいなぁ」
		ELSEIF A == 1
			PRINTFORMW 「お互いの胸がペタッて合わさって……心臓のドキドキが筒抜けやね♪」
		ELSE
			PRINTFORMW 「ふふっ、顔見合わせながら愛し合うの、めっちゃロマンチックやわぁ……♪」
		ENDIF

	CASE 21	; 後背位（背後密着）
		A = RAND:3
		IF A == 0
			PRINTFORMW 「後ろから抱きすくめられるの、なんだか守られてるみたいでドキドキするわ……♪」
		ELSEIF A == 1
			PRINTFORMW 「うなじに%LOCALS%の吐息がかかって……ゾクゾクって震えちゃうやん……♪」
		ELSE
			PRINTFORMW 「ふふっ、後ろから腰をぎゅっと掴まれると、身を委ねたくなっちゃうわね♪」
		ENDIF

	CASE 24	; 対面座位
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お互いの首に手ぇ回して……こんなに密着されたら、息苦しいくらい幸せやわ♪」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……抱き合ったままキスするの、すっごく甘くてとろけそうやね……♪」
		ELSE
			PRINTFORMW 「ふふ、%LOCALS%の体温がダイレクトに伝わってきて……ずっと離れたくないわぁ♪」
		ENDIF

	;--- 奉仕系 ---
	CASE 30	; 手での奉仕
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、うちの手ぇで気持ちよくしたるからな！ ちゃんと見ててや、%LOCALS%♪」
		ELSEIF A == 1
			PRINTFORMW 「女の子の手やから優しくなでなでするで〜。気持ちええとこ、教えてな♪」
		ELSE
			PRINTFORMW 「んふふ、ビクッて跳ねて可愛いなぁ。うちの愛撫、たっぷり味わってや♪」
		ENDIF

	CASE 31	; 口頭奉仕
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……ちゅる……♪ %LOCALS%のために、一生懸命お口でご奉仕するで……♪」
		ELSEIF A == 1
			PRINTFORMW 「ぺろっ……んちゅ……♪ 甘い声聞かせてくれたら、もっと頑張っちゃうわぁ♪」
		ELSE
			PRINTFORMW 「ふふっ、お口の中あったかいやろ？ 遠慮せんと、気持ちよくなってええからな♪」
		ENDIF

	CASE 32	; 合わせ・パイズリ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うちの胸で挟むんやな！ あんまり大きくないけど……愛情はたっぷり込めるで♪」
		ELSEIF A == 1
			PRINTFORMW 「むぎゅーっと挟んでスリスリ……♪ %LOCALS%、喜んでくれたら嬉しいわぁ」
		ELSE
			PRINTFORMW 「ふふっ、擦れ合うとこが熱くなってきて……うちまで興奮してきちゃったわ♪」
		ENDIF

	CASE 33	; 素股
		A = RAND:3
		IF A == 0
			PRINTFORMW 「太ももで挟んでスリスリするで〜♪ 摩擦でじんわり温かくなってきたね」
		ELSEIF A == 1
			PRINTFORMW 「んっ、ふぅ……肌と肌が直接擦れ合って……めっちゃ刺激的やわぁ……♪」
		ELSE
			PRINTFORMW 「ふふっ、ぎゅーっと挟み込んであげる！ %LOCALS%の可愛い顔、間近で見放題やね♪」
		ENDIF

	CASE 34	; 騎乗位
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うちが上に乗っかっちゃうで！ %LOCALS%、下からじっくりうちのこと見てな♪」
		ELSEIF A == 1
			PRINTFORMW 「よいしょ、と……ふふっ、上から見下ろす%LOCALS%の顔、めっちゃ色っぽいわぁ♪」
		ELSE
			PRINTFORMW 「うちのペースで動くからな〜♪ ふたりで一緒に、天国まで泳ぎに行こか♪」
		ENDIF

	;--- 特殊・絡み合い系 ---
	CASE 60	; 各所にキス
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ちゅ……ちゅっ♪ おでこや頬っぺたにキスするの、めっちゃ可愛いわぁ♪」
		ELSEIF A == 1
			PRINTFORMW 「首筋にちゅー……♪ ふふ、ビクッて首すくめるの、たまらんくらい愛おしいわ♪」
		ELSE
			PRINTFORMW 「体じゅうにキスマークつけちゃおっかな〜？ なんて、冗談やけどな♪」
		ENDIF

	CASE 61	; クンニ強制
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふあぁ……舐めてもらえるのって、動かんでええから極楽やわぁ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んあぁっ……♪ %LOCALS%の舌先、めっちゃピンポイントで当たってるわ……っ！」
		ELSE
			PRINTFORMW 「ふふっ、頭優しく撫でてあげるからな……いっぱい可愛がってほしいわぁ♪」
		ENDIF

	CASE 63	; 貝合わせ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お互いの秘部を直接擦り合わせるなんて……すっごく熱くて恥ずかしいわ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「んひぃっ♪ 擦れるたびに、蜜がじゅわって混ざり合って……たまらへんわぁ……っ♪」
		ELSE
			PRINTFORMW 「あぁん……っ！ 女の子同士でしかできひん最高の愛撫やね……もっと擦り合お♪」
		ENDIF

	CASE 65	; 抱き枕
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ぎゅーーっ♪ %LOCALS%のこと、抱き枕にしちゃった！ めっちゃ柔らかくて落ち着くわ〜」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……ふたりで抱き合ってゴロゴロするの、最高に気持ちええねぇ……♪」
		ELSE
			PRINTFORMW 「離さへんで〜♪ このまま一緒に、すやすや昼寝しちゃおっか♪」
		ENDIF

	CASE 69	; シックスナイン
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お互いに愛撫し合うの、息が上がっちゃうわ……！ どっちが先にイくか勝負やな♪」
		ELSEIF A == 1
			PRINTFORMW 「んむっ……ちゅる……♪ %LOCALS%の喘ぎ声聞きながら奉仕するの、最高に興奮するわぁ♪」
		ELSE
			PRINTFORMW 「あはぁんっ、同時に弄られたら……頭がパーンって弾けちゃいそうやわ……っ♪」
		ENDIF

	CASE 80	; イチャイチャ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「へへっ、ふたりでゴロゴロしながらイチャイチャするの、めっちゃ楽しいな！ ぎゅーっ♪」
		ELSEIF A == 1
			PRINTFORMW 「くすぐったいってばぁ〜！ ふふっ、お返しにこちょこちょ攻撃やで〜♪」
		ELSE
			PRINTFORMW 「こうして仲良くスキンシップしてると、心の底から満たされるわぁ……♪」
		ENDIF

	CASE 191	; 手での愛撫受け
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ひゃぅ……っ!? 手で……優しく撫でられるの、くすぐったいような……変な感じやわ……っ」
			ELSEIF A == 1
				PRINTFORMW 「ん、あ……っ。女の子の手ぇって、めっちゃ柔らかいんやな……ドキドキするわ……」
			ELSE
				PRINTFORMW 「あんまりじっと手元見んといて……っ、恥ずかしゅうて顔から火が出そうやわ……！」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「んあぁっ……♪ %LOCALS%の手つき、めっちゃ気持ちええわ……っ、腰が浮いちゃう……っ♪」
			ELSEIF A == 1
				PRINTFORMW 「ふふっ、優しく擦ってくれてありがとうな……♪ うちも、お返ししたくなってきたわ……♪」
			ELSE
				PRINTFORMW 「あぁん……っ、指先が滑らかに動くたびに、ゾクゾクって甘い痺れが走るわぁ……♪」
			ENDIF
		ENDIF

	;--- 日常・コミュニケーション系 ---
	CASE 300	; 一緒に勉強
		A = RAND:3
		IF A == 0
			PRINTFORMW 「勉強かぁ……水泳の練習より頭使うから苦手やねん。%LOCALS%、教えてな！」
		ELSEIF A == 1
			PRINTFORMW 「ふあぁ……教科書見てたら眠気が……。%LOCALS%、隣でお昼寝しよ〜？」
		ELSE
			PRINTFORMW 「へぇ〜、そう解くんや！ %LOCALS%ってほんま頭ええなぁ、尊敬するわ♪」
		ENDIF

	CASE 301	; 会話
		A = RAND:3
		IF A == 0
			PRINTFORMW 「なぁなぁ、%LOCALS%！ 今度の週末、一緒にプール泳ぎに行かへん？ 特訓したるで！」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、%LOCALS%とお喋りしてると時間経つのがあっという間やわぁ♪」
		ELSE
			PRINTFORMW 「最近、タイムが縮んでめっちゃ嬉しいねん！ %LOCALS%に一番に伝えたかってん♪」
		ENDIF

	CASE 302	; スキンシップ
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、手ぇ繋いでもええ？ %LOCALS%の手ぇ、ちっちゃくて可愛いなぁ♪」
		ELSEIF A == 1
			PRINTFORMW 「肩揉んだろか？ うち、マッサージ得意やねん！ とんとんするで〜♪」
		ELSE
			PRINTFORMW 「ぎゅーっ♪ スキンシップすると元気が湧いてくるわ！ %LOCALS%パワー充電完了やな！」
		ENDIF

	CASE 303	; 撫でる
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わ、頭撫でてくれるん？ ふふっ、サチエみたいに喉鳴らしちゃいそうやわ〜♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふ、%LOCALS%に優しく撫でられるの、めっちゃ安心するわぁ……♪」
		ELSE
			PRINTFORMW 「もうちょっと撫でててほしいな……♪ お返しにうちも撫で撫でしたるで！」
		ENDIF

	CASE 304	; 抱きしめる
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ、抱きついてきてくれたん!? 嬉しいわぁ、うちもぎゅーってし返したる！」
		ELSEIF A == 1
			PRINTFORMW 「あったかいなぁ……。%LOCALS%のいい匂い、胸いっぱいに吸い込んじゃうわ♪」
		ELSE
			PRINTFORMW 「ふふっ、このままふたりでくっついてたら、どんな悩みも吹き飛んじゃうね♪」
		ENDIF

	CASE 310	; 散歩
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お散歩行こか！ 外の風がめっちゃ気持ちええわ〜、足取りも軽くなるね！」
		ELSEIF A == 1
			PRINTFORMW 「あそこの売店、美味しいアイス売ってるねん！ %LOCALS%、半分こしよか♪」
		ELSE
			PRINTFORMW 「並んで歩くの、なんかデートみたいでドキドキするな……へへ、手ぇ繋ご！」
		ENDIF

	CASE 312	; 頭を撫でる
		A = RAND:3
		IF A == 0
			PRINTFORMW 「よしよし、%LOCALS%のサラサラの髪、撫で撫でしてあげるで〜♪ 可愛いなぁ」
		ELSEIF A == 1
			PRINTFORMW 「いつも頑張っててえらいえらい！ おねえさんらしいとこ、見せたるわ♪」
		ELSE
			PRINTFORMW 「ふふっ、気持ちよさそうに目を細めて……ほんま小動物みたいで愛おしいわぁ♪」
		ENDIF

	CASE 316	; 寄り添う
		A = RAND:3
		IF A == 0
			PRINTFORMW 「すりすり……隣にぴったりくっついてもええ？ 離れたくないねん♪」
		ELSEIF A == 1
			PRINTFORMW 「肩が触れ合ってるだけで、すっごく落ち着くわ……。ふたりだけの時間やね」
		ELSE
			PRINTFORMW 「ふふっ、%LOCALS%の体温を感じながら、まったり過ごすのが一番の幸せやわぁ♪」
		ENDIF

	CASE 318	; 寄り添われる
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっ、もたれかかってきてくれたん？ ええよ、うちの肩を枕にしてな♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、甘えん坊さんやなぁ♪ よしよし、好きなだけくっついててええで！」
		ELSE
			PRINTFORMW 「あったかいなぁ……%LOCALS%の重み、すっごく心地ええわ。すやすや寝てもええよ♪」
		ENDIF

	;--- その他コマンド ---
	CASEELSE
		IF ABL:9 <= 2
			A = RAND:3
			IF A == 0
				PRINTFORMW 「お、ちょっと待ってや！ ドキドキして調子狂っちゃうわ……！」
			ELSEIF A == 1
				PRINTFORMW 「ふあぁ……女の子同士でこんなことするなんて、まだ慣れへんわ……っ」
			ELSE
				PRINTFORMW 「んんっ、優しくしてな……？ うち、緊張して息が上がっちゃうわ……っ」
			ENDIF
		ELSE
			A = RAND:3
			IF A == 0
				PRINTFORMW 「ふふっ、%LOCALS%となら何でも楽しめちゃうわ！ もっといっぱい触れ合おな♪」
			ELSEIF A == 1
				PRINTFORMW 「へへ、ふたりでいると時間が経つのが早すぎるわぁ……もっと愛し合お♪」
			ELSE
				PRINTFORMW 「んふふ、%LOCALS%の可愛い表情、全部うちだけのものやからな〜♪」
			ENDIF
		ENDIF
ENDSELECT
RETURN 0
"""

with open('scratch/new_assi_k71.txt', 'w', encoding='utf-8') as f:
    f.write(assi_code)
print("new_assi_k71.txt generated successfully.")
