# -*- coding: utf-8 -*-
"""
CHAR_71 棗ひびき: 裏カジノ生贄口上 (@KOJO_CASINO_SACRIFICE_K71) 適用スクリプト
"""
import os
import glob

# 新設口上ブロック生成
casino_body = """@KOJO_CASINO_SACRIFICE_K71, ARG
; （概要）: 段階が進むほど台詞は短く、断片的に。支配人・観客への恐怖と、主人公への感情。
SELECTCASE ARG

CASE 0
;--- 破産宣告・担保として差し出された瞬間 ---
; ※ 状況: 借金返済不能となり、支配人にパートナーを担保として差し出せと宣告された。
;   本人の意思ではなくその場で連行される。本人の最後の理知的な反応になる。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うそ……っちよね？ 転校生くん……うち、身代わりだなんて……っ。信じてるっち……絶対に、助けに来てくれるって……！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くんの借金なら、うちが背負うのは構わないっち……。でも、ここだけは……っ。早く……迎えに来てっちよ……！」
	ELSE
		PRINTFORMW 「泣かないで、転校生くん……うち、大丈夫だから……っ。でも、なるべく早くお金作ってっちね……信じて待ってるっちから……！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「えっ……うちを置いていくっちか……？ 転校生くん、冗談だよね……っ！？ こんな所に置いていかれたら、うち……！」
	ELSEIF A == 1
		PRINTFORMW 「借金のカタって……そんなのあんまりだっち……！ 転校生くんのこと、好きだったのに……どうしてこんなことするっちか……っ！」
	ELSE
		PRINTFORMW 「待って、置いていかないでっち……！ 転校生くん……っ！ うち、ここで何されるか分からないっちよ……っ！」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あは……うちをここに売っちゃうんだっち？ ふふ、転校生くんも大概ひどい男だっちねぇ……ぞくぞくしてきちゃったっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「担保って……ここ、そういう見せ物小屋だっちよね？ 転校生くん以外の男に見られるなんて……体が疼いちゃうかもだっち……」
	ELSE
		PRINTFORMW 「うちを売るなんていい度胸だっち……。でも、どんなことされちゃうんだろ……っ、変な期待しちゃうっちよ……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ちょっと待ってよ……っ！ なんでうちがこんな連中の担保にならなきゃいけないっちか！？ 冗談じゃないっち……！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん、本気なの……っち！？ 自分の借金くらい自分でなんとかしてっちよ……！ うちを巻き込まないでっち……！」
	ELSE
		PRINTFORMW 「嘘でしょ……っ！？ 離してっち、うちを誰だと思ってるっちか！ 転校生くん、早くなんとかしてっちよ……！」
	ENDIF
ENDIF

CASE 1
;--- 生贄ステージ 第1段階 ---
; ※ 状況: 生贄進行度 Level 1。ステージに上げられた直後の困惑・警戒心。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「見ないで……っ！ こんな、大勢の男の人たちの前で服を脱がされるなんて……っ。転校生くん、早く来てっち……！」
	ELSEIF A == 1
		PRINTFORMW 「ひっ……っ、触らないでっち……！ うちの体は、転校生くんだけのものなんだっちから……っ！」
	ELSE
		PRINTFORMW 「くっ……水着なら見慣れてるはずなのに……こんな目で見られるの、全然違うっち……っ、恥ずかしくて死にそうだっち……！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「やめて……っ！ 服を引っ張らないでっち……！ 転校生くん、助けて……っ、こんなの見られたくないっちよ……！」
	ELSEIF A == 1
		PRINTFORMW 「うぅ……っ、こんなスポットライト当てられて……っ。うち、水泳部の部長なのに……こんなの、恥ずかしすぎるっち……！」
	ELSE
		PRINTFORMW 「やだ……っ、じろじろ見回さないでっち……！ 転校生くん……うち、もう耐えられないっちよ……っ！」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あは……っ、みんなうちの裸をそんなに凝視して……っ。ステージの上って、こんなに興奮しちゃうんだっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「服を破かれちゃうなんて……っ。んっ、たくさんの視線が刺さって……肌が粟立ってきちゃったっち……♪」
	ELSE
		PRINTFORMW 「ふふっ、見たいならもっとよく見てっちよ……？ ほら、うちの体の隅々まで……値踏みしてみてっち……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「服を返してっち……！ なんでこんな大勢の前で見世物にされなきゃいけないっちか……っ！ 最悪だっち……！」
	ELSEIF A == 1
		PRINTFORMW 「くっ……触るなっち……！ 寄ってたかってうちの体を触りまくって……っ、絶対に許さないっちからね……！」
	ELSE
		PRINTFORMW 「ひぃっ……やめてっち！ そんな目で舐め回すように見ないで……っ！ 誰か、助けてっち……！」
	ENDIF
ENDIF

CASE 2
;--- 生贄ステージ 第2段階 ---
; ※ 状況: 生贄進行度 Level 2。観客の前で愛撫、恥辱が進み始める。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んんっ……っ！ やめ……っ、転校生くん以外の手に……弄ばれるなんて……っ、気持ち悪いのに……っ！」
	ELSEIF A == 1
		PRINTFORMW 「あくっ……！ はぁ、はぁ……っ、ダメ……っ！ こんなの感じちゃったら……転校生くんに、顔向けできないっち……っ！」
	ELSE
		PRINTFORMW 「お願い……離してっち……っ！ うちのここ、弄らないで……っ！ 転校生くん……助けて、早く……っ！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「ひゃぅっ……！？ そ、そこを指で撫でないでっち……っ！ やだ……っ、声が出ちゃうっち……っ！」
	ELSEIF A == 1
		PRINTFORMW 「くぅっ……！ なんで……なんでこんなに濡れてきちゃうっちか……っ！ やめて、うちを壊さないでっち……！」
	ELSE
		PRINTFORMW 「んぁっ……！ 転校生くん……っ、うち、もう限界だっち……っ！ 早く助けて……っ、お願いだから……！」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あんっ……♪ そんなに大勢の指で……っ、どこ触られてるか分かんなくなっちゃうっち……っ♪」
	ELSEIF A == 1
		PRINTFORMW 「ふぁっ……！ すごい……っ、歓声の中でイジられるの、頭が真っ白になっちゃうっち……もっと、触ってっち……♪」
	ELSE
		PRINTFORMW 「んんぅっ……！ ほら、うちの身体……もっと熱くしてっちよ……♪ 観客のみんな、興奮してるっち……？」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「んくっ……！ 汚い手で触らないでっち……っ！ 誰が……あんたなんかに……っ、あぁっ！」
	ELSEIF A == 1
		PRINTFORMW 「やだ……っ、離して……っ！ なんで、こんな……っ、体が勝手に熱くなって……っ、信じられないっち……！」
	ELSE
		PRINTFORMW 「うぐっ……！ ひ、引っ張らないでっち……っ！ 痛い……っ、助けて……誰か、やめさせてっち……！」
	ENDIF
ENDIF

CASE 3
;--- 生贄ステージ 第3段階 ---
; ※ 状況: 生贄進行度 Level 3。身体の反応が進み（本体では気絶判定が出る段階）、言葉が途切れがちに。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、はぁ……っ。息が……続かないっち……。転校生くん……うち……沈んでいっちゃう……っち……」
	ELSEIF A == 1
		PRINTFORMW 「ダメぇ……っ！ 行っちゃう……っ、こんなところで……っ！ 転校生くん……ごめんなさいっち……っ、んぁああっ！」
	ELSE
		PRINTFORMW 「もう……やだぁ……っ。体じゅうが……熱くて、おかしくなっちゃうっち……。転校生くん……助けて……っち……」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはっ……んっ……！ なんで……こんなに……っ。声が……止まらないっち……っ、だめぇ……っ！」
	ELSEIF A == 1
		PRINTFORMW 「うそ……っ、うち……こんなの……っ。転校生くん……見ないで……っ、もう、うち……ダメになっちゃうっち……！」
	ELSE
		PRINTFORMW 「ひっ……くぅ……っ！ 頭が……ぼーっとして……っ。水の中に……深く、潜らされてるみたいだっち……っ」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはぁ……っ♪ もっと……っ、もっと激しくしてっち……っ！ お客さんの視線で……溶けちゃいそうだっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「んぎゅっ……！ 行くぅ……っ、ステージの上で……何回も……っ！ 転校生くん、見てるっちかぁ……っ♪」
	ELSE
		PRINTFORMW 「ふぅーっ……ふぅーっ……♪ 身体中が……じんじんして……たまんないっち……もっと、いっぱい頂戴っち……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、はぁ……っ。息が……苦しいっち……っ。もう……やめて……頼むから……っ」
	ELSEIF A == 1
		PRINTFORMW 「あぐっ……！ なんで……こんな……っ。体が……言うこと利かないっち……っ、やだぁ……っ！」
	ELSE
		PRINTFORMW 「うぅ……っ、足が……ガクガクして……っ。もう……立っていられないっち……許してっち……」
	ENDIF
ENDIF

CASE 4
;--- 生贄ステージ 第4段階 ---
; ※ 状況: 生贄進行度 Level 4。限界点、肉体・精神ともに生の淵の瀬戸際。台詞は短く断片的に。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あ……ぅ……っ。てんこーせー、くん……。うち……もう……泳げないっち……ぷくぷく……沈んじゃう……っ」
	ELSEIF A == 1
		PRINTFORMW 「んぁ……っ……。だれの手……？ わかんない……っち……。ただ……くるしい……息、つぎ……できない……」
	ELSE
		PRINTFORMW 「てんこーせーくん……たす、けて……っ。うちの、なかが……ぜんぶ……ぐちゃぐちゃだっち……っ」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あぅ……っ……。もう……なにも……みえないっち……。あたまが……まっしろで……っ」
	ELSEIF A == 1
		PRINTFORMW 「ひぅ……っ……！ やだ……っ……もう、お水から……あげて……っ。いきが……できないっち……」
	ELSE
		PRINTFORMW 「てんこーせー、くん……？ どこ……にいるっち……か……？ 暗くて……なにも……っ」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あへぇ……っ♪ ぜんぶ……イッちゃうっち……っ。もっと……いっぱい……ちょうだいっちぃ……♪」
	ELSEIF A == 1
		PRINTFORMW 「んふぅ……っ……♪ お客さんたちの……おもちゃ……だっち……。うち……すっごく……いい気持ち……っ」
	ELSE
		PRINTFORMW 「あは……っ、頭の中……ぽわぽわだっち……♪ もっと……もっと……壊れるくらい……してっち……♪」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「う……あ……っ。もう……やめて……っち……。なんでも……するから……たすけて……」
	ELSEIF A == 1
		PRINTFORMW 「あぐ……っ……。いきが……くるしい……っ。だれか……ひきあげて……っち……」
	ELSE
		PRINTFORMW 「ひっ……ぅ……っ。からだが……しびれて……うごかないっち……。もう……むり……」
	ENDIF
ENDIF

CASE 5
;--- 生贄ステージ 第5段階以降（リピート深化） ---
; ※ 状況: Level 5 超過、または生贄リピート（CFLAG:786 が蓄積）。REPEAT_TIER で深度が上がる。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あ……う……転校生くん……どこ……？ プールの底……暗いよ……冷たいよ……っ」
	ELSEIF A == 1
		PRINTFORMW 「ん……っ……。息……継ぎ……させて……っ。もう、水面が……見えないっち……」
	ELSE
		PRINTFORMW 「てんこーせー……くん……。うち……ずっと……待ってる……から……ね……」
	ENDIF
ELSEIF TALENT:76 || TALENT:70 || TALENT:80	; 【淫乱系（CAN_LUST）】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「あはぁ……っ♪ 毎日……このステージで……っ、うち、狂っちゃいそうだっち……♪」
	ELSEIF A == 1
		PRINTFORMW 「んっ……ふふ……♪ 体が……歓声に……馴染んじゃったっち……もっと……頂戴……♪」
	ELSE
		PRINTFORMW 「もう……戻れないっちね……♪ うちの体……すっかり……みんなの物だっち……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「うぅ……っ……。また……これ……っちか……？ もう……何も……考えられない……」
	ELSEIF A == 1
		PRINTFORMW 「あ……あ……。息が……吸えない……。水の中で……溺れてる……みたい……」
	ELSE
		PRINTFORMW 「だれでも……いいから……っ。ここから……出して……っち……」
	ENDIF
ENDIF

CASE 6
;--- 廃棄・生贄執行（壊れかけパートナー） ---
; ※ 状況: WAS_BROKEN 状態での追加執行。意識は混濁としており、台詞は呻き・断片のみ。
IF TALENT:89 || TALENT:88	; 【相愛/親愛の場合の残滓】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あ……てんこー……せー……くん……？ ……あぶく……ぽこぽこ……沈んじゃった……」
	ELSEIF A == 1
		PRINTFORMW 「……ん……っ……。もう……泳げないよ……。手も……足も……動かない……っち……」
	ELSE
		PRINTFORMW 「……てん……こー……せ……。……ずっと……すき……だった……よ……」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「……あ……ぅ……。……水……ちょうだい……。……のどが……渇いた……よ……」
	ELSEIF A == 1
		PRINTFORMW 「……う……。……なにも……きこえない……。……暗い……よ……」
	ELSE
		PRINTFORMW 「……あ……。……だれ……？ ……もう……なにも……わからない……っち……」
	ENDIF
ENDIF

CASEELSE
;--- 清算・帰還（ARG=7 等で呼ぶ想定） ---
; ※ 状況: 清算終了、パートナーを買い戻して帰還。意識を取り戻しつつある安堵と疲労。
IF TALENT:89 || TALENT:88	; 【相愛/親愛】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くん……っ！ 本当に……本当に迎えに来てくれたんだっち……っ！ うぅ……怖かった……っ、すごく怖かったっちよ……！」
	ELSEIF A == 1
		PRINTFORMW 「転校生くん……っ！ 信じてた……絶対に助けに来てくれるって、ずっと信じて待ってたっち……！ もう二度と離さないでっち……！」
	ELSE
		PRINTFORMW 「あぁ……っ、転校生くんだ……本物の転校生くんだっち……！ よかった……うち、もう二度と会えないかと思ってたっち……！」
	ENDIF
ELSEIF TALENT:85	; 【恋慕】
	A = RAND:3
	IF A == 0
		PRINTFORMW 「転校生くん……っ！ よかった……借金、返してくれたんだっちね……っ！ 早く……早くここから連れ出してっち……！」
	ELSEIF A == 1
		PRINTFORMW 「うわぁんっ、転校生くん……っ！ うち、怖くて死にそうだったんだっちよ……！ もう絶対こんな目に遭わせないでっちね……！」
	ELSE
		PRINTFORMW 「転校生くん……来てくれたんだ……。うぅっ、ありがとうっち……！ うち、信じてよかったっち……！」
	ENDIF
ELSE
	A = RAND:3
	IF A == 0
		PRINTFORMW 「はぁ……っ、やっと出られるっちか……。転校生くん、ホントに懲り懲りだっちよ……二度とあんなギャンブルしないでっち！」
	ELSEIF A == 1
		PRINTFORMW 「ふぅ……っ、なんとか助かったっち……。あんな場所に放り込まれて、本気で死ぬかと思ったっちよ……！」
	ELSE
		PRINTFORMW 「……帰れるんだっちね。転校生くんには言いたいことが山ほどあるっちけど……まずは、プールで頭を冷やしたいっち……」
	ENDIF
ENDIF

ENDSELECT
RETURN 0"""

target_file = 'ERB/CHAR/CHAR_71_棗ひびき_新設.ERB'

# ファイル読み込み
with open(target_file, 'r', encoding='cp932') as f:
    lines = f.readlines()

# @KOJO_CASINO_SACRIFICE_K71 の開始と終了を探す
start_idx = None
end_idx = None

for i, line in enumerate(lines):
    if line.startswith('@KOJO_CASINO_SACRIFICE_K71'):
        start_idx = i
    if start_idx is not None and i > start_idx:
        if line.strip() == 'ENDSELECT':
            # その次の RETURN 0 まで
            if i + 1 < len(lines) and lines[i+1].strip() == 'RETURN 0':
                end_idx = i + 1
                break

print(f"start_idx: {start_idx} (Line {start_idx+1})")
print(f"end_idx: {end_idx} (Line {end_idx+1})")

if start_idx is None or end_idx is None:
    raise Exception("Target range not found!")

# 置換後の行リスト作成
new_lines = lines[:start_idx] + [line + '\n' for line in casino_body.split('\n')] + lines[end_idx+1:]

# 重複チェック (他キャラの新設口上との台詞照合)
import re
new_dialogues = []
for l in casino_body.split('\n'):
    m = re.search(r'PRINTFORMW? 「(.*?)」', l)
    if m:
        new_dialogues.append(m.group(1))

print(f"Total new dialogues: {len(new_dialogues)}")

# 他キャラの全台詞収集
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

# チルダチェック
for d in new_dialogues:
    if '~' in d:
        raise Exception(f"Found ASCII tilde in dialogue: {d}")
print("Tilde check passed: 0 ASCII tildes!")

# 保存
with open(target_file, 'w', encoding='cp932', newline='\r\n') as f:
    f.writelines(new_lines)

print("Successfully written to", target_file)
