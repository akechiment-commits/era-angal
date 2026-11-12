# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: SELF_KOJO_ADD_K71 夜・夜這い・敏感化ブロック適用スクリプト
"""
import glob
import re

night_body = """;--- 行為のイチャイチャ (TFLAG:13 == 4) ---
IF TFLAG:13 == 4
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅ……っ、あったかいっち……。転校生くんの腕の中、ずっとこうしていたいっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、息がぴったり合って最高の時間だったっちね……大好きだっちよ、転校生くん♪」
		ELSE
			PRINTFORMW 「ん……頭撫でてっち……。転校生くんに甘やかされるの、一番落ち着くっち♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはっ、お互い汗かいちゃったっちね。風邪ひかないように、ぎゅーって温め合うっち♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、転校生くんの胸に寄り添ってると、トクントクンって音が聞こえて安心するっち♪」
		ELSE
			PRINTFORMW 「楽しかったっちね！ 次も手取り足取りリードしてあげるから、覚悟してっちよ♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふぅー、いい汗かいたっち！ まるでプールで全力で泳ぎ切ったあとの爽快感だっちね！」
		ELSEIF A == 1
			PRINTFORMW 「えへへ、転校生くん、お疲れさまっち！ 水分補給もしっかりするっちよ？」
		ELSE
			PRINTFORMW 「ちょっと休憩だっちね。転校生くんの隣、風が通って気持ちいいっち♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- セックス（挿入） (TFLAG:13 == 213) ---
IF TFLAG:13 == 213
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んぁっ……♪ 転校生くんとひとつになれて……心の中まで満たされていくっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、強く抱きしめてっち……。うちの全部、転校生くんだけのものなんだっちからね♪」
		ELSE
			PRINTFORMW 「愛してるっちよ、転校生くん……。ずっと離さないで、このまま抱いててっち……♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「あはっ……転校生くんの温もり、すっごく奥まで届いてるっち……あったかいっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「んっ、ふふ……♪ 転校生くんが愛おしそうにしてくれると、うちも胸がいっぱいになるっち！」
		ELSE
			PRINTFORMW 「お姉さんなうちがリードするはずだったのに……転校生くんにメロメロだっちよ……♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ！ 転校生くん、優しくしてくれてありがとっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、息を合わせて……一緒にリズムに乗るっちよ♪」
		ELSE
			PRINTFORMW 「転校生くんの温かさ、じんわり伝わってくるっちね……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- セックス（挿入なし） (TFLAG:13 == 214) ---
IF TFLAG:13 == 214
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、肌と肌を擦り合わせるだけでも、こんなに幸せになれるっちね……♪」
		ELSEIF A == 1
			PRINTFORMW 「ん……ちゅっ。転校生くんの優しさが全身に染み渡ってくるっちよ……大好きだっち♪」
		ELSE
			PRINTFORMW 「ぎゅーって抱き合いながら、愛を囁き合う時間……一番の宝物だっちね♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、焦らされちゃうのも悪くないっちね♪ 転校生くん、意地悪だっち～」
		ELSEIF A == 1
			PRINTFORMW 「触れ合うたびにドキドキして、心臓が飛び出そうになっちゃうっちよ♪」
		ELSE
			PRINTFORMW 「ふふっ、お互いの温もり確かめ合って、心がぽかぽかしてくるっちね！」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……こういう触れ合いも、なんだか新鮮で照れちゃうっちね」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、スキンシップ大事だっちね！ 転校生くん、あったかいっちよ」
		ELSE
			PRINTFORMW 「えへへ、力抜いてリラックスするっち。転校生くんの手、心地いいっちね♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い (TFLAG:13 == 5) ---
IF TFLAG:13 == 5
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「……ん、転校生くん？ えへへ、夜這いに来てくれたっちか？ 待ってたっちよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、静かに布団に入ってきて……可愛いっちね。うちの腕の中においでっち♪」
		ELSE
			PRINTFORMW 「転校生くんに会いたくて眠れなかったんだっち……。ぎゅーって抱きしめてっちね♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ……！？ び、びっくりしたっち……！ 転校生くん、夜更かしさんだっちねぇ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、うちの寝顔見に来たっちか？ 寂しかったなら、一緒に寝てあげるっちよ♪」
		ELSE
			PRINTFORMW 「もー、明日も朝練あるのに……でも、転校生くんなら大歓迎だっち♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……？ だ、誰っちか……！？ って、転校生くん！？ こんな夜更けにどうしたっち！？」
		ELSEIF A == 1
			PRINTFORMW 「うわっ、びっくりしたー！ 水泳部の部室かと思ったらベッドだったっち……何用っちか？」
		ELSE
			PRINTFORMW 「ふぁ～……眠いっちよ、転校生くん。夜更かしはお肌にも筋肉にも毒だっちよ！」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 夜這い（主導） (TFLAG:13 == 104) ---
IF TFLAG:13 == 104
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ふふっ、今夜はうちのほうから忍び込んじゃったっち♪ 転校生くん、驚いたっちか……？」
		ELSEIF A == 1
			PRINTFORMW 「転校生くんの温もりが恋しくて、我慢できなくなっちゃったっち……朝まで離さないでっちね♪」
		ELSE
			PRINTFORMW 「静かにね……？ 大好きな君を、うちがいっぱい独り占めしに来たんだっちよ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、夜這い返しだっち！ 転校生くんのベッド、お邪魔しちゃうっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふん、姉御肌なうちが添い寝してあげるっち！ 転校生くん、喜んでっちね♪」
		ELSE
			PRINTFORMW 「寒かったから潜り込んじゃったっち！ 転校生くん、あっためてっち♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「よっ、転校生くん！ ちょっと眠れなくて遊びに来ちゃったっち！」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、起きてるっちか？ 明日の作戦会議でもしようっちよ！」
		ELSE
			PRINTFORMW 「お邪魔するっち！ 一緒に夜風でも浴びないっちか？」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- C敏感の獲得 (TFLAG:13 == 217) ---
IF TFLAG:13 == 217
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃぅっ……！？ な、なんだかそこ、前よりすっごく敏感になってる気がするっち……！」
	ELSEIF A == 1
		PRINTFORMW 「んんっ……！ 転校生くんに優しく触られるだけで、電気が走ったみたいになっちゃうっち……♪」
	ELSE
		PRINTFORMW 「あぅ……っ、水着の上からでも擦れるとドキッとしちゃうっち……転校生くんのせいだっちよ……っ」
	ENDIF
	RETURN 0
ENDIF

;--- V敏感の獲得 (TFLAG:13 == 218) ---
IF TFLAG:13 == 218
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あんっ……！ お腹の奥がきゅんきゅんして……体が熱くてたまらなくなっちゃうっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……転校生くんを受け入れるたびに、頭が真っ白になっちゃうっちよ……っ」
	ELSE
		PRINTFORMW 「ふふっ、奥のほうまでうちの全部が開発されちゃったみたいだっち……責任取ってっちね♪」
	ENDIF
	RETURN 0
ENDIF

;--- B敏感の獲得 (TFLAG:13 == 220) ---
IF TFLAG:13 == 220
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃんっ……！？ 胸、触らないで……っ、息が止まりそうになっちゃうっち……！」
	ELSEIF A == 1
		PRINTFORMW 「んくっ……筋肉質だからあんまり感じないはずなのに……先っぽがツンって尖っちゃうっちよ……っ」
	ELSE
		PRINTFORMW 「あは……っ、胸を撫でられるだけでゾクゾクするなんて……うち、どうしちゃったんだろっち……♪」
	ENDIF
	RETURN 0
ENDIF

;--- [濡れやすい]獲得 (TFLAG:13 == 224) ---
IF TFLAG:13 == 224
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あちゃ～……っ、転校生くんに見つめられただけで、もう体がトロトロになっちゃってるっち……恥ずかしいっちよ……」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……水泳部だから水には慣れてるけど、こんなに溢れちゃうなんて……っ、恥ずかしすぎるっち……！」
	ELSE
		PRINTFORMW 「ふふっ、転校生くんに触られる準備、体が勝手に整っちゃうみたいだっち……♪」
	ENDIF
	RETURN 0
ENDIF

;--- [淫乱]獲得 (TFLAG:13 == 225) ---
IF TFLAG:13 == 225
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはぁ……っ♪ 転校生くんと気持ちいいことするの、もう我慢できなくなっちゃったっち……もっと、いっぱい頂戴っち……♪」
	ELSEIF A == 1
		PRINTFORMW 「ふふっ、うちの体……すっかり転校生くんに開発され尽くしちゃったっちね……責任、取ってよね……♪」
	ELSE
		PRINTFORMW 「んっ、いつでも君を求めて体が疼いちゃうっち……転校生くん、全部うちを奪ってっち……♪」
	ENDIF
	RETURN 0
ENDIF

;--- [サド]獲得 (TFLAG:13 == 222) ---
IF TFLAG:13 == 222
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ふふん……転校生くんの困った顔、なんだかたまらなくゾクゾクしちゃうっち……♪ もっといじめてあげようっちか？」
	ELSEIF A == 1
		PRINTFORMW 「お姉さんなうちに手取り足取り調教されたいっちか～？ 逃げようなんて思わないでっちね♪」
		ELSE
			PRINTFORMW 「あはっ、可愛い声出しちゃって……♪ 転校生くんをうち色に染め上げるの、癖になっちゃいそうだっち♪」
	ENDIF
	RETURN 0
ENDIF

;--- 主人[マゾ]獲得（彼女の反応） (TFLAG:13 == 223) ---
IF TFLAG:13 == 223
	A = RAND:3
	IF A == 0
		PRINTFORMW 「えへへ、転校生くん、うちにいじめられるの好きになっちゃったっちか？ 可愛い甘えん坊さんだっちね♪」
	ELSEIF A == 1
		PRINTFORMW 「しょうがないなぁ、転校生くんが望むなら……うちがたっぷり可愛がってあげるっちよ♪ 覚悟してっちね？」
	ELSE
		PRINTFORMW 「ふふっ、うちの手のひらの上で転がされる転校生くん、すっごく愛おしいっちよ……よしよしだっち♪」
	ENDIF
	RETURN 0
ENDIF

;--- キス夜這い (TFLAG:13 == 76) ---
IF TFLAG:13 == 76
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちゅ……っ。おやすみのキス、もらいに来ちゃったっち♪ 愛してるっちよ、転校生くん♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、寝顔にこっそりキスするつもりが……起きちゃったっちか？ んむ……っ♪」
		ELSE
			PRINTFORMW 「唇重ねるだけで、胸がいっぱいになるっち……今夜はいい夢が見られそうだっちね♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「んっ……ちゅ♪ えへへ、おやすみ前の甘いサプライズだっち！」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、転校生くんの唇、柔らかくて好きだっちよ♪ もう一回、ん……っ♪」
		ELSE
			PRINTFORMW 「夜風が冷たいから、キスで温めに来てあげたっち！ 照れてるっち～？」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ！？ な、何するっちか転校生くん……！ 暗闇で急にキスなんて心臓に悪いっちよ……！」
		ELSEIF A == 1
			PRINTFORMW 「んむっ……！？ もー、寝ようとしてたのに……顔が熱くなっちゃったっち！」
		ELSE
			PRINTFORMW 「お、おやすみの挨拶なら普通にしてっちよ……もう、びっくりしたっち……」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 添い寝夜這い (TFLAG:13 == 80) ---
IF TFLAG:13 == 80
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……転校生くん、ぎゅーってして……。君の体温を感じてると、すごく安心するんだっち……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、一つの布団で寄り添って眠るの、一番幸せな時間だっちよ……おやすみっち♪」
		ELSE
			PRINTFORMW 「腕枕してくれてありがとっち……。明日も朝から、君の笑顔が見たいっちね……すぅ……」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、添い寝しに来ちゃったっち！ 転校生くん、半分スペースあけてっちね♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふ、あったかいっちねぇ。背中合わせでもいいから、くっついてようっち♪」
		ELSE
			PRINTFORMW 「転校生くんの隣は特等席だっち！ 朝までぐっすり眠るっちよ～♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……ちょっと寒かったから、布団貸してっち。添い寝くらい減るもんじゃないっちよ！」
		ELSEIF A == 1
			PRINTFORMW 「ふぁ～……転校生くんの部屋、静かでよく眠れそうだっちね。おやすみっち！」
		ELSE
			PRINTFORMW 「変なことしたら水泳部仕込みのチョップをお見舞いするっちよ？ ふふ、冗談だっち♪」
		ENDIF
	ENDIF
	RETURN 0
ENDIF

;--- 密着夜這い (TFLAG:13 == 97) ---
IF TFLAG:13 == 97
	IF TALENT:89 || TALENT:88	; 【相愛/親愛】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「ん……っ、肌がぴったり吸い付いて……転校生くんの全部が愛おしいっちよ……♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、足絡め合ってぎゅーって密着するの、すっごくあったかいっちね……♪」
		ELSE
			PRINTFORMW 「大好きな転校生くん……このまま溶け合っちゃいたいくらいだっち……大好きだっちよ♪」
		ENDIF
	ELSEIF TALENT:153 || TALENT:85	; 【恋人/恋慕】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「えへへ、すき間なくぴったりくっついちゃったっち！ 転校生くん、逃げられないっちよ♪」
		ELSEIF A == 1
			PRINTFORMW 「ふふっ、鼓動が重なって聞こえるっちね。ドキドキしてるの、お互い様だっち♪」
		ELSE
			PRINTFORMW 「んしょ……っ、転校生くんの温もり、全部独り占めだっち！ あったかいっちね～♪」
		ENDIF
	ELSE	; 【通常】
		A = RAND:3
		IF A == 0
			PRINTFORMW 「わっ、ちょっと密着しすぎだっちよ……！？ で、でも……あったかいのは確かだっちね」
		ELSEIF A == 1
			PRINTFORMW 「うぅ……ドキドキして眠れなくなっちゃいそうだっち……。転校生くん、じっとしててっちね」
		ELSE
			PRINTFORMW 「ふふ、湯たんぽ代わりだっち！ 転校生くん、あっためてくれてありがとっち♪」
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
    if 'IF TFLAG:13 == 4' in line:
        start_idx = i - 1  # その直前のヘッダーコメント（あるいは空行）から
    if start_idx is not None and i > start_idx:
        if line.startswith('@KOJO_HATED_COM_K71'):
            end_idx = i
            break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換
new_lines = lines[:start_idx] + [line + '\n' for line in night_body.split('\n')] + ['\n\n'] + lines[end_idx:]

# 重複チェック
new_dialogues = []
for l in night_body.split('\n'):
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
