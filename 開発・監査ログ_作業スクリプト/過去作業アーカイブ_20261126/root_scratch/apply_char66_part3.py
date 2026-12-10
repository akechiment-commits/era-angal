# -*- coding: utf-8 -*-
import sys, re

def get_char66_self_kojo():
    return '''@SELF_KOJO_ADD_K66
; 各キャラの独立ファイル CHAR_66_曽根セイラ_新設.ERB の @SELF_KOJO_ADD_K66
; （共通）: 目覚め・夜這いへの本人の本格的な反応は各本拠地に書く。

;--- 朝イベント: 朝キス (TFLAG:13 == 19) ---
IF TFLAG:13 == 19
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……ちゅっ……♪ おはよう、転校生くん。ふふふ、あたしの心拍音、聞こえてたかしら？」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……っ、ぷはっ♪ ふふ、転校生くんの寝顔が可愛くて我慢できなかったのだけれど☆ 今日も大好きよ♪」
		ELSE
			PRINTFORMW 「ちゅ……んん、おはよう。大好きなキスの音で目覚める朝なんて、最高のリズムね☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう、転校生くん！ んっ……ちゅ……♪ 恋人同士の朝のモーニングコール、大成功ね☆」
		ELSEIF A == 1
			PRINTFORMW 「ちゅっ……♪ ふふふ、唇が触れ合うたびにハートのBPMが上がっちゃうのだけれど！ 今日も一日よろしくね♪」
		ELSE
			PRINTFORMW 「ん……ちゅぷ……。まだ眠そうな顔してるわね？ ほら、あたしのキスでシャキッと起きるのよ☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……っ、じゅる……♪ 朝一番から、転校生くんの甘い吐息を吸い込んじゃった……ふふ、身体が疼いてきちゃうわ……」
		ELSEIF A == 1
			PRINTFORMW 「ちゅぷ……れろ……♪ 朝のキスだけでこんなに熱くなっちゃうなんて……もっと激しくセッションしたいのだけれど……っ」
		ELSE
			PRINTFORMW 「んむ……っ、はぁ……♪ 起きたの、転校生くん？ あたしをこんな風にした責任、朝から取ってほしいのだけれど……っ」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ……起きた!? えへへ、おはよう転校生くん……照れちゃうけれど、モーニングキス大成功ね♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……ちゅっ。……ふふ、ちょっと勇気を出してみたのだけれど！ 転校生くん、顔が赤いわよ？」
		ELSE
			PRINTFORMW 「おはよう……っ。ちゅってしちゃったけれど、怒ってないかしら……？ えへへ、嬉しいな♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝フェラ（起床直後） (TFLAG:13 == 3) ---
IF TFLAG:13 == 3
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んむ……っ、じゅる……♪ おはよう転校生くん。ふふふ、朝から元気なビートを刻んでるのだけれど☆」
		ELSEIF A == 1
			PRINTFORMW 「ちゅぷ……っ、れろ……♪ 転校生くんの熱いところ、あたしのお口で目覚めさせてあげるね……っ」
		ELSE
			PRINTFORMW 「んちゅ……じゅるる……♪ あたしのお口の中で跳ねるリズム、すっごく心地いいのよ……愛してるわ☆」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ちゅ……っ、んく……。ふふふ、起きたのね？ 転校生くんが気持ちよく起きられるように、お口でご奉仕中なのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「んむ……っ、じゅぷ……♪ ほら、遠慮しないでそのままあたしの口に出していいからね……っ」
		ELSE
			PRINTFORMW 「れろ……ちゅる……♪ 朝からこんなに熱くなっちゃって……あたしが全部可愛がってあげるのだけれど☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じゅるる……っ、んちゅ……♪ はぁ……朝からすごく美味しいのだけれど……喉の奥まで……んむっ」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、じゅぷ……♪ 匂いだけで頭がクラクラしちゃう……朝一番の熱い蜜、いっぱい飲ませてぇ……っ」
		ELSE
			PRINTFORMW 「ちゅる……っ、れろぉ……♪ 転校生くんの熱い鼓動が口いっぱいに広がって……あたまが溶けちゃいそうなの……っ」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝フェラ（継続） (TFLAG:13 == 87) ---
IF TFLAG:13 == 87
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……っ、んんっ……♪ 転校生くん、朝からそこ舐められちゃうと……あたし、とろけちゃうよぉ……っ」
		ELSEIF A == 1
			PRINTFORMW 「んくっ……じゅるる……♪ 転校生くんの舌使い、すっごく優しいリズムね……幸せすぎて涙が出ちゃうのだけれど……っ」
		ELSE
			PRINTFORMW 「あぁっ……んちゅ……っ、もっと……転校生くんの愛を、あたしの奥まで注ぎ込んでぇ……っ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……ちゅぷ……っ、転校生くん……っ、朝からそんなに熱心にされたら……声が出ちゃうのだけれど……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぁ……っ、んんぅ……っ♪ 朝からこんなの反則だよぉ……身体の力が全部抜けちゃうのだけれど……っ」
		ELSE
			PRINTFORMW 「あっ、そこ……っ、舌先で転がされちゃったら……あたし、おかしくなっちゃうよぉ……っ！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁっ……じゅるって音、すっごく響いてるのだけれど……っ！ もっと……奥まで舐めてぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……んっ、くちゅ……っ♪ 朝一番から濡れそぼっちゃって……転校生くんの舌、離したくないよぉ……っ」
		ELSE
			PRINTFORMW 「んむぅ……っ、もっと激しく吸ってぇ……っ！ 朝からイキ狂っちゃいそうなのだけれど……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝パイズリ (TFLAG:13 == 8) ---
IF TFLAG:13 == 8
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、あたしの胸のリズム、伝わってるかしら？ とくん、とくんって……転校生くんのために動いてるのよ☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ……ぎゅって挟んでみたのだけれど♪ 転校生くんの熱いところ、あたしの胸で包み込んであげるね☆」
		ELSE
			PRINTFORMW 「はうう……擦れるたびに胸の先がジンジンしちゃうけれど……転校生くんが気持ちいいなら、あたし幸せよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、あたしの胸で挟んでみたのだけれど♪ 朝から気持ちよくなってね☆」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……胸が小さいからうまく挟めてるか不安だけれど……一生懸命スリスリしちゃうわよ☆」
		ELSE
			PRINTFORMW 「ふふ、転校生くんのここ、すっごく熱いわね♪ あたしの胸の中でどんどん大きくなっていくのがわかるわ☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……んっ……胸の先まで擦れて、あたしまで蕩けちゃいそうなのだけれど……っ」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……っ、胸に擦り付けながらお口でも舐めちゃう……ふふ、朝からたっぷり搾り取ってあげるね……っ♪」
		ELSE
			PRINTFORMW 「あぁん……っ、熱い先端が擦れて、頭がフワフワしてきちゃう……早くあたしの胸に熱いの一杯出してぇ……っ」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……っ、あたしの胸じゃちょっと小さいかもしれないけれど……一生懸命挟むね……っ」
		ELSEIF A == 1
			PRINTFORMW 「ん……っ、擦れるたびに変な声が出ちゃいそうなのだけれど……転校生くん、気持ちいいかしら……？」
		ELSE
			PRINTFORMW 「えへへ、朝から大胆なことしちゃったけれど……転校生くんに喜んでもらえたら嬉しいな♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝セックス (TFLAG:13 == 9) ---
IF TFLAG:13 == 9
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んんっ……あぁ……♪ 朝から転校生くんとひとつになれて、世界一幸せなのだけれど……っ。愛してるよ……っ」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……っ、奥まで入ってきて……っ、あたしの心臓がドクドクいってるの、伝わってる……？ ふふ、Rock'n'Rollね☆」
		ELSE
			PRINTFORMW 「あぁん……っ、朝一番の激しいビート……っ、ふたりで奏でる最高のリズムセッションね……っ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……ふぁ……っ！ 朝から奥を突かれちゃうと、頭の中が真っ白になっちゃうのだけれど……っ！」
		ELSEIF A == 1
			PRINTFORMW 「あ、転校生くん……っ、ぎゅって抱きしめて……っ、あたしの中、いっぱい掻き回してぇ……っ♪」
		ELSE
			PRINTFORMW 「はうぅ……っ、朝から繋がれるなんて夢みたい……っ。転校生くんの全部、あたしに頂戴ね……っ」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁんっ……朝からこんなに激しく突かれちゃったら……腰が浮いちゃうよぉ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んくぅっ……っ！ 奥のいちばんイイところ、グリグリ当たってるのだけれど……っ、壊れちゃうぅ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、あぁっ！ もっと激しく腰を振ってぇ……っ！ 朝一番の濃い愛液、全部あたしの奥に注いでぇ……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝セックス（派生） (TFLAG:13 == 103) ---
IF TFLAG:13 == 103
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……っ、まだ抜いちゃダメ……っ。転校生くんの温もり、ずーっとあたしの中に残しておきたいのだけれど……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、朝のアンコールセッションね☆ もう一曲、あたしたちの愛のリズムを刻みましょ……っ♪」
		ELSE
			PRINTFORMW 「あぁ……っ、繋がったままキスすると、胸の奥がじんわり熱くなるの……。転校生くん、大好きよ……っ」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぅ……っ、もう一回動かすの……？ ふふ、転校生くんの体力には敵わないのだけれど……嬉しいな☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ、あぁっ……♪ 奥でびくびく跳ねてるの、すっごく感じるわ……っ。もっと抱きしめてぇ……っ」
		ELSE
			PRINTFORMW 「朝からこんなにイチャイチャしちゃったら、今日一日学校に行けなくなっちゃうよぉ……っ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んくぅ……っ、まだ足りないのだけれど……っ！ もっと激しく突いて、あたしを狂わせてぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「あぁんっ……奥を擦られるたびに、身体が勝手に跳ねちゃうの……っ！ 一緒にイキましょぉ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、じゅぷって音が止まらないわ……っ。転校生くんの種で、あたしのお腹を満タンにしてぇ……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・嫁 (TFLAG:13 == 10) ---
IF TFLAG:13 == 10
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう、あなた……なんてね♪ ふふふ、お嫁さん気分で朝ごはん作っちゃおうかしら☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、おはよう転校生くん。こうやって毎朝隣で起きられるの、本当に夢みたいね♪ ずっと一緒よ☆」
		ELSE
			PRINTFORMW 「ふふ、可愛い寝顔を見ながら、新妻の幸せを噛みしめていたのだけれど♪ 今日も一日頑張ろうね！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう、転校生くん！ ふふふ、お嫁さんみたいに起こしに来てみたのだけれど、どうかしら☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、起きた？ 朝ごはんの準備、ちょっと手伝ってほしいのだけれど♪ 一緒に食べよ☆」
		ELSE
			PRINTFORMW 「えへへ、おはよう♪ 恋人同士の朝って、なんだかすごく特別でワクワクしちゃうわね☆」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、おはよう……。お嫁さんみたいに起こしに来ちゃったけれど、迷惑じゃなかったかしら……？」
		ELSEIF A == 1
			PRINTFORMW 「おはよう転校生くん！ んん、今日も転校生くんにとって素敵な一日になりますように……なんてね♪」
		ELSE
			PRINTFORMW 「ふふ、起きたのね。朝から転校生くんの顔が見られて、あたしすごく幸せなのだけれど☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・嫁（派生） (TFLAG:13 == 86) ---
IF TFLAG:13 == 86
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、朝のエプロン姿、似合ってるかしら？ 転校生くんの自慢のお嫁さんになれるように頑張るね☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、ネクタイ曲がってないかしら？ ……なんて、奥さんごっこしてみたのだけれど♪ えへへ、大好きよ☆」
		ELSE
			PRINTFORMW 「おはようのギュッてして？ ふふ、転校生くんに抱きしめられると、ハートのビートが落ち着くのよ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう！ ほら、ボーッとしてないで顔洗っておいで？ 朝ごはんはあたしが用意したんだからね☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、ふたりで過ごす朝って最高のリズムね♪ 今日も放課後、一緒に帰ろうね☆」
		ELSE
			PRINTFORMW 「んん、今日も一日転校生くんの笑顔を独り占めできるなんて、幸せすぎるのだけれど♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう転校生くん。……えへへ、起こしに来るの、ちょっと緊張しちゃったのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、寝癖がついてて可愛いわよ？ ほら、あたしが直してあげるからじっとしててね☆」
		ELSE
			PRINTFORMW 「んん、今日も転校生くんと一緒にいられると思うと、胸がドキドキしてきちゃうわ……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・女性側主導1 (TFLAG:13 == 88) ---
IF TFLAG:13 == 88
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、朝はあたしのリードでセッションしましょ☆ 転校生くん、覚悟してね♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、まだ起きられないの？ じゃあ……あたしが身体を使って無理やり起こしてあげちゃおうかしら☆」
		ELSE
			PRINTFORMW 「えいっ、馬乗りになっちゃった♪ 転校生くんの全部、朝からあたしがリードしてあげるのよ☆」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、今朝はあたしから攻めちゃうんだから！ 転校生くん、身を任せてね☆」
		ELSEIF A == 1
			PRINTFORMW 「んんっ、上から見下ろす転校生くんの顔、すごく可愛いわ♪ じっくり弄っちゃおうかしら☆」
		ELSE
			PRINTFORMW 「朝一番のイチャイチャセッションよ☆ 転校生くんが蕩けるまで、あたしが動いてあげるね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ……朝から我慢できないの。転校生くんの上に跨がって、あたしから激しく動いちゃうね……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んぁっ……上から挿れちゃうと、奥までズブズブ入ってきちゃう……っ、朝から止まらないよぉ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、転校生くん、動かないでね？ あたしが好きなだけ腰を振って搾り取ってあげるから……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・女性側主導2 (TFLAG:13 == 89) ---
IF TFLAG:13 == 89
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん、まだ眠そうな転校生くんを、あたしがとことん可愛がっちゃうのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、あたしの動きについてこられるかしら？ 朝からハイテンポなロックを聴かせてあげるわ☆」
		ELSE
			PRINTFORMW 「ギュッて抱きしめながら腰を揺らすの……ふふ、転校生くんの吐息、すっごく熱いよ……っ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、あたしの攻め技、なかなかやるでしょ？ 転校生くんが声出してくれると嬉しいな☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ、ふぁ……っ、自分で動くのってちょっと恥ずかしいけれど……転校生くんのためなら頑張っちゃう☆」
		ELSE
			PRINTFORMW 「ほらほら、もっとあたしの腰を掴んで？ ふたりで一緒にリズムに乗っていこー☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁんっ……奥を擦りつけるたびに、あたまが痺れちゃう……っ！ 朝からイキまくりたいのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、転校生くんのここ、すっごく硬くて太いの……っ、あたしの中、全部満たしてぇ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、じゅるじゅるって音が響いてるわ……っ。朝から貪り尽くしちゃうんだから……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・添い寝 (TFLAG:13 == 83) ---
IF TFLAG:13 == 83
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……もう少しだけ、このままで……。転校生くんの体温、あったかくて大好きなのだけれど……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、ぎゅーっ。転校生くんの胸に耳を当てると、トクン、トクンって……優しいビートが聞こえるわ☆」
		ELSE
			PRINTFORMW 「このままずっとふたりで包まれていたいわね……世界で一番安心できる場所よ、転校生くん♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう転校生くん。えへへ、まだお布団から出たくないのだけれど……一緒に二度寝しちゃう？」
		ELSEIF A == 1
			PRINTFORMW 「んん……転校生くんに抱きしめられてると、なんだか甘えたくなっちゃうわね♪」
		ELSE
			PRINTFORMW 「ふふ、腕枕ありがとう。転校生くんのぬくもり、独り占めできて幸せよ☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……肌が密着するたびに、身体の芯がじんわり熱くなっちゃうの……もっと強く抱いてぇ……っ」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……転校生くんの匂い、すっごく興奮しちゃう……添い寝だけじゃ我慢できなくなりそうだわ……っ」
		ELSE
			PRINTFORMW 「ふふ、お布団の中ですりすりされたら……朝からまた欲しくなっちゃうじゃない……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう……。えへへ、転校生くんの隣にいられるだけで、胸がいっぱいになっちゃうのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、あったかいね……。こんな風に寄り添って目覚める朝が、ずっと続けばいいのにな……♪」
		ELSE
			PRINTFORMW 「ふふ、起こさないように静かにくっついていたのだけれど……気付いちゃった？ えへへ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・寝顔 (TFLAG:13 == 84) ---
IF TFLAG:13 == 84
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、無防備な寝顔ね♪ ずっと見ていても見飽きないのだけれど……可愛いなぁ☆」
		ELSEIF A == 1
			PRINTFORMW 「つんつん……起きないわね？ ふふ、転校生くんのまつ毛、長くてすっごく綺麗よ♪」
		ELSE
			PRINTFORMW 「んん……愛しいなぁ。この寝顔をずっと守ってあげるのが、あたしの役目ね☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、転校生くんの寝顔、独り占め中よ☆ 写真に撮ってベースのケースに貼っちゃおうかしら♪」
		ELSEIF A == 1
			PRINTFORMW 「んー、どんな夢を見てるのかしら？ あたしとセッションしてる夢だと嬉しいのだけれど☆」
		ELSE
			PRINTFORMW 「ふふ、無防備すぎてイタズラしたくなっちゃうわね♪ ほっぺをぷにぷにしちゃお☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……すやすや眠ってる顔を見てると、無性に襲いかかりたくなっちゃうのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……寝ている隙に、身体のあちこちにキスマークつけちゃおうかしら……っ」
		ELSE
			PRINTFORMW 「はぁ……無防備な息遣いに当てられて、あたしの下腹部がじくじく疼いてきちゃうわ……っ」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、可愛い寝顔……。普段は頼もしい転校生くんの、貴重な一面を見ちゃった気分ね♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、起こすのがもったいないくらい気持ちよさそうに眠ってるわね……もう少し眺めていよっと☆」
		ELSE
			PRINTFORMW 「えへへ、寝顔を見てるだけで、あたしのハートのビートがどんどん速くなっちゃうのだけれど……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・音 (TFLAG:13 == 85) ---
IF TFLAG:13 == 85
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「しーっ……耳を澄ますと、ふたりの心臓のビートが重なってるのだけれど……♪ 素敵なリズムね☆」
		ELSEIF A == 1
			PRINTFORMW 「とくん、とくん……♪ 転校生くんの鼓動、あたしのベースの音色よりずっと優しい音だわ☆」
		ELSE
			PRINTFORMW 「ふふふ、朝の静けさの中に、ふたりの寝息が溶け合ってるわね……愛のデュエットよ♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん、小鳥のさえずりが聞こえるわね♪ 今日も軽やかなテンポで一日をスタートしましょ☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、お腹がぐぅーって鳴っちゃった？ 可愛い音ね、すぐに朝ごはん作ってあげるわ☆」
		ELSE
			PRINTFORMW 「静かな朝の空気、すごく心地いいのだけれど♪ 転校生くんと一緒だから余計にね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・手 (TFLAG:13 == 90) ---
IF TFLAG:13 == 90
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ギュッ……んん、転校生くんの手、大きくて安心するのだけれど……。ずっと繋いでてね？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、指を絡めて恋人繋ぎね☆ あたしの小さな手を、いつも包み込んでくれてありがとう♪」
		ELSE
			PRINTFORMW 「ベースを弾くあたしの手と、転校生くんの手……ふたりが手を繋ぐと、奇跡のメロディが生まれるのよ☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ぎゅっ♪ 手を繋いで目覚める朝なんて、すっごくロマンチックじゃないかしら☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、転校生くんの手のひら、あったかいね♪ 今日も一日離したくないのだけれど☆」
		ELSE
			PRINTFORMW 「えへへ、手と手を重ねてハイタッチ！ さぁ、今日も元気にいこー☆」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「そっと手を握ってみたのだけれど……気付いちゃった？ えへへ、離したくないな……♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、男の子の手って骨張っててカッコいいわね……触れてるだけでドキドキしちゃうわ☆」
		ELSE
			PRINTFORMW 「ふふ、おはよう転校生くん。手を繋いだまま起きるのって、なんだかすごく照れちゃうね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・耳 (TFLAG:13 == 91) ---
IF TFLAG:13 == 91
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……って耳元で息を吹きかけちゃった☆ わっ、ビクッてした！ ふふふ、可愛い反応ね♪」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……耳たぶに甘噛みしてみたのだけれど♪ 転校生くん、身体をピクピクさせて愛しいなぁ☆」
		ELSE
			PRINTFORMW 「耳元でささやいちゃうね……大好きだよ、転校生くん。世界で一番愛してるわ♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「こしょこしょ……耳元でおはようの挨拶よ☆ ビクッとした顔がとってもキュートね♪」
		ELSEIF A == 1
			PRINTFORMW 「んふふ、耳たぶを優しくもみもみ……♪ 転校生くん、すっごく気持ちよさそうな顔してるわ☆」
		ELSE
			PRINTFORMW 「ふぅーって息を吹きかけてみたのだけれど！ えへへ、起きた起きた～☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・ノリ (TFLAG:13 == 92) ---
IF TFLAG:13 == 92
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おはよう転校生くん！ さぁ、今日もハイテンションでRock'n'Rollにいこー☆」
		ELSEIF A == 1
			PRINTFORMW 「イエーイ☆ 朝からノリノリで目覚ましセッションよ！ 転校生くん、ついてこれるかしら♪」
		ELSE
			PRINTFORMW 「ふふふ、あたしたちの愛のグルーヴは誰にも止められないのよ！ 今日も弾けていこうね☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっはよー！ ほらほら、ビートに合わせて身体を動かして！ 目覚めの体操よ☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、今日も一日ノリノリで過ごせそうな予感がするのだけれど！ 転校生くん、準備はオッケー？」
		ELSE
			PRINTFORMW 「んん、朝から元気いっぱいの転校生くんが見られて嬉しいな！ 最高のテンポでいこうね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・首筋 (TFLAG:13 == 93) ---
IF TFLAG:13 == 93
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……首筋にちゅってしてみたのだけれど……♪ 転校生くんの匂い、すっごく落ち着くの……」
		ELSEIF A == 1
			PRINTFORMW 「ちゅ……れろ……。ふふ、首筋に小さなキスマークをつけてあげたのよ☆ あたしの印ね♪」
		ELSE
			PRINTFORMW 「はうぅ……首筋に顔を埋めると、転校生くんの体温が直に伝わってきて幸せすぎるわ……☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん、首筋にすりすり……♪ 転校生くんの男の子らしい匂い、あたし大好きなの☆」
		ELSEIF A == 1
			PRINTFORMW 「ちゅっ……♪ 首筋にキスしちゃった！ ふふ、くすぐったそうに身悶える転校生くん、可愛いわね☆」
		ELSE
			PRINTFORMW 「えへへ、首元を優しく撫でてみたのだけれど……朝の甘えん坊タイム、許してくれるかしら♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・すり (TFLAG:13 == 105) ---
IF TFLAG:13 == 105
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「すりすり……んん、転校生くんに甘えたくなっちゃったのだけれど……受け止めてくれるかしら？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、猫ちゃんみたいに頬ずりしちゃうの☆ 転校生くんの肌、すっごくすべすべで気持ちいいわ♪」
		ELSE
			PRINTFORMW 「んー……すりすり♪ あたしの全部を転校生くんに擦り付けて、愛の匂いを染み込ませたいのよ☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、すりすりー☆ 恋人同士なんだから、朝からこれくらいスキンシップしてもいいわよね♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……転校生くんの胸元に顔をすりすり……♪ なんだかすごく安心するのだけれど☆」
		ELSE
			PRINTFORMW 「ふふ、頬っぺたすりすり大作戦よ！ ほら、転校生くんも笑顔になった☆」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ちょっぴり甘えてすりすりしてみたのだけれど……怒ってないかしら？ えへへ、嬉しいな♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、転校生くんに触れてると、胸の奥のモヤモヤが全部消えていくみたい……不思議ね☆」
		ELSE
			PRINTFORMW 「ふふ、おはよう転校生くん。朝から寄り添えるだけで、あたしは世界一幸せよ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝・足腰 (TFLAG:13 == 106) ---
IF TFLAG:13 == 106
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……昨日のセッションで足腰がふわふわしてるのだけれど……。転校生くん、支えてぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、足腰が立たないくらい愛された証拠ね☆ 転校生くん、お姫様抱っこで運んでほしいな♪」
		ELSE
			PRINTFORMW 「んんっ……腰に力が入らないよぉ……。でも、転校生くんの熱い愛を感じられて幸せなのだけれど☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うわわっ、つまずいちゃった……！ 昨夜の激しいのがまだ腰に残ってるのだけれど……照れちゃうわ☆」
		ELSEIF A == 1
			PRINTFORMW 「はぅ……足がカクカクしちゃう……。転校生くんが激しすぎるのがいけないんだからね☆ えへへ♪」
		ELSE
			PRINTFORMW 「んん、少し腰を揉んでくれるかしら？ ふふ、転校生くんの手でマッサージされたらすぐ治っちゃいそう☆」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……あ、足がもつれちゃった……っ。転校生くん、受け止めてくれてありがとう……っ」
		ELSEIF A == 1
			PRINTFORMW 「んん……身体が重くて起き上がれないのだけれど……転校生くん、手を引っ張ってくれるかしら？」
		ELSE
			PRINTFORMW 「ふふ、昨日の余韻が身体中に残ってて……なんだかフワフワ夢見心地なのだけれど☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 朝イベント: 朝乱交 (TFLAG:13 == 107) ---
IF TFLAG:13 == 107
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……み、みんな朝から元気すぎるのだけれど……っ！ でも転校生くんの傍は譲らないんだから☆」
		ELSEIF A == 1
			PRINTFORMW 「わわっ、あっちからもこっちからも手が伸びてくる……っ！ まるで大歓声のライブハウスね☆」
		ELSE
			PRINTFORMW 「ふふふ、みんなで愛し合うのも特別なアンサンブルね♪ 転校生くん、あたしともいっぱい愛し合ってね☆」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「まままま待って！ 朝からこんな大勢でイチャイチャするなんて……あたし、目が回っちゃうよぉ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「は！ ひ！ は！ ひ！……息が上がっちゃうのだけれど……っ！ 転校生くん、手を繋いでてぇ……っ！」
		ELSE
			PRINTFORMW 「ふぇぇ……みんなの熱気で部屋中がムンムンしてるわ……っ。朝からすごいセッションになっちゃったね☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁん……っ、みんなの肌が擦れ合って……朝から頭が蕩けちゃいそうなのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、誰の手かしら……っ、そこ弄られちゃうと……朝からイキ狂っちゃうよぉ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、大勢で絡み合うのって最高のリズムね……っ！ 転校生くん、あたしをもっとめちゃくちゃにしてぇ……っ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 成長イベント: 体力の成長 (TFLAG:13 == 28) ---
IF TFLAG:13 == 28
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん！ なんだか体力がついてきた気がするのだけれど！ 病院に通ってた頃のあたしとは大違いね☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、身体の芯からエネルギーが湧いてくるわ！ 転校生くんの愛の力ね☆ ありがとう♪」
		ELSE
			PRINTFORMW 「ベースを一日中弾いていてもへっちゃらよ☆ 転校生くんとずっと一緒にいたいから、もっと強くなるね！」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、あたし、体力がぐーんとアップしたみたい！ 転校生くん、見ててくれたかしら☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、息切れしにくくなったのだけれど！ これなら部活もイチャイチャも全力で頑張れちゃうわね☆」
		ELSE
			PRINTFORMW 「ふふ、健康になるって最高のリズムね♪ 転校生くんのおかげだよ、ありがとう☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 成長イベント: 気力の成長 (TFLAG:13 == 29) ---
IF TFLAG:13 == 29
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、気力満点！ どんな難曲もバッチリ弾きこなせそうな気分なのだけれど☆」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんが傍にいてくれるから、心がすっごく強くなれたのよ☆ 愛のパワーは無限大ね♪」
		ELSE
			PRINTFORMW 「んん、精神集中……完璧なグルーヴを感じるわ！ 転校生くん、あたしについてきてね☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「やる気いっぱい、気力充実よ☆ 転校生くん、今日も元気にRock'n'Rollしましょ♪」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、なんだか心がポカポカして、何でもできる気がするのだけれど！ 頑張るね☆」
		ELSE
			PRINTFORMW 「ふふ、転校生くんの笑顔を見ていると、気力がどんどん湧き上がってくるのよ☆ 不思議ね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- エンゲージリングを渡した時 (TFLAG:13 == 7) ---
IF TFLAG:13 == 7
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「これ……指輪……!? うそ……あたし、転校生くんのお嫁さんになれるの……？ はうう……嬉しくて涙が出ちゃうよぉ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「きらきら光って……すっごく綺麗……っ。転校生くん、あたしを一生離さないでね……！ 絶対に世界一幸せなお嫁さんになるから……っ！」
		ELSE
			PRINTFORMW 「薬指に……ぴったり……っ。あたしのハートのビートは、永遠に転校生くんのものよ……愛してる、愛してるよぉ……っ！」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えっ、エンゲージリング……!? 転校生くん、本気なの……？ ……ふふ、嬉しい……あたし、喜んで受けるわ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「はうう……指輪をもらえるなんて夢みたい……っ。転校生くんの気持ち、しっかりと受け止めたからね☆」
		ELSE
			PRINTFORMW 「指輪の誓い、絶対に忘れないわ☆ 転校生くん、あたしをずっと隣に置いてね……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わ、あたしに……指輪を……!? ど、どうしよう、心臓が爆発しそうなくらい嬉しいのだけれど……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇ……転校生くん、あたしで本当にいいのかしら……？ 嬉しい……大切に大切にするね……っ！」
		ELSE
			PRINTFORMW 「指輪が左手の薬指に……っ。転校生くん、あたし、絶対に転校生くんを幸せにしてみせるからね……っ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 助手可能になった瞬間 (TFLAG:13 == 31) ---
IF TFLAG:13 == 31
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あたしが助手……!? 転校生くんのサポート、全力で頑張るのだけれど☆ 任せてね！」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、最高のパートナーとして、転校生くんのリズムを支えてみせるわ☆ 一緒に頑張ろうね♪」
		ELSE
			PRINTFORMW 「助手として転校生くんのお役に立てるなんて光栄ね☆ 愛のセッション、バッチリ決めてみせるわよ！」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「助手になれたのね！ えへへ、軽音部の部長としての統率力、存分に発揮しちゃうわよ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、あたしで務まるかちょっとドキドキだけれど……転校生くんのためなら頑張るのだけれど☆」
		ELSE
			PRINTFORMW 「頼りにしてくれてありがとう！ 転校生くんの右腕として、しっかりサポートするわね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- おねしょ (TFLAG:13 == 49) ---
IF TFLAG:13 == 49
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……う、うわあああんっ！ おねしょしちゃったぁ……っ！ 恥ずかしい恥ずかしい～っ、見ないでぇ……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇん……シーツがびしょ濡れなのだけれど……っ！ 転校生くん、嫌いにならないでぇ……っ！」
		ELSE
			PRINTFORMW 「まままま待って、違うの！ お漏らししたんじゃないの……って言い訳できないよぉ……っ、ごめんなさいぃ……っ！」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃああっ!? な、なんでシーツが濡れてるの……!? あ、あたしがおねしょ……!? 嘘でしょぉ～っ！」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……恥ずかしくて顔から火が出そうなのだけれど……っ。転校生くん、誰にも言わないでね……っ！」
		ELSE
			PRINTFORMW 「は！ ひ！……あたまが真っ白になっちゃった……っ！ す、すぐにお洗濯してくるから見ちゃダメぇ～っ！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 炬燵で睡眠 (TFLAG:13 == 100) ---
IF TFLAG:13 == 100
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「むにゃ……炬燵、あったかくて最高なのだけれど……。転校生くん、一緒にぬくぬくしよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……出たくないよぉ……。転校生くんが炬燵の中で手を握ってくれるなら、起きてもいいけれど……☆」
		ELSE
			PRINTFORMW 「ふふふ、炬燵の中で足が絡み合って……すっごくポカポカして幸せね、転校生くん♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふわぁ……炬燵の魔力には敵わないのだけれど……。転校生くん、みかん取ってぇ……♪」
		ELSEIF A == 1
			PRINTFORMW 「んー……すやすや……。炬燵で丸くなる猫ちゃんになっちゃった気分ね☆ えへへ♪」
		ELSE
			PRINTFORMW 「ふふ、ふたりで炬燵に入ってると、時間の流れがゆっくりになるわね……心地いいなぁ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 素質変化・目覚め系（共通の書き方） ---
IF TFLAG:13 == 36 || TFLAG:13 == 77
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「胸の奥のモヤモヤが全部消えて……転校生くんへの愛で満たされていくのを感じるのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、あたしの心の扉が完全に開いたわ☆ 転校生くん、あたしのすべてを受け止めてね！」
		ELSE
			PRINTFORMW 「新しいメロディが心の中に響き渡ってるの……。転校生くん、あたしを愛してくれてありがとう☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「なんだか世界が鮮やかに見えるのだけれど！ 転校生くんへの想いが、あたしを変えてくれたのね☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、頑なだった心がすーっと溶けていくみたい……。転校生くん、これからもよろしくね♪」
		ELSE
			PRINTFORMW 「えへへ、素直になれた気がするの☆ 転校生くんのこと、もっともっと知りたいな♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（LUNCH_EXERCISE_1側） (TFLAG:13 == 1) ---
IF TFLAG:13 == 1
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、お昼休みの特別セッションね☆ 転校生くん、お腹がいっぱいになったら次は愛を満たしましょ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……お昼からこんなにイチャイチャしちゃって……午後の授業、集中できなくなっちゃうわ☆」
		ELSE
			PRINTFORMW 「はうぅ……転校生くんの温もり、お昼休みの最高のデザートね♪ いっぱい可愛がってぇ☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、食後の軽い運動……って、これ運動っていうよりイチャイチャじゃないかしら☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ……誰かに見られたらどうしよう……なんてドキドキするのも、ロックで刺激的ね♪」
		ELSE
			PRINTFORMW 「ふふ、お昼休みに転校生くんを独占できちゃうなんて、幸せすぎるのだけれど☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（LUNCH_EXERCISE_0側） (TFLAG:13 == 2) ---
IF TFLAG:13 == 2
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん、食後のスキンシップタイムね♪ 転校生くんにギュッて抱きしめてもらうの大好きなの☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、お昼休みのひととき、ふたりの愛を確かめ合う大切な時間よ☆ 大好きよ、転校生くん♪」
		ELSE
			PRINTFORMW 「ぽかぽか陽気の中でイチャイチャ……最高のリフレッシュね☆ 午後も頑張れちゃうわ！」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、お昼休みに寄り添ってお昼寝……じゃなくてスキンシップね♪ 嬉しいな☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、転校生くんの肩に頭をコテン……って乗せてみたのだけれど♪ 落ち着くわぁ☆」
		ELSE
			PRINTFORMW 「えへへ、ふたりだけの秘密の時間ね☆ 誰にも邪魔させないんだから♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 事後チェック（S系） (TFLAG:13 == 211) ---
IF TFLAG:13 == 211
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……っ、激しいセッションだったわね……っ。転校生くんの情熱的なビート、身体中に染み渡ったわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん……っ、少し乱暴に愛されるのも、ドキドキして嫌いじゃないのだけれど……ふふ、大好きよ♪」
		ELSE
			PRINTFORMW 「あぁ……っ、息がまだ整わないわ……。転校生くん、あたしをめちゃくちゃにしてくれてありがとう☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……す、すごかったのだけれど……っ！ 転校生くん、今日は一段と激しかったわね☆」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇ……身体中がジンジンしてるわ……。でも、転校生くんに激しく求められるの、すっごく嬉しかったよ♪」
		ELSE
			PRINTFORMW 「んっ……まだ身体が震えてるのだけれど……ぎゅって抱きしめて、落ち着かせてくれるかしら？」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁん……っ、激しく攻め立てられて、頭の中が弾け飛んじゃったわ……っ！ もっと激しいの、また頂戴ね……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……っ、全身が痺れて動けないのだけれど……っ。転校生くんの責め苦、最高のご褒美だったわ……っ♪」
		ELSE
			PRINTFORMW 「んくぅ……っ、こんなに痛気持ちいいの、癖になっちゃいそう……っ！ あたしをもっと壊してぇ……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……息が……っ！ 転校生くん、少し激しすぎてびっくりしちゃったけれど……愛されてるって感じたわ……っ」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……ちょっと痛かったけれど……転校生くんが夢中になってくれたなら、あたし耐えられるよ……っ」
		ELSE
			PRINTFORMW 「ふふ……激しい嵐が去った後みたいね……。転校生くん、優しく頭を撫でてほしいな……♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 事後チェック（L系） (TFLAG:13 == 212) ---
IF TFLAG:13 == 212
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……ふわふわと優しいメロディに包まれたみたい……♪ 転校生くんの優しい愛、心に染みたわ☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、温かくて甘い余韻ね……。転校生くんとひとつになれて、世界一幸せよ♪」
		ELSE
			PRINTFORMW 「ずっとこうして抱き合っていたいわね……転校生くんのぬくもり、離したくないのだけれど☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぁ……すごく優しく愛してもらえて、胸がいっぱいになっちゃった☆ ありがとう、転校生くん♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……とろけちゃいそうな余韻ね……。転校生くんの腕の中、本当にあったかいわ☆」
		ELSE
			PRINTFORMW 「えへへ、幸せすぎてフワフワ浮いちゃいそう♪ 転校生くん、大好きだよ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（レズ分岐） (TFLAG:13 == 215) ---
IF TFLAG:13 == 215
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……女の子同士なのに、こんなにドキドキしちゃうなんて……クロちゃんには内緒なのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……柔らかくて甘い香りに包まれて……頭がクラクラしちゃうわ☆ 素敵なセッションね♪」
		ELSE
			PRINTFORMW 「ふふふ、女の子同士のアンサンブルも、繊細で奥深いグルーヴがあるのね……蕩けちゃいそうだわ☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わ、女の子同士でこんなこと……っ！ なんだか新しい扉が開いちゃった気分なのだけれど☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ……肌がすべすべで、触り心地がすごくいいわね……ふふ、ちょっと癖になりそうかも♪」
		ELSE
			PRINTFORMW 「えへへ、秘密のガールズセッションね☆ ふたりだけの秘密にしておこうね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 昼食後の運動（押し倒し） (TFLAG:13 == 216) ---
IF TFLAG:13 == 216
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えいっ☆ 押し倒しちゃった！ 転校生くん、お昼休みもあたしに付き合ってね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、もう逃がさないわよ？ 転校生くんが魅力的すぎるのがいけないんだからね☆」
		ELSE
			PRINTFORMW 「んん、上から覆いかぶさっちゃった♪ 転校生くんの全部、あたしが独り占めするのよ☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わわっ、つまずいて倒れ込んじゃった……って、ちょうどいい体勢ね☆ このままイチャイチャしよ♪」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、我慢できなくなっちゃったのだけれど！ 転校生くん、あたしのお相手してね☆」
		ELSE
			PRINTFORMW 「ふふ、押し倒しちゃったけれど、怒ってない？ 転校生くんに甘えたかったのよ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 行事後のイチャイチャ (TFLAG:13 == 4) ---
IF TFLAG:13 == 4
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ライブの後みたいに心臓が高鳴ってるのだけれど……ギュッてして？ 転校生くんの愛で満たしてほしいの☆」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、行事の大成功をお祝いして、ふたりだけのアンコールセッションね☆ 朝まで愛し合おうね♪」
		ELSE
			PRINTFORMW 「んん、行事の熱気配がまだ身体に残ってるわ……。転校生くん、あたしを優しく抱きしめて……っ」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「今日一日、すっごく楽しかったね！ 行事の締めくくりは、やっぱり転校生くんとのイチャイチャよね☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、ふたりで頑張ったご褒美に、いっぱいギュッてしてほしいのだけれど♪」
		ELSE
			PRINTFORMW 「ふふ、行事の疲れも、転校生くんの笑顔を見たら全部吹き飛んじゃったわ☆ 大好きよ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「行事の興奮が冷めなくて、胸がドキドキしてるの……。転校生くん、もう少し傍にいてくれるかしら？」
		ELSEIF A == 1
			PRINTFORMW 「んん、転校生くんと一緒に過ごせて最高の思い出になったわ☆ これからもずっと一緒がいいな♪」
		ELSE
			PRINTFORMW 「ふふ、お疲れ様！ 転校生くんのがんばり、あたしが一番近くで見てたんだからね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 調教後セックス（挿入あり） (TFLAG:13 == 213) ---
IF TFLAG:13 == 213
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んんっ……あぁ……♪ 調教の後なのに、また繋がれるなんて……幸せすぎて天に昇っちゃいそうよ☆」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……っ、奥まで入ってきて……っ。転校生くんの愛の証、あたしの中にいっぱい注ぎ込んでぇ……っ！」
		ELSE
			PRINTFORMW 「ふふふ、ふたりで奏でる本当のラストナンバーね☆ 転校生くん、愛してる、愛してるわ……っ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ、ふぁ……っ！ 転校生くんに抱かれると、身体の力が全部抜けちゃうのだけれど……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「あぁ……っ、奥を突かれるたびに、ハートがキュンキュンしちゃうわ……もっと抱きしめてぇ☆」
		ELSE
			PRINTFORMW 「えへへ、調教が終わっても離れられないなんて……あたしたち、本当に相性バッチリね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁんっ……奥を激しく突かれながら、頭が真っ白になっちゃう……っ！ もっと激しく犯してぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、熱い蜜が溢れ出て止まらないの……っ！ 転校生くん、全部あたしに注ぎ込んでぇ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、じゅぷじゅぷって音が最高のエクスタシーね……っ！ 一緒に果てましょぉ……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぅ……っ、優しく抱いてくれてありがとう……。転校生くんの温もり、すっごく安心するのだけれど……♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……っ、繋がってる部分が熱くて……胸がいっぱいになっちゃうわ。転校生くん、大好き……っ」
		ELSE
			PRINTFORMW 「ふふ、調教の後の甘い時間……大切にしたいな。転校生くん、ぎゅーってしててね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 調教後セックス（挿入なし） (TFLAG:13 == 214) ---
IF TFLAG:13 == 214
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……肌と肌を擦り合わせるだけでも、愛のビートがビンビン伝わってくるわ☆ 幸せよ、転校生くん♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、お口や手で優しくご奉仕してあげるね☆ 転校生くんが気持ちよくなってくれるのが一番嬉しいの♪」
		ELSE
			PRINTFORMW 「ぎゅーっ……調教の後、こうして寄り添う時間が一番の宝物なのだけれど☆ 愛してるわ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、手や胸でスリスリしてあげるね♪ 転校生くん、すごく気持ちよさそうな顔してるわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ、挿れなくてもこんなにイチャイチャできるなんて、あたしたち本当に仲良しね♪」
		ELSE
			PRINTFORMW 「ふふ、身体を寄せ合って体温を感じるの……すっごく落ち着くのだけれど☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……っ、挿れなくても身体が疼いて止まらないの……擦り付けて、もっと焦らしてぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……お口でたっぷり吸い出してあげるね……っ。転校生くんの熱い精液、全部飲ませてぇ……っ♪」
		ELSE
			PRINTFORMW 「あぁん……っ、太ももで挟んで擦るだけでも、あたしまでイッちゃいそうなのだけれど……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ、優しく撫で合っこしましょ☆ 転校生くんに触れてもらえるだけで、すごく幸せよ♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……調教の疲れも、こうして寄り添っていれば癒やされちゃうわね☆ ありがとう、転校生くん♪」
		ELSE
			PRINTFORMW 「えへへ、手をつないでまったりするの、大好きなのだけれど☆ ずっとこうしていたいな♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い (TFLAG:13 == 5) ---
IF TFLAG:13 == 5
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、夜這いに来ちゃった☆ 転校生くんの温もりが恋しくて我慢できなかったのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「んん、忍び足で入ってきたの☆ 今夜は朝まで、ふたりだけの秘密のオールナイトセッションよ♪」
		ELSE
			PRINTFORMW 「お布団に潜り込んじゃった♪ 転校生くん、あたしを温めてくれるかしら？ えへへ、大好きよ☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「こっそり来ちゃった☆ 転校生くん、起きてる？ 一緒に寝たくて来ちゃったのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、夜這いなんてロックで刺激的じゃない？ 恋人同士なんだから大目に見てね☆」
		ELSE
			PRINTFORMW 「んん、隣に入ってもいいかしら？ 転校生くんの匂いを嗅ぎながら眠りたいのよ☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふ……身体が疼いて眠れなかったの……転校生くん、あたしを朝までめちゃくちゃにしてぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……寝てる転校生くんに跨がっちゃった……朝までイキ狂うセッションをしましょ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……我慢できないの……転校生くんの熱いところ、あたしの奥に全部頂戴……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あ、あのね……ひとりで寝るのが寂しくなっちゃって……お邪魔してもいいかしら……？」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇ、心臓が爆発しそうなくらい緊張したけれど……転校生くんに会いたかったの☆」
		ELSE
			PRINTFORMW 「んん……少しだけ隣にいさせて？ 転校生くんの顔を見てると、すごく安心するのよ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い（派生） (TFLAG:13 == 104) ---
IF TFLAG:13 == 104
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んんっ……お布団の中で繋がるのって、すっごく密着感があって最高ね……っ☆ 愛してるわ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、夜の帳の中で刻む愛のビート……ふたりだけの秘密の協奏曲ね☆ 激しくしてぇ……っ♪」
		ELSE
			PRINTFORMW 「あぁ……っ、転校生くんの重みを感じながら愛されるの、大好きなのだけれど……っ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はぅ……っ、夜這いに来たのに、あたしの方が攻められちゃってる……っ！ でも嬉しいな☆」
		ELSEIF A == 1
			PRINTFORMW 「んっ、あぁっ……♪ 静かにしなきゃいけないのに、気持ちよすぎて声が出ちゃうよぉ……っ」
		ELSE
			PRINTFORMW 「えへへ、夜更けのセッション大成功ね☆ 転校生くん、もっとぎゅーってしてぇ♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁんっ……夜の奥深いところで突かれると、狂っちゃいそうなの……っ！ もっと激しくしてぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んくぅ……っ、声が出ちゃうのを手で抑えながらイくの、すっごく興奮するわ……っ♪」
		ELSE
			PRINTFORMW 「はぁ……っ、朝まで何度もイカせてぇ……っ！ 転校生くんの全部を貪り尽くしたいの……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、暗闇の中で肌が触れ合うと、すごくドキドキするわ……。転校生くん、優しいね……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、夜の静けさの中で、転校生くんの息遣いだけが聞こえるの……なんだか夢みたい☆」
		ELSE
			PRINTFORMW 「はうぅ……こんなに幸せな夜があるなんて……転校生くん、傍にいてくれてありがとう☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- C感覚の敏感化 (TFLAG:13 == 217) ---
IF TFLAG:13 == 217
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……っ、ここ、ちょっと触れられただけでビクッてしちゃうのだけれど……っ！ 転校生くんのせいよ☆」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……敏感になりすぎて、下着が擦れるだけで変な声が出ちゃうの……責任取ってね♪」
		ELSE
			PRINTFORMW 「ふふふ、転校生くんに開発されちゃった証拠ね☆ 敏感なところ、優しく弄ってほしいな♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃんっ!? そ、そこ触っちゃダメぇ……っ！ なんだかすっごく敏感になっちゃってるのよ……っ」
		ELSEIF A == 1
			PRINTFORMW 「んくっ……指先でツンってされただけで、身体が跳ねちゃう……っ。恥ずかしいよぉ☆」
		ELSE
			PRINTFORMW 「えへへ、転校生くん好みの身体に変わっていってるのかしら……？ ドキドキしちゃうわ♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- V感覚の敏感化 (TFLAG:13 == 218) ---
IF TFLAG:13 == 218
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あぁ……っ、奥の奥までじんじん疼いて……転校生くんのものを受け入れる準備がいつでもできちゃうの……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、あたしの中が転校生くんを欲しがって、きゅんきゅん鳴いてるのよ☆ 早く埋めてぇ……っ♪」
		ELSE
			PRINTFORMW 「はうぅ……奥を撫でられるだけで、腰が勝手に動いちゃうのだけれど……っ！ 愛してるわ☆」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……中が熱くて、ちょっと指が入っただけでも蕩けちゃいそうなの……っ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇ……奥が敏感になりすぎて、歩くたびにフワフワしちゃうよぉ……転校生くん、支えて☆」
		ELSE
			PRINTFORMW 「えへへ、あたしの中、すっかり転校生くん色に染められちゃったみたいね……嬉しいな♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- A感覚の敏感化 (TFLAG:13 == 82) ---
IF TFLAG:13 == 82
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「は！ ひ！……お、お尻の方まで敏感になっちゃうなんて……っ！ 転校生くん、あたしをどうする気かしら……っ☆」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……後ろを触られると、背筋に電流が走るみたい……っ。恥ずかしいけれど、愛しいわ♪」
		ELSE
			PRINTFORMW 「ふふふ、未知のメロディが開拓されちゃった気分ね☆ 転校生くんなら……後ろも許しちゃうかも♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃあっ!? お、お尻はダメぇ……っ！ なんだか変な感じがして、ゾクゾクしちゃうのよ……っ」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……後ろまで開発されちゃうなんて、ロック少女の名が廃るのだけれど……っ。でも気持ちいいの……っ」
		ELSE
			PRINTFORMW 「えへへ、恥ずかしいところまで敏感になっちゃったけれど……転校生くんに見せるなら怖くないわ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- B感覚の敏感化 (TFLAG:13 == 220) ---
IF TFLAG:13 == 220
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……胸の先がピンって尖って、ジンジン痺れてるの……っ。転校生くん、吸ってぇ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んんっ……シャツが擦れるだけで息が乱れちゃうのだけれど……っ！ 転校生くんの愛のしるしね☆」
		ELSE
			PRINTFORMW 「ふふふ、胸の鼓動と一緒に、先端の疼きがビートを刻んでるわ☆ 優しく摘んでほしいな♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あっ……胸を触られただけで、腰の奥がツンって痛くなっちゃうの……すっごく敏感だわ☆」
		ELSEIF A == 1
			PRINTFORMW 「ふぇぇ、あたしの小さな胸がこんなに敏感になるなんて……転校生くんの魔法かしら☆」
		ELSE
			PRINTFORMW 「えへへ、胸を愛撫されるの大好きになっちゃった♪ 転校生くん、もっと可愛がってね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- [自慰しやすい]取得 (TFLAG:13 == 224) ---
IF TFLAG:13 == 224
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「はうう……転校生くんのことを考えると、ひとりの夜でも身体が疼いて手が伸びちゃうのよ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……自分で慰めても、転校生くんに触られてるみたいに感じちゃうの……愛の力ね☆」
		ELSE
			PRINTFORMW 「ふふふ、あたしの指先が転校生くんの愛を思い出して勝手に動いちゃうの☆ 恥ずかしいけれど幸せよ♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……最近、ひとりの時でもムラムラしちゃって困るのだけれど……転校生くんのせいなんだからね☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、自慰する時も転校生くんの声を思い浮かべちゃうの☆ 早く会いたいな♪」
		ELSE
			PRINTFORMW 「ふふ、すっかりスケベな身体になっちゃったかも……でも、転校生くんに愛されるためなら大歓迎よ☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- [両刀]取得 (TFLAG:13 == 225) ---
IF TFLAG:13 == 225
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「女の子の魅力もちょっぴり分かっちゃったけれど……あたしの本命は転校生くんだけよ☆ 安心してね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふふ、愛のメロディには性別なんて関係ないのね！ でも転校生くんとのデュエットが世界一よ☆」
		ELSE
			PRINTFORMW 「んん、広い視野で愛を感じられるようになったわ☆ 転校生くん、あたしを導いてくれてありがとう♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わわっ、女の子を見てもドキドキしちゃうようになっちゃった……！ 新しい自分を発見ね☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、クロちゃんには言えないけれど……女の子同士のスキンシップも素敵かも☆」
		ELSE
			PRINTFORMW 「ふふ、恋のアンテナが広がったみたい♪ でも一番大好きなのは転校生くんだからね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- [サド]取得 (TFLAG:13 == 222) ---
IF TFLAG:13 == 222
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ……転校生くんの困った顔を見てると、ゾクゾクするような歓びが湧いてきちゃうわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、あたしがリードして、転校生くんを徹底的にお仕置きしちゃおうかしら♪ 覚悟してね☆」
		ELSE
			PRINTFORMW 「愛ゆえのイジメよ☆ 転校生くんが可愛い悲鳴をあげるたび、あたしのハートが熱くなるの♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、転校生くんを焦らしちゃうの、なんだかすごく楽しいのだけれど♪ いじわるかな？」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、もっと苦しそうな、気持ちよさそうな顔を見せて？ あたしがぜーんぶ弄ってあげる☆」
		ELSE
			PRINTFORMW 「ロックな女王様気分ね☆ 転校生くん、あたしの命令には絶対服従よ♪ なんてね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 主人公の[マゾ]取得（彼女の反応） (TFLAG:13 == 223) ---
IF TFLAG:13 == 223
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くん、攻められるのが大好きなのね……♪ ふふふ、あたしが望み通りたっぷり可愛がってあげるわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、痛気持ちいいのが癖になっちゃったのかしら？ 愛する転校生くんのためなら、とことん責めてあげるね♪」
		ELSE
			PRINTFORMW 「嬉しそうに身悶える転校生くん、すっごく愛しいわ……☆ あたしの愛のムチ、たっぷり味わってね♪」
		ENDIF
	ELSE	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わ、転校生くん、いじめられると喜んでる……!? ふふ、意外な一面を見ちゃったわね☆」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、あたしに責められるのがそんなに気持ちいいの？ じゃあ、もっと激しくいっちゃおうかしら☆」
		ELSE
			PRINTFORMW 「ふふ、可愛いMっ子ちゃんね♪ あたしが優しく、時に激しく調教してあげるからね☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- キス夜這い (TFLAG:13 == 76) ---
IF TFLAG:13 == 76
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん……ちゅっ……♪ ふふ、寝息に重ねてそっとキスしちゃった。おやすみ、転校生くん……愛してるわ☆」
		ELSEIF A == 1
			PRINTFORMW 「ちゅ……んむ……。唇を重ねるだけで、夜の静けさが愛のメロディに変わるの……大好きよ♪」
		ELSE
			PRINTFORMW 「んちゅ……っ、ぷはっ。……起こしちゃったかしら？ ふふ、転校生くんの唇、あたしの特等席ね☆」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……ちゅ……♪ 夜のキスって、昼間よりずっとドキドキするわね……おやすみなさい、転校生くん☆」
		ELSEIF A == 1
			PRINTFORMW 「ちゅっ☆ えへへ、眠り姫ならぬ眠り王子を起こすキスよ♪ まだ寝てていいからね☆」
		ELSE
			PRINTFORMW 「ふふ、唇が触れ合う音……静かな夜に響いて、なんだかロマンチックね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んちゅ……じゅる……っ♪ 眠っている転校生くんの口の中、あたしの舌で探検しちゃった……っ」
		ELSEIF A == 1
			PRINTFORMW 「ちゅぷ……れろ……っ、夜這いのキスだけでこんなに熱くなっちゃうなんて……身体が疼いて止まらないわ……っ」
		ELSE
			PRINTFORMW 「はぁ……んむっ……♪ 唾液を絡め合うたび、夜の闇に溶けていっちゃいそうなの……っ」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ちゅっ。……ふぇぇ、心臓がトクンって跳ねちゃった……！ 転校生くん、気付いてないわよね……？」
		ELSEIF A == 1
			PRINTFORMW 「ん……そっと触れるだけのキス……。夢の中で、あたしとデートしてくれてるといいな♪」
		ELSE
			PRINTFORMW 「ふふ、おやすみなさいのキスよ。明日も転校生くんの笑顔がたくさん見られますように……☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 添い寝 (TFLAG:13 == 80) ---
IF TFLAG:13 == 80
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんの隣、世界で一番落ち着く場所なのだけれど……おやすみなさい、大好きだよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ぎゅーっ……♪ 転校生くんの腕枕、あったかくて最高ね。朝までずっと抱きしめていてね☆」
		ELSE
			PRINTFORMW 「ふふふ、ふたりの心拍音がひとつに重なって……優しい子守唄になるわ☆ 愛してるわ、転校生くん♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、一緒に寝よ☆ 転校生くんの体温を感じながら眠れるなんて、幸せすぎるのだけれど♪」
		ELSEIF A == 1
			PRINTFORMW 「んん……お布団の中であったかいね。明日も一緒に楽しい一日にしようね☆」
		ELSE
			PRINTFORMW 「ふふ、腕枕ありがとう♪ 転校生くんの優しい温もりに包まれて、いい夢が見られそうよ☆」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……肌を密着させて寝るの、すっごく興奮しちゃう……夜中に襲っちゃったらごめんね……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……転校生くんの熱い吐息がかかるたび、下腹部がじくじく疼いて眠れなくなっちゃうわ……っ」
		ELSE
			PRINTFORMW 「ふふ、添い寝だけで終わるかしら……？ あたしの身体、転校生くんを求めてうずうずしてるのよ……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「お邪魔しまーす……えへへ、隣に入っちゃった♪ 転校生くんの温もり、すっごく安心するわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、寝顔がすぐ近くにあってドキドキしちゃうけれど……おやすみなさい、転校生くん♪」
		ELSE
			PRINTFORMW 「ふふ、こんな風に寄り添って眠れるなんて夢みたい……。素敵な夜をありがとう☆」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 奉仕事後 (TFLAG:13 == 97) ---
IF TFLAG:13 == 97
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふふ、あたしのご奉仕セッション、満足してもらえたかしら？ 転校生くんの喜ぶ顔が見られて最高よ☆」
		ELSEIF A == 1
			PRINTFORMW 「んちゅ……お口の周りを拭いてくれたのね、ありがとう♪ 転校生くんのためなら何だってしちゃうわ☆」
		ELSE
			PRINTFORMW 「はうぅ……転校生くんを気持ちよくできた達成感で、胸がいっぱいなのだけれど☆ 愛してるわ♪」
		ENDIF
	ELSEIF TALENT:153	; 【恋人】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、あたしのご奉仕、上手だったでしょ？ 転校生くんが蕩けてくれて嬉しかったな☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、一生懸命お世話したからちょっと疲れちゃった……今度は転校生くんがギュッてしてね♪」
		ELSE
			PRINTFORMW 「ふふ、恋人のために尽くすのって、すごく甘いグルーヴを感じるわね☆ またしてあげるね♪」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「じゅる……っ、お口の中に残った転校生くんの味、ぜんぶ飲み干しちゃった……すっごく美味しかったわ……っ♪」
		ELSEIF A == 1
			PRINTFORMW 「はぁ……奉仕してるあたし自身が一番興奮しちゃったのだけれど……次はあたしを可愛がってぇ……っ♪」
		ELSE
			PRINTFORMW 「んくぅ……っ、精液まみれのお口でキスしてあげる……ふふ、もっともっと奉仕させてぇ……っ♪」
		ENDIF
	ELSE	; 【恋慕のみ】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……上手くできたかしら？ 転校生くんに喜んでもらえたなら、あたし頑張った甲斐があるわ☆」
		ELSEIF A == 1
			PRINTFORMW 「んん、ちょっと恥ずかしかったけれど……転校生くんの気持ちいい顔が見られて幸せよ♪」
		ELSE
			PRINTFORMW 「えへへ、お粗末さまでした☆ 転校生くんが望むなら、いつでもご奉仕しちゃうからね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF
'''

def main():
    with open('ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB', 'rb') as f:
        text = f.read().decode('cp932')

    idx_self = text.find('@SELF_KOJO_ADD_K66')
    idx_faint = text.find('@KOJO_FAINT_K66')
    assert idx_self != -1 and idx_faint != -1

    new_self_block = get_char66_self_kojo()
    new_text = text[:idx_self] + new_self_block + text[idx_faint:]
    new_text = new_text.replace('\r\n', '\n').replace('\r', '\n')
    lines = new_text.split('\n')

    with open('ERB/CHAR/CHAR_66_曽根セイラ_新設.ERB', 'wb') as f:
        f.write('\r\n'.join(lines).encode('cp932'))

    print("Part 3 (SELF_KOJO_ADD_K66) applied successfully!")

if __name__ == '__main__':
    main()
