# -*- coding: utf-8 -*-
# Apply Hibiki Shinsetsu Part 2: Faint, Recuperation, Passive Mode, Reverse Mode

import sys, os

def get_faint_text():
    return '''@KOJO_FAINT_K71, ARG
; 気絶・疲労・療養イベント
SELECTCASE ARG

CASE 0
;--- 体力・気力限界で倒れる瞬間 ---
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くん……ごめん、ちょっと……目の前が……っ」
ELSEIF A == 1
PRINTFORMW 「水底に……沈んでいくみたい……転校生、くん……」
ELSE
PRINTFORMW 「ハァ……ハァ……ダメ、息が……続かない、っち……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「う……視界が……真っ暗に……っ」
ELSEIF A == 1
PRINTFORMW 「ぷはっ……だめ、身体が……動かないっち……」
ELSE
PRINTFORMW 「もう……限界、っち……力が入ら……」
ENDIF
ENDIF

CASE 1
;--- 目覚め・喪失発覚 ---
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「う……ん……あれ、うち……？　……えっ、どうして……っ」
ELSEIF A == 1
PRINTFORMW 「転校生くん……？　うち、眠ってる間に……そんな……」
ELSE
PRINTFORMW 「……嘘、っちよね？　ちゃんと、起きてるときに……あげたかったのに……っ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……っ!?　身体が痛い……？　ちょっと、何があったっちか……!?」
ELSEIF A == 1
PRINTFORMW 「うそでしょ……うちが気絶してる間に……何したっちか……!?」
ELSE
PRINTFORMW 「ひどいっちよ……！　こんなの、あんまりだっち……っ」
ENDIF
ENDIF

CASE 2
;--- 目覚め・体力限界からの覚醒 ---
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「ん……転校生くん……？　うち、倒れちゃってたっちか……心配かけちゃったっちね」
ELSEIF A == 1
PRINTFORMW 「ふぅ……まだ手足が鉛みたいに重いっち……もう少しだけ、隣にいてほしいっち……♪」
ELSE
PRINTFORMW 「ぷはぁっ……！　やっと息が吸えたっち。転校生くんの顔見たら、ホッとしたっちよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「う～……全身バキバキだっち。ちょっと無理しすぎたっちかね……」
ELSEIF A == 1
PRINTFORMW 「んん……ここは……？　あちゃ～、完全にスタミナ切れで沈没しちゃってたっち」
ELSE
PRINTFORMW 「ふぅ……なんとか生還したっち。転校生くん、水……持ってきてもらってもいいっちか？」
ENDIF
ENDIF

CASE 3
;--- 目覚め・気力限界からの覚醒 ---
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「ん……頭がぼーっとするっち……でも、転校生くんの手、すっごく温かいっちね……♪」
ELSEIF A == 1
PRINTFORMW 「転校生くん……ぎゅーってしてほしいっち。あなたの温もりがあれば、すぐ元気になれるっちから」
ELSE
PRINTFORMW 「ふふ……悪い夢見てたみたいっち。目を開けたら転校生くんがいてくれて、本当によかったっちよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ふわぁ……頭が締め付けられるみたいに痛いっち。精神的に参っちゃったっちかね……」
ELSEIF A == 1
PRINTFORMW 「ん～……深く潜りすぎて酸欠になった気分だっち。少し静かに休ませてほしいっちね」
ELSE
PRINTFORMW 「……やっと意識が戻ってきたっち。転校生くん、うち、変なうわ言とか言ってなかったっちか？」
ENDIF
ENDIF

CASE 4
;--- 衝撃の事態発覚 ---
IF CFLAG:TARGET:104 == 1 && TALENT:85\t; 主人公の子・恋慕
A = RAND:3
IF A == 0
PRINTFORMW 「えっ……うそ……転校生くん、うちの中に……？　……ふふ、転校生くんの子なら、嬉しいっちけど……♪」
ELSEIF A == 1
PRINTFORMW 「あは……こんな形で繋がっちゃうなんてね。……責任、ちゃんと取ってくれるっちよね？」
ELSE
PRINTFORMW 「……びっくりしたっち。でも、転校生くんとなら……うち、覚悟できてるっちよ」
ENDIF
ELSEIF CFLAG:TARGET:104 == 1\t; 主人公の子・恋慕なし
A = RAND:3
IF A == 0
PRINTFORMW 「ちょ、ちょっと転校生くん……!?　うちの中に何出したっちか……!?　冗談きついっちよ……！」
ELSEIF A == 1
PRINTFORMW 「うそでしょ……気絶してるうちにするなんて、反則だっち……！　どうするつもりっちか……!?」
ELSE
PRINTFORMW 「ハァ……ハァ……頭が追いつかないっち……。転校生くん、本気で言ってるっちか……？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うそ……なんで……!?　何が起きたっちか……頭が真っ白だっち……っ」
ELSEIF A == 1
PRINTFORMW 「こんなの……悪夢だっち……！　誰か、嘘だって言ってほしいっち……っ！」
ELSE
PRINTFORMW 「……っ、触らないで……！　うち、どうなっちゃうっちか……っ」
ENDIF
ENDIF

CASE 5
;--- 療養入り ---
IF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「しばらく療養することになっちゃったっち……。転校生くんに会えなくなるの、すっごく寂しいっちよ……」
ELSEIF A == 1
PRINTFORMW 「元気になったら、また一緒にプール行こうね……約束っちよ、転校生くん」
ELSE
PRINTFORMW 「うちのこと、忘れないで待っててね……？　早く治して、転校生くんのところに戻ってくるっちから……！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「しばらくドクターストップだっち……。部活も水泳もできないなんて、干からびちゃいそうだっちよ」
ELSEIF A == 1
PRINTFORMW 「う～、情けないっちね……。しっかり休んで、元の元気なうちに戻してくるっち」
ELSE
PRINTFORMW 「転校生くん、留守中の水泳部のこと、たまに気にかけてあげてほしいっち。じゃあ、行ってくるっちね」
ENDIF
ENDIF

CASE 6
;--- 療養から復帰 ---
IF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くん、ただいまっち――！　えへへ、会いたくて会いたくて、たまらなかったっち♪」
ELSEIF A == 1
PRINTFORMW 「もうすっかり全快だっち！　ほら、どこも痛くないっちよ？　ぎゅーって抱きしめて確かめていいっちよ♪」
ELSE
PRINTFORMW 「待たせちゃってごめんね。今日からはまた、ずっと転校生くんの隣にいられるっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ぷはーっ！　完全復活だっち！　やっぱり外の空気と水面の匂いは最高っちね～♪」
ELSEIF A == 1
PRINTFORMW 「転校生くん、心配かけて悪かったっちね！　見ての通り、もうバッチリ泳げるっちよ！」
ELSE
PRINTFORMW 「ただいまっち！　休んでたぶんを取り戻す勢いで、今日からまた元気にいくっちよ～！」
ENDIF
ENDIF

CASEELSE
RETURN 0

ENDSELECT
RETURN 0
'''

def get_passive_active_text():
    return '''@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K71, ARG, ARG:1
; パートナーターン（攻め手・リード）
SELECTCASE ARG
CASE 0
; 愛撫・スキンシップ
IF ARG:1 <= 4\t; 控えめ
A = RAND:3
IF A == 0
PRINTFORMW 「ふふっ、今度はうちの番っちね♪　ほら、力を抜いて……のんびり気持ちよくなっていいっちよ」
ELSEIF A == 1
PRINTFORMW 「ういうい、どこが気持ちいいっちか？　うちが優しくほぐしてあげるっちね♪」
ELSE
PRINTFORMW 「転校生くんの身体、あったかいっちね～。マッサージみたいに、じっくり愛でてあげるっち」
ENDIF
ELSE\t; 積極的
A = RAND:3
IF A == 0
PRINTFORMW 「逃がさないっちよ～♪　がんばり屋さんの転校生くんを、うちがたっぷり癒やしてあげる番だっち！」
ELSEIF A == 1
PRINTFORMW 「んふふ、転校生くんがビクッてするの、すっごく可愛いっち♪　もっと攻めちゃおっかな〜」
ELSE
PRINTFORMW 「うちに全部任せるっち♪　ほら、波に身を任せるみたいに……うちだけ見ててっちね」
ENDIF
ENDIF
CASEELSE
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「ふふっ、転校生くんの恥ずかしそうな顔、独り占めだっち♪　もっと可愛がってあげるっちね」
ELSEIF A == 1
PRINTFORMW 「うちのリード、嫌じゃないっちか？　……えへへ、すっごく素直でいい子っちね♪」
ELSE
PRINTFORMW 「転校生くんが喜んでくれるのが、うちの一番の幸せだっち……♪　いっぱい気持ちよくなってね」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「たまにはうちが主導権握るのも新鮮でいいっちね！　大人しくうちの言うこと聞くっちよ♪」
ELSEIF A == 1
PRINTFORMW 「ほらほら、我慢しなくていいっちよ～？　転校生くんの弱いとこ、どんどん見つけちゃうっち！」
ELSE
PRINTFORMW 「あはは、顔真っ赤だっち！　男の子が照れてる姿って、なんだかそそられちゃうっちね～」
ENDIF
ENDIF
ENDSELECT
RETURN 0
'''

def get_passive_passive_text():
    return '''@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K71, ARG, ARG:1
; パートナーターン（受け手・反応）
SELECTCASE ARG
CASE 0
IF ARG:1 <= 4\t; 控えめ
A = RAND:3
IF A == 0
PRINTFORMW 「ん……転校生くんの手、優しいっちね……なんだか水の中にふわふわ浮いてる気分だっち♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ……気持ちいいっち……。転校生くんに触られてると、力が抜けちゃうっちね……」
ELSE
PRINTFORMW 「あは……うちの身体、素直すぎっちかね？　転校生くんになら、どこ触られても平気だっちよ」
ENDIF
ELSE\t; 積極的
A = RAND:3
IF A == 0
PRINTFORMW 「あっ……♪　ちょ、そこは……っ！　んんっ、急に攻めすぎっちよ転校生くん……っ！」
ELSEIF A == 1
PRINTFORMW 「ひゃんっ!?　も、もう……っ、うちを翻弄する気っちか……？　負けないんだから……っ♪」
ELSE
PRINTFORMW 「んん……っ♪　頭がくらくらしてきたっち……転校生くんの意地悪……でも、すっごくいいっち……」
ENDIF
ENDIF
CASEELSE
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くんの愛撫、全身に染み渡るっち……♪　もっと、ぎゅーってしてほしいっち……」
ELSEIF A == 1
PRINTFORMW 「はぁ……っ♪　転校生くんに触られるたびに、身体が熱くなって止まらないっちよ……」
ELSE
PRINTFORMW 「ふふ……うちの全部、転校生くんに預けちゃうっち。好きにしていいっちよ……♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うひゃっ、くすぐったいっち！　……って、なんかちょっと熱くなってきたかもっち……」
ELSEIF A == 1
PRINTFORMW 「んん～、結構やるっちね転校生くん……！　うちを蕩けさせるつもりっちか……？」
ELSE
PRINTFORMW 「ふぅ……水泳の後のクールダウンみたいに……全身がじーんと痺れてきちゃったっち」
ENDIF
ENDIF
ENDSELECT
RETURN 0
'''

def get_rev_active_text():
    return '''@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K71, ARG, ARG:1
; リバースモード（攻め手・リード）
SELECTCASE ARG
CASE 0
IF ARG:1 <= 4
A = RAND:3
IF A == 0
PRINTFORMW 「ふふん、立場逆転っちね♪　転校生くん、覚悟はできてるっちか？」
ELSEIF A == 1
PRINTFORMW 「ういうい、大人しく横になっててね？　うちがたっぷりご奉仕してあげるっち♪」
ELSE
PRINTFORMW 「力抜いて、うちの動きに合わせてね。……ほら、気持ちいいとこ、教えてあげるっち」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「逃がさないっちよ～♪　今日はうちが転校生くんを骨抜きにしちゃうんだから！」
ELSEIF A == 1
PRINTFORMW 「あはっ、声出ちゃってるっちよ？　可愛い可愛い転校生くん、もっと攻めちゃおっかな♪」
ELSE
PRINTFORMW 「うちの波に呑まれちゃいなさいっち♪　最後までリードしてあげるからね！」
ENDIF
ENDIF
CASEELSE
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くん、すっごく可愛いっち……♪　うちからいっぱい愛してあげるっちね」
ELSEIF A == 1
PRINTFORMW 「ふふっ、うちの身体に夢中になってる転校生くん、たまらなく愛おしいっちよ……♪」
ELSE
PRINTFORMW 「転校生くんが息を呑む顔、間近で見られるの最高っちね♪　もっと乱しちゃうっちよ？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ふふん、男の子のくせに翻弄されちゃって！　うちの腕前、舐めないでほしいっちね♪」
ELSEIF A == 1
PRINTFORMW 「ほら、もっと声出していいっちよ～？　恥ずかしがらなくていいっち♪」
ELSE
PRINTFORMW 「うちのペースに巻き込まれちゃったっちね！　最後まで付き合ってもらうっちよ♪」
ENDIF
ENDIF
ENDSELECT
RETURN 0
'''

def get_rev_passive_text():
    return '''@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K71, ARG, ARG:1
; リバースモード（受け手・反応）
SELECTCASE ARG
CASE 0
IF ARG:1 <= 4
A = RAND:3
IF A == 0
PRINTFORMW 「んっ……♪　転校生くん、攻め返してくるなんて……生意気っちね……でも、いいっち……」
ELSEIF A == 1
PRINTFORMW 「ふぅ……っ、うちから仕掛けたはずなのに……転校生くんに呑まれそうっち……」
ELSE
PRINTFORMW 「あは……っ、そこ触られるの、ちょっと弱点かもっち……んんっ♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ひゃんっ!?　だ、ダメ……っ！　そこ強すぎるっち……っ、声出ちゃうっち……！」
ELSEIF A == 1
PRINTFORMW 「んん――っ♪　ちょ、転校生くん本気出しすぎっちよ……！　うち、溶けちゃいそうだっち……！」
ELSE
PRINTFORMW 「あっ、あっ……♪　ダメ、頭が真っ白に……っ、転校生くんに負けちゃうっち……！」
ENDIF
ENDIF
CASEELSE
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「はぁ……っ♪　転校生くんに求められるの、すっごく幸せだっち……もっと触ってほしいっち……」
ELSEIF A == 1
PRINTFORMW 「んふ……っ、身体が熱くてたまらないっち……転校生くん、うちをめちゃくちゃにしてぇ……♪」
ELSE
PRINTFORMW 「ふふ……っ、転校生くんの温もりで満たされていくっち……ずっと離さないでね……♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うひゃっ、急に激しくなるのは反則っちよ……！　息が止まるかと思ったっち……！」
ELSEIF A == 1
PRINTFORMW 「んんっ……！　転校生くん、意外と積極的っちね……うちのほうがドキドキしてきちゃったっち」
ELSE
PRINTFORMW 「ぷはっ……！　大波に揉まれてるみたいだっち……転校生くん、降参……かもっち……♪」
ENDIF
ENDIF
ENDSELECT
RETURN 0
'''

with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'rb') as f:
    content = f.read().decode('cp932')

lines = content.splitlines(keepends=True)

replacements = {
    '@KOJO_FAINT_K71': get_faint_text,
    '@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K71': get_passive_active_text,
    '@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K71': get_passive_passive_text,
    '@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K71': get_rev_active_text,
    '@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K71': get_rev_passive_text,
}

new_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    matched_fn = None
    if line.startswith('@'):
        fn_header = line.strip()
        fn_base = fn_header.split(',')[0].strip()
        if fn_base in replacements:
            matched_fn = fn_base
    
    if matched_fn:
        j = i + 1
        while j < len(lines) and not lines[j].startswith('@'):
            j += 1
        repl_text = replacements[matched_fn]()
        repl_lines = [l + '\r\n' for l in repl_text.splitlines()]
        new_lines.extend(repl_lines)
        i = j
    else:
        new_lines.append(line)
        i += 1

result_content = ''.join(new_lines)
with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'wb') as f:
    f.write(result_content.encode('cp932'))

print('Successfully applied Hibiki Part 2!')
