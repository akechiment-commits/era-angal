# -*- coding: utf-8 -*-
import sys

# Script to apply Part 4 to Part 10 for CHAR_67 (日滝ましろ)
with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'rb') as f:
    text = f.read().decode('cp932')

lines = text.splitlines(keepends=True)

# Find start of @KOJO_FAINT_K67 and end of @COM310_K67
idx_faint = None
idx_hated_com = None

for i, l in enumerate(lines):
    if l.startswith('@KOJO_FAINT_K67'):
        idx_faint = i
    elif l.startswith('@KOJO_HATED_COM_K67'):
        idx_hated_com = i
        break

assert idx_faint is not None and idx_hated_com is not None, "Part 4-10 range not found"

new_part4_10 = """@KOJO_FAINT_K67, ARG
; ◆書き方: 状況に応じた台詞。
SELECTCASE ARG

CASE 0
;--- 気絶の瞬間（限界を迎える直前） ---
; ▼ 状況: 調教・ウフフ中に体力が尽き、意識を失う直前の一言。短く、途切れるように。
; ◆書き方: 倒れる直前の一言。主人公の名を呼ぶ、謝る、何か言いかけて途切れる形が合う。短く。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あぅ……っ、目の前が真っ暗に……っ。転校生くん、ごめんな……最後まで……応援できなくて……っ」
	ELSEIF A == 1
		PRINTFORMW 「力が……抜けちゃうぞ……っ。転校生くん……大好き……だか……ら……」
	ELSE
		PRINTFORMW 「スタミナ切れ……だ……っ。転校生くん……ギュッて……して……っ」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふらふらするぞ……っ。転校生くん……私、もう立っていられない……っ」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……頭がクラクラする……っ。転校生くん、倒れちゃうぞ……受け止めて……っ」
	ELSE
		PRINTFORMW 「限界……かも……っ。ごめんな……転校生くん……っ」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「う……っ、スタミナ切れ……か……？ チア部団長が気絶するなんて……不覚だ……っ」
	ELSEIF A == 1
		PRINTFORMW 「ばたり……っ。すまん……少し……休ませて……くれ……」
	ELSE
		PRINTFORMW 「くっ……足に力が入らないぞ……っ。ダメだ……意識が……っ」
	ENDIF
ENDIF

CASE 1
;--- 目覚め・処女の喪失 ---
; ▼ 状況: 目覚めたら、意識のない間に処女を失っていたと気づく場面（AFTERTRA の破魔1）。
; ◆書き方: 衝撃と無念。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「目が覚めたら……えっ!? 私のお股が……っ!? 転校生くん、私……寝てる間に……っ!? うぅ……初めてはおまえとちゃんと起きてる時にしたかったぞぉ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「血が出てる……っ。転校生くん、私……おまえに捧げられたのかな……？ 嬉しいけど……ちゃんと覚えていたかったぞぉ……っ！」
	ELSE
		PRINTFORMW 「うわぁぁん！ 初めての瞬間、気絶してたなんてチア部団長一生の不覚だぁ……っ！ でも転校生くんなら……許しちゃうぞ……っ」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「う、嘘だろ……っ!? 処女が……なくなってる……っ!? 転校生くん、私……ダメダメ人間になっちゃったのか……っ!? うわあああん！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん……どうして私が寝てる間に……っ!? 私、起きてる時におまえと結ばれたかったのに……っ！」
	ELSE
		PRINTFORMW 「お股が痛いぞ……っ。大切な初めてを……こんな形で……っ。うぅ……転校生くんのバカぁ……っ！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「な、何が起きたんだ……っ!? 痛いし……血が出てるぞ……っ!? 転校生くん、まさか私が寝てる間に悪戯したのかっ!?」
	ELSEIF A == 1
		PRINTFORMW 「私の処女が……奪われてる……っ!? 意識のない相手に手を出すなんて、チアマンシップにもとるぞぉ……っ！」
	ELSE
		PRINTFORMW 「うわぁぁん！ 私の初めてが……知らない間に消えちゃったぁ……っ！ 転校生くん、ひどすぎるぞぉ……っ！」
	ENDIF
ENDIF

CASE 2
;--- 目覚め・精液の残留 ---
; ▼ 状況: 胎内に残る精液の感触で、気絶中の行為に気づく場面（AFTERTRA の破魔2）。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ん……っ、お腹の奥が……ぽかぽかしてるぞ……？ 転校生くん……寝てる私のなかに、いっぱい出してくれたのか……っ？ えへへ、ちょっと嬉しいかも☆」
	ELSEIF A == 1
		PRINTFORMW 「あたたかいものが垂れてくる……っ。おまえのエキス、身体の奥まで届いたぞ☆ 私たち、心も身体も繋がったんだな♪」
	ELSE
		PRINTFORMW 「転校生くん……おまえの愛が、身体の中にたっぷり残ってるぞ……っ。今度は起きてる時に、もっといっぱいちょうだいな☆」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お腹の中に……熱いものが……っ!? 転校生くん、私が出せない間に出しちゃったのか……っ!? 恥ずかしいぞぉ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……白くてどろっとしたものが……っ。転校生くん……寝てる私に中出しするなんて、エッチすぎるぞぉ……っ！」
	ELSE
		PRINTFORMW 「身体が熱い……っ。おまえの精液で満たされてるなんて……嬉しいけど、恥ずかしくて顔から火が出そうだぞ☆」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うわっ!? 何だこれ、ドロッとしたものが……っ！ 転校生くん、おまえ私に何を注ぎ込んだんだっ!?」
	ELSEIF A == 1
		PRINTFORMW 「ひゃぅっ!? な、中出しされてる……っ!? 気絶してる間に何回出したんだよぉ……っ！」
	ELSE
		PRINTFORMW 「お腹が重たいぞ……。転校生くん、こんなにたっぷり出すなんて……私を妊娠させる気かっ!?」
	ENDIF
ENDIF

CASE 3
;--- 目覚め・傷痕の残留 ---
; ▼ 状況: 身体の傷痕から、気絶している間の行為に気づく場面（AFTERTRA の破魔3）。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「身体じゅうにキスマークがいっぱいだぞ……っ！ おまえ、寝てる私をこんなに愛してくれたのか……むふふ、照れちゃうな☆」
	ELSEIF A == 1
		PRINTFORMW 「赤い痕がプチプチついてる！ 転校生くんの噛み痕だな☆ 私の身体がおまえのキャンバスみたいだぞ〜♪」
	ELSE
		PRINTFORMW 「あちこち痛痒いぞ……っ。転校生くんの情熱の証拠だな！ よぉし、消えるまで自慢してやるぞ☆」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「赤い痕がたくさんついてる……っ！ 転校生くんの仕業だな!? もうっ、起きているときに付けてくれればいいのに……っ！」
	ELSEIF A == 1
		PRINTFORMW 「ひゃっ、胸やお尻にキスマークが……っ！ 転校生くん、寝てる私を弄び放題だったのか……恥ずかしいぞぉ！」
	ELSE
		PRINTFORMW 「うぅ……これじゃチアの練習着を着たら見えちゃうじゃないか！ 転校生くんの独占欲、すごいんだから☆」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「痛たた……身体じゅうにアザや噛み痕が……っ！ 転校生くん、寝込みを襲うなんてチアマンシップに反するぞ！」
	ELSEIF A == 1
		PRINTFORMW 「キスマークだらけじゃないか！ これじゃ春風団員に突っ込まれちゃうぞ……どうしてくれるんだ！」
	ELSE
		PRINTFORMW 「うわぁ、全身真っ赤だ！ 転校生くん、私をオモチャにして遊んだだろっ!? 怒るぞ〜っ！」
	ENDIF
ENDIF

CASE 4
;--- 気絶中懐妊発覚 ---
; ▼ 状況: 気絶中の性交で妊娠したと知らされた場面。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「えっ……私のお腹の中に、赤ちゃんが……っ!? 意識のない間のことだけど……転校生くんと私の赤ちゃんなら、全力で愛して育てるぞ〜っ！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんと私の子ども……！ 嬉しいぞ、すごく嬉しい！ 世界一元気なチアっ子に育てような☆ ぎゅうう〜♪」
	ELSE
		PRINTFORMW 「命を授かったんだな……！ おまえの子を産めるなんて、私、世界一の幸せ者だぞ！ ずっと一緒にいてくれよな☆」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「私、お母さんになるのか……っ!? 転校生くんの子を身ごもるなんて……うぅ、嬉しいけどびっくりだぞぉ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんの赤ちゃん……！ 私なんかがちゃんと育てられるかな……っ。でも、おまえと一緒なら頑張れるぞ！」
	ELSE
		PRINTFORMW 「気絶してる間に宿った命だけど……転校生くんの血を引いてるんだな。大切にするぞ……約束だ！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「嘘だろ……っ!? 私が妊娠……っ!? 転校生くん、責任取ってくれるんだろうなっ!? 逃げたら許さないぞ！」
	ELSEIF A == 1
		PRINTFORMW 「赤ちゃんができたって本当か……っ!? 私、まだチア部も高校生活もあるのに……どうなっちゃうんだぁ〜っ!?」
	ELSE
		PRINTFORMW 「うわぁぁん！ 意識のない間にお母さんにされちゃったぁ〜っ！ 転校生くん、一生かけて面倒見ろよなっ！」
	ENDIF
ENDIF

CASE 5
;--- 衰弱療養中（お休み）に入る際 ---
; ▼ 状況: 体力を使い果たして療養（お休み）に入る際の一言。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ごめんな転校生くん、今日はもう動けないぞ……。少し休んだら、また世界一の元気をお届けしてやるからな☆ 待っててくれ！」
	ELSEIF A == 1
		PRINTFORMW 「おまえの腕の中で眠りたいぞ……ギュッとしててくれ……。起きたら、またいっぱいチュウしようぜ☆」
	ELSE
		PRINTFORMW 「ふふっ、愛されすぎて電池切れだぁ……☆ 転校生くん、大好きだぞ……おやすみ……」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うぅ……チア部団長失格だぁ……。転校生くん、看病してくれてありがとうな……大好きだぞ……っ」
	ELSEIF A == 1
		PRINTFORMW 「少し横になるぞ……。転校生くん、そばにいてくれたら嬉しいな……えへへ☆」
	ELSE
		PRINTFORMW 「情けないところ見せちゃったな……。すぐに回復するから、おまえも無理するなよな！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ぐぬぬ……完全にエネルギー切れだ……。少し保健室で寝てくるぞ……転校生くんも無理するなよな！」
	ELSEIF A == 1
		PRINTFORMW 「チア部団長、一時休戦だ！ 体力回復したら特訓再開だからな、覚悟しておけよ☆」
	ELSE
		PRINTFORMW 「はは……足が棒みたいだぞ。ちょっと倒れ込んで休ませてもらうぞ……」
	ENDIF
ENDIF

CASE 6
;--- 療養復帰 ---
; ▼ 状況: 療養を終えて復帰した際の一言。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「復活だぁ〜っ！ 転校生くん、心配かけて悪かったな！ エネルギータンク満タン、今日からまた全力で愛して応援してやるぞ〜っ☆ ぎゅうう♪」
	ELSEIF A == 1
		PRINTFORMW 「転校生く〜んっ☆ 会いたかったぞ！ 寂しかった分、お礼にチュウしてやる！ むっちゅ♪ むぅっちゅ♪」
	ELSE
		PRINTFORMW 「おまえの愛のおかげで全快だ！ 今日も明日も明後日も、私がおまえの専属チアリーダーだからな☆」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「お待たせ転校生くん！ もうすっかり元気になったぞ！ 今日からまた一緒にいっぱい青春しようぜ☆」
	ELSEIF A == 1
		PRINTFORMW 「看病してくれたお礼を言わなくちゃな！ 転校生くん、本当にありがとう！ 大好きだぞ〜っ♪」
	ELSE
		PRINTFORMW 「復活完了だ！ 転校生くんの顔を見たら、もっと元気になっちゃったぞ☆ さぁ、何して遊ぶ!?」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「完全復活だ！ 心配したか転校生くん？ あっはっは、私のタフさを侮るなよな☆ さぁ、今日も元気にいこう！」
	ELSEIF A == 1
		PRINTFORMW 「チア部団長・日滝ましろ、戦線復帰だ！ パッキャマラドゥ☆ 今日もグラウンドを駆け回るぞ！」
	ELSE
		PRINTFORMW 「すっかり良くなったぞ！ 転校生くん、付き合ってくれてサンキューな！ 今日も頑張ろうぜ！」
	ENDIF
ENDIF
ENDSELECT
RETURN 1

@KOJO_CLUB_K67
; 部活動（チアリーディング部）
A = RAND:3
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	IF A == 0
		PRINTFORMW 「フレー！ フレー！ 転校生くん！ がんばれがんばれ転校生〜っ☆ 愛してるぞ〜っ♪」
	ELSEIF A == 1
		PRINTFORMW 「チア部の練習を見ててくれるのか!? 嬉しいなぁ☆ おまえの視線を感じると、いつもより高くジャンプできちゃうぞ！」
	ELSE
		PRINTFORMW 「練習が終わったら、おまえに一番に抱きつきに行くからな！ むぎゅーって受け止めてくれよ☆」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	IF A == 0
		PRINTFORMW 「おまえが見ててくれると、元気が湧いてくるんだ！ チア部団長の勇姿、目に焼き付けてくれよな☆」
	ELSEIF A == 1
		PRINTFORMW 「春風団員〜、花音団員〜！ 今日も全力で元気をお届けするぞ！ 転校生くんも応援に参加してくれ☆」
	ELSE
		PRINTFORMW 「えへへ、チアのユニフォーム姿、似合ってるか？ おまえに可愛いって思われたいんだぞ☆」
	ENDIF
ELSE
	IF A == 0
		PRINTFORMW 「チア部一同、全力で元気をお届けしている！ パッキャマラドゥ☆ 転校生くんも一緒に声を出そうぜ！」
	ELSEIF A == 1
		PRINTFORMW 「もっと声を張るのだ春風団員！ 腹から声を出すのだ！ ほら、転校生くんもお手本を見せてくれ！」
	ELSE
		PRINTFORMW 「あっはっは☆ 体を動かすのは最高だな！ 転校生くん、元気がないなら私がお届けしてやるぞ〜っ！」
	ENDIF
ENDIF
RETURN 1

@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K67, ARG, ARG:1
; パートナーターン・能動フェーズ
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「転校生くん、覚悟しろよ☆ 私がおまえをめいっぱい愛して元気にしてやるんだからな〜っ！ ぎゅうう♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「今度は私の番だな！ えへへ、転校生くんに喜んでもらえるように全力でリードしちゃうぞ☆」
ELSE
	PRINTFORMW 「よぉし、チア部団長の愛のパワーを思い知らせてやる！ むふふ、覚悟するがいいぞ〜☆」
ENDIF
RETURN 1

@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K67, ARG, ARG:1
; パートナーターン・受動フェーズ
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「ふぁ……っ、おまえの手が触れるだけで……身体じゅうが熱くなっちゃうぞ転校生くん☆ 好きにしていいからな♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「んっ、そこ……っ♪ 私を気持ちよくしてくれる転校生くん、大好きだぞ……っ☆」
ELSE
	PRINTFORMW 「ひゃぅっ!? そ、そこ触られると……声が出ちゃうぞ……っ！ 私の身体、素直すぎないか☆」
ENDIF
RETURN 1

@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K67, ARG, ARG:1
PRINTFORMW ましろは元気いっぱいの笑顔で、溢れる愛情をぶつけるように抱きついてきた！
RETURN 1

@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K67, ARG, ARG:1
PRINTFORMW ましろは快感に身を震わせながらも、満面の笑顔で愛おしそうに見つめ返してきた。
RETURN 1

@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K67, ARG, ARG:1
; リバースモード・能動フェーズ
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「あっはっは☆ 完全に私のテリトリーだな転校生くん！ おまえを世界一気持ちよくしてやるから、身を任せろ〜っ♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「私が上になって攻めるぞ！ 経験ゼロだけど……愛のガッツで何とかしてみせるからな☆」
ELSE
	PRINTFORMW 「捕まえたぞ転校生くん！ 逃げようたって無駄だ、チア部団長がたっぷり可愛がってやる☆」
ENDIF
RETURN 1

@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K67, ARG, ARG:1
; リバースモード・受動フェーズ
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「んあぁっ……っ♪ 上から責めてるのに……下から突かれると、頭が真っ白になっちゃうぞぉ……っ☆」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「ふあぁっ……！ おまえのソレが奥まで届いて……私、リードする側なのに感じすぎだぞぉ……っ♪」
ELSE
	PRINTFORMW 「ひゃぅっ！ な、なんで下からの反撃でこんな……っ！ 負けないぞ……負けないからなぁっ☆」
ENDIF
RETURN 1

@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K67, ARG, ARG:1
PRINTFORMW ましろは豊かな胸を押し付け、情熱的な瞳で大胆にリードしてきた！
RETURN 1

@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K67, ARG, ARG:1
PRINTFORMW ましろは激しい快感に甘い声を漏らしつつも、必死に主導権を握ろうと腰を揺らしている。
RETURN 1

@KOJO_TAIKI_K67
; 待機時
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「転校生く〜んっ☆ 待ってたぞ！ 柔軟体操しながらおまえのことばかり考えてたんだ！ ぎゅうう〜♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「お、来てくれたな！ 会いたかったぞ転校生くん☆ さぁ、今日は何して遊ぶ!?」
ELSE
	PRINTFORMW 「１、２、３、４！ パッキャマラドゥ☆ お、転校生くんか！ 体を動かすのは気持ちいいぞ〜っ！」
ENDIF
RETURN 1

@KOJO_PUSH_OVER_67
; 押し倒し
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「あっはっは☆ 押し倒しちゃったぞ転校生くん！ もう離さないからな〜っ、むちゅう〜っ☆」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「えへへ、我慢できなくなっちゃったぞ！ おまえが可愛すぎるのが悪いんだからな☆ えいっ！」
ELSE
	PRINTFORMW 「おっとっとっと!? 転んじゃった……って、ちょうどいい体勢だな！ よぉし、スキンシップだ☆」
ENDIF
RETURN 1

@KOJO_EVENT_COM_67
; コマンド後イベント
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「ふふっ、いい汗かいたな転校生くん！ おまえと一緒なら何をしてても世界一楽しいぞ☆」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「転校生くん、息上がってないか？ 私がうちわで扇いであげるからな☆ フレー、フレー！」
ELSE
	PRINTFORMW 「あっはっは☆ なかなかいい運動になったな！ 次は何をするんだ、転校生くん？」
ENDIF
RETURN 1

@KOJO_TRAIN_MESSAGE_K67
; 調教メッセージ
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「転校生くん……おまえの愛が、身体の芯まで染み渡るぞ……っ☆ 大好きだぁ〜っ♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「おまえに触られると、ドキドキが止まらなくなっちゃうんだ……えへへ、不思議だな☆」
ELSE
	PRINTFORMW 「んっ、なんだか身体がポカポカしてきたぞ！ これも調教の成果ってやつなのか!?」
ENDIF
RETURN 1

@COUNTER_KOJO_K67
; カウンター
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「油断したな転校生くん！ 私のチアハグをお見舞いしてやるぞ〜っ☆ むぎゅーっ♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「攻められてばかりじゃ団長の名が廃るからな！ 私からもチュウのお返しだ☆ むっちゅ♪」
ELSE
	PRINTFORMW 「隙ありだ転校生くん！ チア部のタックルを受けてみろ〜っ☆ えいっ！」
ENDIF
RETURN 1

@LOOK_VIDEO_KOJO_K67
; ビデオ鑑賞
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「うわぁっ、画面に映ってるの私とおまえじゃないか!? 恥ずかしいけど……ふたりともすごく幸せそうだな☆」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「きゃーっ！ こんな破廉恥な映像、誰にも見せられないぞ……っ！ 転校生くん、ふたりだけの秘密だからな！」
ELSE
	PRINTFORMW 「おぉ、バッチリ録画できてるな……って、これチアのPVじゃないだろっ!? 恥ずかしすぎるぞぉ……っ！」
ENDIF
RETURN 1

@KOJO_LUNCH_K67
; 昼食
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「チア部特製！ 焼きそばパンとおにぎりだぞ☆ はい、あ〜ん♪ おまえのために愛情込めて作ったんだ！」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「お昼ご飯だぞ転校生くん！ いっぱい食べて午後も元気にがんばろうな☆ はい、卵焼きどうぞ！」
ELSE
	PRINTFORMW 「学食でパンを十個買ってきたぞ！ 転校生くんも半分食べるか？ 体力つけるにはメシだメシ！」
ENDIF
RETURN 1

@KOJO_LUNCH_EXERCISE_K67
; 昼食後の運動
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「食後は軽くストレッチだ！ ほら、１、２、３、４☆ おまえと一緒に柔軟すると、心までほぐれちゃうな♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「食べた後は体を動かして消化を促すのだ！ さぁ、私のお手本に合わせてジャンプだぞ☆」
ELSE
	PRINTFORMW 「食後すぐに激しい運動はダメだぞ！ 軽くウォーキングから始めよう、レッツゴー☆」
ENDIF
RETURN 1

@DATE_DATE_K67
; デート
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「転校生くんとデートだぁ〜っ☆ 嬉しすぎて空まで飛べちゃいそうだぞ！ ずっと手を繋いで歩こうぜ♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「えへへ、ふたりでお出かけなんてドキドキするなぁ☆ 転校生くん、今日は思いっきり楽しもうな！」
ELSE
	PRINTFORMW 「あっはっは☆ 休日にふたりで遊ぶなんて最高じゃないか！ さぁ、次はどこに行くんだ転校生くん？」
ENDIF
RETURN 1

@COSTUME_SHOW_K67
; 衣装披露
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「どうだ転校生くん、似合ってるか？ チアのユニフォームとはまた違った魅力があるだろう☆ むふふ、惚れ直したか〜♪」
ELSE
	PRINTFORMW 「新しい衣装だぞ！ どうだ転校生くん、かっこいいか？ これを着て応援したらみんな大喜びだな☆」
ENDIF
RETURN 1

@COSTUME_PLAY_SHOW_K67
; コスプレ披露
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「じゃじゃーん☆ 特別なコスプレだぞ！ おまえのためだけに着てみたんだ、たくさん可愛いって褒めてくれよな♪」
ELSE
	PRINTFORMW 「コスプレってやつだな！ なんだかいつもと気分が変わってワクワクするぞ☆ 転校生くん、似合ってるか？」
ENDIF
RETURN 1

@KOJO_DECK_BATTLE_K67, ARG
; 校内定期戦
SELECTCASE ARG
CASE 0
; 戦前
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「チア部団長・日滝ましろ！ 愛する転校生くんのために、全力全開で勝利をもぎ取ってやるぞ〜っ☆ フレー！ フレー！ 私！」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「よぉし、私の本気を見せてやる！ 転校生くん、特等席で私の勇姿を見届けてくれよな☆」
ELSE
	PRINTFORMW 「チア部団長のガッツ、侮るなよ！ パッキャマラドゥ☆ 全力で元気をお届けして勝つぞ〜っ！」
ENDIF
CASE 1
; 圧勝
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「あっはっは☆ 完全勝利だ〜っ！ 転校生くん、見たか!? おまえの愛のおかげで無敵のパワーが出たぞ！ ぎゅうう♪」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「大勝利だぁ〜っ☆ 転校生くん、応援ありがとうな！ 私たちのチームワーク、最高じゃないか！」
ELSE
	PRINTFORMW 「圧勝だ！ チア部のパワー、思い知ったか〜っ！ まだまだ元気が余ってるぞ、次は誰だ！」
ENDIF
CASE 2
; 辛勝
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「ふぅ……っ、危なかったぞ！ でも転校生くんの顔を見たら、最後の気合が湧いてきたんだ☆ 勝ててよかったぁ！」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「ギリギリだったけど勝ちは勝ちだぞ☆ 転校生くん、一緒に喜んでくれ〜っ！ やったな！」
ELSE
	PRINTFORMW 「ふぅ、九死に一生を得たな！ 相手もなかなかやるじゃないか！ でも勝利の女神は私に微笑んだぞ☆」
ENDIF
CASE 3
; 惜敗
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「うぅ……負けちゃったぞ……。転校生くん、勝ってかっこいいところ見せたかったのに……ごめんな……っ」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「くぅ〜っ、悔しいぞぉ……！ あと一歩だったのに！ 転校生くん、次は絶対に勝つからな、特訓だ！」
ELSE
	PRINTFORMW 「ぐぬぬ……惜しかったな！ でも全力は尽くしたぞ！ 負けてもめげないのがチア部の精神だからな！」
ENDIF
CASE 4
; 惨敗
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「うわああああん！ ボロ負けだぁ〜っ！ 転校生くん、私ダメダメ人間だよぉ……よしよししてくれぇ〜っ！」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「完敗だぁ……うぅ、情けないぞ……。転校生くん、私のこと嫌いにならないでくれよぉ……うわぁん！」
ELSE
	PRINTFORMW 「ぐはぁっ……手も足も出なかったぞ……！ これが全国レベルの壁か……っ、出直してくるぞぉ……！」
ENDIF
ENDSELECT
RETURN 1

@CHAR_UNAWARE_VIRGIN_67
; 無自覚処女喪失
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「あれ……っ？ 痛くない……!? なんでスッと入っちゃうんだ……っ!? 転校生くん、私……いつの間に……っ!? うわあああん、私の初めてぇ……っ！」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「破瓜の痛みが……ない……!? 嘘だろ、私……処女じゃなかったのか……っ!? 転校生くん、私、おまえに初めてをあげたかったのにぃ……っ！」
ELSE
	PRINTFORMW 「へ……っ？ 痛くも痒くもないぞ……？ 私、いつの間にか処女を失ってたのか……っ!? 何でだぁ〜っ!?」
ENDIF
RETURN 1

@COM310_K67
; 調合
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	PRINTFORMW 「調合か！ 化学の実験みたいで楽しそうだな！ ふたりで愛の特効薬を作っちゃおうぜ転校生くん☆」
ELSEIF TALENT:85	; 【恋慕】
	PRINTFORMW 「チアパワーを注入して、すごい薬を作ってやるぞ〜☆ 転校生くん、何ができるか楽しみだな！」
ELSE
	PRINTFORMW 「混ぜて混ぜて〜、パッキャマラドゥ☆ お、なんだかいい匂いがしてきたぞ！ 大成功の予感だ！」
ENDIF
RETURN 1
"""

new_lines = lines[:idx_faint] + [new_part4_10.replace('\r\n', '\n').replace('\n', '\r\n')] + lines[idx_hated_com:]

with open('ERB/CHAR/CHAR_67_日滝ましろ_新設.ERB', 'wb') as f:
    f.write(''.join(new_lines).encode('cp932'))

print("Part 4-10 successfully applied.")
