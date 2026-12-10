# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: SELF_KOJO_ADD_K71 成長・素質・日常昼食運動ブロック適用スクリプト
"""
import glob
import re

growth_body = """;--- イベント: 体力の成長 (TFLAG:13 == 28) ---
; ※ EVENT_GROWTH: 体力の最大値上昇時の反応。
; ※ 状況: 体力の最大値が上がった（よく動き回る子の成長）。体が軽くなる・タフになり運動への喜び。
IF TFLAG:13 == 28
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、水泳部仕込みの体力がさらにパワーアップしたっち！ これなら転校生くんをいくらでも抱っこして泳げるっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「なんだか体がすごく軽くなった気がするっち！ 転校生くんが毎日しっかり見ててくれるおかげだっちね♪」
		ELSE
			PRINTFORMW 「えへへ、スタミナには自信があったけど、もっと鍛えられちゃったっち！ 転校生くんに置いてかれないように頑張るっちよ♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「おっ、なんだか前より体が動くようになったっち！ 基礎体力が上がった証拠だっちね！」
		ELSEIF A == 1
			PRINTFORMW 「うん、いい調子だっち！ これなら今日の部活のメニューも軽くこなせそうだっちよ」
		ELSE
			PRINTFORMW 「体力がつくと、毎日が一段と気持ちいいっちね！ もっと泳ぎ込みたくなってきたっち！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- イベント: 気力の成長 (TFLAG:13 == 29) ---
; ※ EVENT_GROWTH: 気力の最大値上昇時の反応。
; ※ 状況: 気力の最大値が上がった。精神的な充実・主人公への手応え。
IF TFLAG:13 == 29
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「転校生くんと一緒にいると、不思議と元気が底から湧いてくるっち……！ 心がすっごく強くなったみたいだっち♪」
		ELSEIF A == 1
			PRINTFORMW 「へへっ、どんなにつらいことがあっても、転校生くんが隣にいてくれたら平気だっちよ！ 気合十分だっち！」
		ELSE
			PRINTFORMW 「なんだか気持ちに余裕ができたっちね。転校生くんのことをもっと優しく受け止めてあげられる気がするっち♪」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「よしっ、集中力が増してきたっち！ これなら大事なレースの前でも落ち着いて挑めそうだっち」
		ELSEIF A == 1
			PRINTFORMW 「精神的にも一皮むけた感じだっちね！ 転校生くん、うちのこと結構鍛えてくれるじゃないっちか♪」
		ELSE
			PRINTFORMW 「ふぅー、頭の中がすっきり晴れ渡ってるっち！ 今日も一日、元気にいくっちよ！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- エンゲージリング渡し (TFLAG:13 == 7) ---
; ※ 状況: プロポーズの指輪を受け取った場面。
IF TFLAG:13 == 7
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えっ……指輪……！？ うそ……転校生くん、これって……っ！ う、うち……すっごく嬉しいっち……！ 一生大切にするっちよ……！」
		ELSEIF A == 1
			PRINTFORMW 「転校生くん……っ。うちを選んでくれて、ありがとうっち……！ これからもずっと、隣で一緒に泳ぎ続けてっちね……♪」
		ELSE
			PRINTFORMW 「薬指にキラキラ光って……なんだか夢みたいだっち……。えへへ、うち、世界一幸せなお嫁さんになっちゃうっちね……！」
		ENDIF
	ELSEIF TALENT:76	; 【淫乱】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あは……指輪くれちゃうんだっち？ 転校生くんの証をつけられたみたいで……すっごくゾクゾクしちゃうっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「綺麗……っ。こんな素敵な指輪もらったら、うち、もっと転校生くんに尽くしたくなっちゃうっちよ……♪」
		ELSE
			PRINTFORMW 「ふふっ、指輪のお礼に……今夜はうちがいっぱい可愛がってあげるっちね……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えっ……指輪！？ 転校生くん、こんな高価なもの……うちがもらっちゃっていいっちか……！？ ど、どうしよう……っ」
		ELSEIF A == 1
			PRINTFORMW 「わ、指のサイズぴったりだっち……。転校生くん、いつの間に測ってたっちか……？ 照れちゃうっちよ……」
		ELSE
			PRINTFORMW 「う、うち……こういうの慣れてないからドキドキするっち……。でも……ありがとうっち、大切にするっちね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 助手可能になる瞬間 (TFLAG:13 == 31) ---
; ※ 状況: 信頼・従順が深まり助手を務められるようになった瞬間。
IF TFLAG:13 == 31
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、これからは転校生くんの助手としてお手伝いできるっちね！ 姉御肌のうちに何でも任せてっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんのサポートならお手の物だっち！ 二人で息を合わせて、最高のパートナーになろうっちね♪」
		ELSE
			PRINTFORMW 「頼りにしてくれて嬉しいっち！ 転校生くんが困ったときは、うちが全力で引っ張ってあげるっちからね！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「よし、うちも助手として手伝えるようになったっちね！ 部活で培った仕切り力を見せてあげるっち！」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんのお手伝いっちか？ いいよ、うちで力になれることなら何でも言ってっち！」
		ELSE
			PRINTFORMW 「ふふん、任せといてっち！ 水泳部の部長として、しっかりサポートしてみせるっちよ！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- おもらし (TFLAG:13 == 49) ---
; ※ 状況: 失禁・恥辱。
IF TFLAG:13 == 49
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「うぅ……っ、ごめんなさいっち……！ 我慢できなかったっち……見ないで、恥ずかしくて消えちゃいたいっちよ……！」
		ELSEIF A == 1
			PRINTFORMW 「あぅぅ……シーツ濡らしちゃったっち……っ。転校生くん、嫌いにならないでっち……お願いだから……っ」
		ELSE
			PRINTFORMW 「ひぁっ……っ、うち、こんな情けない姿……っ。転校生くん、怒らないで……っ、片付けはうちがやるっちから……！」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ひゃぁっ……！？ う、うそでしょ……っ！？ やだやだ、見ないでっちー！ 最悪だっち……！」
		ELSEIF A == 1
			PRINTFORMW 「うぐぅ……間に合わなかったっち……。水泳部なのに水に負けるなんて……恥ずかしすぎるっちよ……」
		ELSE
			PRINTFORMW 「あちゃ～……っ、やっちゃったっち……。転校生くん、頼むから誰にも言わないでっちよ……！？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- こたつで睡眠 (TFLAG:13 == 100) ---
; ※ 状況: こたつで寝てしまった／起こされた場面。
IF TFLAG:13 == 100
	IF TALENT:153 || TALENT:85	; 【恋人】 / 【恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んん……っ……転校生くん……？ あちゃ～、こたつでぬくぬくしてたら、いつの間にか寝ちゃってたっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふぁ～……っ、おはよっち、転校生くん。こたつの中って、転校生くんの隣くらい温かくて動けなくなっちゃうっちね♪」
		ELSE
			PRINTFORMW 「えへへ、一緒にこたつでゴロゴロするの、すっごく落ち着くっち……。もうちょっとだけこのままでいようっち？」
		ENDIF
	ELSE
		A = RAND:3
		IF A == 0
			PRINTFORMW 「う～ん……っ、ふわぁ……。こたつって魔物だっちねぇ……すっかり油断して寝落ちしちゃったっち」
		ELSEIF A == 1
			PRINTFORMW 「はっ！？ い、今何時っちか！？ こたつで寝ちゃうなんて、水泳部部長としてたるんでるっち……！」
		ELSE
			PRINTFORMW 「ん……起こしてくれてありがとっち。こたつで寝ると体がだるくなっちゃうから、ストレッチしなきゃだっちね」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 素質変化・目覚め系（全般の上昇） ---
IF TFLAG:13 == 36
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あは……なんだか最近、転校生くんに触られるだけで体がぽかぽかしてきちゃうっち……もっと、触ってほしいかもっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「んぅ……っ、胸の奥がうずうずして落ち着かないっち……。転校生くん、うちのこと……どうにかしてっち……？」
	ELSE
		PRINTFORMW 「ふふっ、転校生くんとイチャイチャするの、すっかり癖になっちゃったっちね……♪」
	ENDIF
	RETURN 0
ENDIF

IF TFLAG:13 == 77
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くんの言うことなら、なんでも素直に聞けちゃう気がするっち……。うち、すっかり転校生くんに懐いちゃったっちね♪」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、転校生くんに頼られると嬉しくてたまらないっちよ。これからもいっぱい甘えてくれていいっちからね♪」
	ELSE
		PRINTFORMW 「転校生くんについていけば間違いないって、心から思えるっち。ずっとうちを導いていってっちね♪」
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（LUNCH_EXERCISE_1） (TFLAG:13 == 1) ---
IF TFLAG:13 == 1
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ご飯食べた後の運動っちね！ よーし、軽めの水泳かストレッチで体をほぐすっちよ！ 転校生くん、ついてきてっち♪」
	ELSEIF A == 1
		PRINTFORMW 「しっかり食べた分、体動かしてエネルギー消費するっち！ 転校生くん、準備体操から手取り足取り教えてあげるっち！」
	ELSE
		PRINTFORMW 「ふふっ、食後の運動は気持ちいいっちね！ 転校生くんもいい汗かいて、午後からも頑張るっちよ♪」
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（LUNCH_EXERCISE_0） (TFLAG:13 == 2) ---
IF TFLAG:13 == 2
	A = RAND:3
	IF A == 0
		PRINTFORMW 「えっ、食後すぐそんな激しいことするっちか！？ お腹痛くなっちゃうっちよ～……しょうがないなぁ、少しだけだっちよ？」
	ELSEIF A == 1
		PRINTFORMW 「もう～、転校生くんは元気すぎるっち！ 食べたばかりなのに……でも、断れないうちも大概だっちね♪」
	ELSE
		PRINTFORMW 「ふふっ、食休みする暇もくれないなんて、欲張りさんだっちねぇ。よしよし、付き合ってあげるっち♪」
	ENDIF
	RETURN 0
ENDIF

;--- チェック（S系） (TFLAG:13 == 211) ---
IF TFLAG:13 == 211
	A = RAND:3
	IF A == 0
		PRINTFORMW 「えへへ……転校生くんの困った顔、なんだか可愛くてからかいたくなっちゃうっち……♪ もうちょっといじめてあげようっちか？」
	ELSEIF A == 1
		PRINTFORMW 「ふふん、手取り足取りリードしてあげるっちよ♪ 転校生くん、うちの言う通りにできるっちか～？」
	ELSE
		PRINTFORMW 「あはっ、そんなに赤くなって……可愛いっちねぇ♪ お姉さんなうちが、もっとドキドキさせてあげるっち♪」
	ENDIF
	RETURN 0
ENDIF

;--- チェック（M系） (TFLAG:13 == 212) ---
IF TFLAG:13 == 212
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃぅっ……！？ そ、そんな急に強くされたら……っ。ダメなのに……なんだかゾクゾクしてきちゃったっち……」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……転校生くんに意地悪されるの、悔しいのに……体が言うこと聞かなくなっちゃうっち……」
	ELSE
		PRINTFORMW 「んんっ……もっと、転校生くんに乱暴にされたら……うち、どうなっちゃうんだろっち……っ」
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（添い寝） (TFLAG:13 == 215) ---
IF TFLAG:13 == 215
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふぁ～……お腹いっぱいになったら眠くなっちゃったっち。転校生くん、一緒にゴロゴロ添い寝するっちよ♪」
	ELSEIF A == 1
		PRINTFORMW 「えへへ、転校生くんの腕枕、すっごく落ち着くっち……。ちょっとだけお昼寝タイムだっちね……すぅ……」
	ELSE
		PRINTFORMW 「ん……転校生くんの匂い、好きだっち……。ぎゅーってしながら、お昼休みのんびり過ごそうっち♪」
	ENDIF
	RETURN 0
ENDIF

;--- 昼食の運動（散歩） (TFLAG:13 == 216) ---
IF TFLAG:13 == 216
	A = RAND:3
	IF A == 0
		PRINTFORMW 「天気がいいから、腹ごなしに校内をぐるっとお散歩するっち！ 転校生くん、手繋いで歩こうっち♪」
	ELSEIF A == 1
		PRINTFORMW 「風が気持ちいいっちね～！ プールサイドの風もいいけど、転校生くんと歩く並木道も最高だっちよ♪」
	ELSE
		PRINTFORMW 「ふふっ、こうして並んで歩いてると、普通の恋人同士みたいで照れちゃうっちね……えへへ♪」
	ENDIF
	RETURN 0
ENDIF"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

start_idx = None
end_idx = None

for i, line in enumerate(lines):
    if 'IF TFLAG:13 == 28' in line:
        start_idx = i - 1  # その直前のヘッダーコメントから
    if start_idx is not None and i > start_idx:
        if 'IF TFLAG:13 == 4' in line:
            end_idx = i - 1  # その直前のヘッダーコメントまで
            break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in growth_body.split('\n')] + ['\n'] + lines[end_idx:]

# 重複チェック
new_dialogues = []
for l in growth_body.split('\n'):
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
