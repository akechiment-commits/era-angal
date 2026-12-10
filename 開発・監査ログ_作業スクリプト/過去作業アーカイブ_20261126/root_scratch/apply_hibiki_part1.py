# -*- coding: utf-8 -*-
# Apply Hibiki Shinsetsu Part 1: Gakuen & Daily Life

import sys, os

def get_club_text():
    return '''@KOJO_CLUB_K71
;--- 運動系 (TFLAG:82 == 0) ---
; 水泳部：プール練習、泳ぎの指導
IF TFLAG:82 == 0
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くん、だいぶフォームが綺麗になってきたっちね♪　……うん、すっごくかっこいいっちよ？」
ELSEIF A == 1
PRINTFORMW 「ぷはっ！　ふふ、転校生くんが応援してくれると、いつもよりぐんぐん進めちゃうっちね～♪」
ELSE
PRINTFORMW 「疲れたっちか？　じゃあプールサイドでちょっと休憩っち。……ほら、うちの肩にもたれていいっちよ♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ほらほら転校生くん、足が沈んでるっちよ！　もっと力を抜いて、水に身を預けるっち♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ～、今日もいい汗かいたっちね！　……って、プールだから汗か水かわかんないっちけど♪」
ELSE
PRINTFORMW 「全国優勝経験のあるうちが特別に教えてあげるっち。ビート板持って、バタ足の練習からっちよ～」
ENDIF
ENDIF
RETURN 0
ENDIF

;--- 表現系 (TFLAG:82 == 1) ---
; 飛び込み、フォームの美しさ
IF TFLAG:82 == 1
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「ねえ、今の飛び込み……転校生くんに見せるために、ちょっと気合い入れすぎちゃったっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くんが見つめてると、なんだか水の中で踊ってるみたいな気分になっちゃうっちね……♪」
ELSE
PRINTFORMW 「ふふっ、今のうち、綺麗だったっち？　転校生くんにだけは、一番いいとこ見ててほしいっちよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「水泳もスピードだけじゃないっち。抵抗のない綺麗なフォームって、見てて気持ちいいっちよね～」
ELSEIF A == 1
PRINTFORMW 「飛び込みのフォーム、見ててくれたっちか？　水しぶきを立てないように入るのがコツっちよ♪」
ELSE
PRINTFORMW 「イルカみたいに滑らかに泳げたら最高っちね。ほら、転校生くんも手先をすっと伸ばすっち！」
ENDIF
ENDIF
RETURN 0
ENDIF

;--- 制作系 (TFLAG:82 == 2) ---
; メニュー作成、プール掃除、道具手入れ
IF TFLAG:82 == 2
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くんと一緒にプール掃除してると、なんだか部活っていうよりデートみたいっちね♪」
ELSEIF A == 1
PRINTFORMW 「はい、冷たいスポンジどうぞっち♪　……冷たっ！　あはは、水かけっこしちゃったっちね！」
ELSE
PRINTFORMW 「二人で書く部誌って、なんだか交換日記みたいでくすぐったいっちね。……ふふ、何書こうっちか♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「今日のメニューはインターバル中心っちかね。転校生くん、タイムキーパーお願いしていいっちか？」
ELSEIF A == 1
PRINTFORMW 「コースロープの点検とビート板の片付けっちね。ういうい、手伝ってくれて助かるっち♪」
ELSE
PRINTFORMW 「水泳部の日誌、たまにはうちが書かないとしゃっちんに怒られるっち～。字、汚くないっちかね？」
ENDIF
ENDIF
RETURN 0
ENDIF

;--- 思考系 (TFLAG:82 == 3) ---
; タイム分析、作戦、受験勉強相談
IF TFLAG:82 == 3
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「うちは将来、イルカのトレーナーになりたいっち。……転校生くんには、ちゃんと一番に話しておくっちね」
ELSEIF A == 1
PRINTFORMW 「勉強で疲れた頭には、水の音が一番の特効薬っち。ほら、一緒に水面見てぼーっとするっちよ♪」
ELSE
PRINTFORMW 「転校生くんと一緒なら、どんな難しい壁でも乗り越えられる気がするっち。……ほんとだっちよ？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「タイムの伸び悩みっちか……。力みすぎてるのかもっちね。一度頭を空っぽにして泳いでみるっち」
ELSEIF A == 1
PRINTFORMW 「受験勉強と部活の両立、なかなか骨が折れるっちね～。でも夢のためだっち、へこたれないっちよ！」
ELSE
PRINTFORMW 「しゃっちんの無茶な特訓メニュー、どうやって軌道修正するか……転校生くんも知恵を貸してっち」
ENDIF
ENDIF
RETURN 0
ENDIF

;--- 交流系・その他 (TFLAG:82 == 4) ---
; プールサイドでの雑談、お世話
IF TFLAG:82 == 4
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くん、ちょっと髪拭いてあげるっち。タオル持って動かないでね……ふふ、いい匂いっち♪」
ELSEIF A == 1
PRINTFORMW 「がんばり屋さんの転校生くんを、うちがたっぷり癒やしてあげるっち……♪　肩、揉んであげるね」
ELSE
PRINTFORMW 「誰もいない夕方のプール、二人きりって……なんだか特別っちね。もう少しだけ、このままでいよっか」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「プールサイドで日向ぼっこしながら飲むスポーツドリンク、最高っちね～！　一口飲むっちか？」
ELSEIF A == 1
PRINTFORMW 「泳げない子の水泳講座、転校生くんも手伝ってくれて助かったっち。ほんと面倒見がいいっちね♪」
ELSE
PRINTFORMW 「しゃっちんがまた溺れかけてたから蘇生してきたっち……。ふぅ、あの子は目が離せないっちよ」
ENDIF
ENDIF
RETURN 0
ENDIF
RETURN 0
'''

def get_taiki_text():
    return '''@KOJO_TAIKI_K71
; 待機行動
IF CFLAG:1200 > 0 || BASE:0 <= 0\t; 【療養の目安】
A = RAND:3
IF A == 0
PRINTFORMW 「う～……ちょっと泳ぎすぎたっちかね……手足が鉛みたいに重いっち……」
ELSEIF A == 1
PRINTFORMW 「転校生くん……ごめんっち、今だけここで、少し横にならせてっちね……」
ELSE
PRINTFORMW 「ぷはぁ……さすがのうちも、今は水に入ったらそのまま沈んじゃうっち……休むっちよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おや、転校生くん。ちょうど一息ついてたとこっちよ。一緒にのんびりするっち？」
ELSEIF A == 1
PRINTFORMW 「次の休み時間、またひと泳ぎしようっちかね～♪　水に入ってると落ち着くっち」
ELSE
PRINTFORMW 「ん～、いい天気っちね！　こういう日はプールサイドで寝転がってると、最高の気分だっち」
ENDIF
ENDIF
RETURN 0
'''

def get_push_over_text():
    return '''@KOJO_PUSH_OVER_71
; 押し倒し
IF TFLAG:48 == 1\t; 【酔い・エフェクト】
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「んん……なんだか身体がぽかぽかして、水が恋しいっち……ねえ転校生くん、うちと涼むっち……？」
ELSEIF A == 1
PRINTFORMW 「あは……転校生くんのお顔が、水面に揺れてるみたいに二重に見えるっち……捕まえちゃうっちよ？」
ELSE
PRINTFORMW 「ちょっと酔っぱらっちゃったっちかね……でも、転校生くんが隣にいてくれるなら、甘えちゃうっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うひゃ～、視界がぐるぐるするっち！　転校生くん、ちょっと支えて……おっとっと!?」
ELSEIF A == 1
PRINTFORMW 「ふわぁ……身体に力が入らないっち。転校生くん、うちを水底までエスコートしてくれるっちか……？」
ELSE
PRINTFORMW 「んん～、ちょっと火照っちゃったっちね。転校生くんで冷まそうと思ったら……逆に熱くなってきたっち？」
ENDIF
ENDIF
ELSE
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「ふふっ、転校生くんから押し倒してくるなんて、隅に置けないっちね～？　うちのこと、どうしたいっちか♪」
ELSEIF A == 1
PRINTFORMW 「ういうい、そんな真剣なお顔で見つめられたら……うちだって、女の子の顔になっちゃうっちよ？」
ELSE
PRINTFORMW 「逃げないっちよ。……転校生くんなら、うちの全部、好きにしていいっちから……ね♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おわっ!?　転校生くん、急に押し倒すなんてどうしたっちか？　相撲の稽古っち？」
ELSEIF A == 1
PRINTFORMW 「ふふん、うちを組み伏せるなんていい度胸っちね！　水の中なら負けないっちけど……陸上じゃ分が悪いっちかね？」
ELSE
PRINTFORMW 「うひっ、近い近いっちよ！　……もう、あんまりからかうと、うちから仕返ししちゃうっちよ～？」
ENDIF
ENDIF
ENDIF
RETURN 0
'''

def get_event_com_text():
    return '''@KOJO_EVENT_COM_71
; 日常イベント（お茶・お菓子等）
SELECTCASE SELECTCOM
CASE 0
A = RAND:3
IF A == 0
PRINTFORMW 「わ、美味しそうなおやつっちね！　ひと泳ぎしてお腹ペコペコだったから、すっごく嬉しいっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くんとお茶してると、なんだかホッとするっちね～。のんびりした時間、大好物だっち」
ELSE
PRINTFORMW 「はい、半分こっち！　美味しいものは二人で分けたほうが、もっと美味しくなるっちよね♪」
ENDIF
CASEELSE
A = RAND:3
IF A == 0
PRINTFORMW 「わ、美味しそうなおやつっちね！　ひと泳ぎしてお腹ペコペコだったから、すっごく嬉しいっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くんとお茶してると、なんだかホッとするっちね～。のんびりした時間、大好物だっち」
ELSE
PRINTFORMW 「はい、半分こっち！　美味しいものは二人で分けたほうが、もっと美味しくなるっちよね♪」
ENDIF
ENDSELECT
RETURN 0
'''

def get_counter_kojo_text():
    return '''@COUNTER_KOJO_K71
; カウンター口上
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「油断大敵っちよ～♪　……ふふっ、転校生くんが隙だらけだから、後ろからぎゅーってしちゃったっち」
ELSEIF A == 1
PRINTFORMW 「んふふ、転校生くんの耳元でささやいてみたっち。……わ、真っ赤になってる！　可愛いっちね～♪」
ELSE
PRINTFORMW 「うちがリードしてあげるっち。ほら、ちからを抜いて……うちのぬくもり、感じてほしいっち……♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ほらほら、ぼーっとしてると水鉄砲くらわせちゃうっちよ～♪　……あはは、冗談っち！」
ELSEIF A == 1
PRINTFORMW 「んん？　転校生くん、ちょっと肩凝ってないっちか？　ほら、うちがマッサージしてあげるっち♪」
ELSE
PRINTFORMW 「ちょいちょいっと♪　ふふ、転校生くんのリアクションって、見てて飽きないっちね～」
ENDIF
ENDIF
RETURN 0
'''

def get_look_video_text():
    return '''@LOOK_VIDEO_KOJO_K71
; ビデオ鑑賞
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「うわっ……こうやって二人で並んで見てると、なんだかすごく恥ずかしいっちね……顔から火が出そうだっち」
ELSEIF A == 1
PRINTFORMW 「……ねえ、画面の中のうち、転校生くんにはどう見えてるっちか？　……綺麗、っち？　えへへ、嬉しいっち……♪」
ELSE
PRINTFORMW 「もう、転校生くんったら画面に釘付けっちね！　……本物のうちは、ここにいるっちよ……？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「客観的に自分の泳ぎのビデオ見るのって大事っちよね。……って、これ泳ぎのビデオじゃなかったっちー!?」
ELSEIF A == 1
PRINTFORMW 「ふふん、うちの身体、結構しなやかで綺麗に映ってるっちよね？　……って、どこ見てるっちか転校生くん！」
ELSE
PRINTFORMW 「うひゃ～、自分の声って録音で聞くと変な感じだっちね！　転校生くん、笑わないでほしいっちよ～」
ENDIF
ENDIF
RETURN 0
'''

def get_lunch_text():
    return '''@KOJO_LUNCH_K71
; 昼食口上
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「ご飯より泳ぎたい派のうちが、お昼休みを陸上で過ごすなんて……全部、転校生くんのせいっちね♪」
ELSEIF A == 1
PRINTFORMW 「はい、今日のお弁当のおかず、一口あげるっち！　……ほら、恥ずかしがらないで、あーんっちよ♪」
ELSE
PRINTFORMW 「転校生くんと食べるご飯って、なんでこんなに美味しいっちかね～。胸がいっぱいで、お腹もいっぱいだっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ご飯なんかより泳ぐほうが好きっちけど……転校生くんが誘ってくれたから、一緒に食べるっち！」
ELSEIF A == 1
PRINTFORMW 「購買のパン、争奪戦をくぐり抜けてゲットしてきたっちよ～！　転校生くんの分も買っておいたっち♪」
ELSE
PRINTFORMW 「早食いすると後で水に入ったとき横腹痛くなるっちからね。よく噛んで、のんびり食べるっちよ～」
ENDIF
ENDIF
RETURN 0
'''

def get_lunch_exercise_text():
    return '''@KOJO_LUNCH_EXERCISE_K71
; 昼食運動
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「食後の運動はストレッチが基本っち♪　転校生くん、身体かた～い！　うちが後ろから押してあげるっちね♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ、軽く手足伸ばすだけでも気持ちいいっちね。……ふふ、転校生くんの背中、大きくて頼もしいっち♪」
ELSE
PRINTFORMW 「あんまり激しく動くとお腹痛くなっちゃうっちから……ふたりで手を繋いで、ゆっくり歩こっか♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「食後すぐに激しく動くのは厳禁っちよ。まずは準備体操！　いっち、にっ、さん、しっ♪」
ELSEIF A == 1
PRINTFORMW 「プールサイドを軽くウォーキングっち。水面のキラキラ見てると、すっごくリフレッシュできるっちね～」
ELSE
PRINTFORMW 「転校生くん、ちゃんと深呼吸するっち。肺いっぱいに空気を吸い込むと、午後も頑張れるっちよ！」
ENDIF
ENDIF
RETURN 0
'''

def get_deck_battle_text():
    return '''@KOJO_DECK_BATTLE_K71, ARG
; 校内定期戦
SELECTCASE ARG

CASE 0
;--- 試合前（意気込み） ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くんの隣なら、うち、どんな強敵が相手でも負ける気がしないっち！　絶対勝ってくるっちね♪」
ELSEIF A == 1
PRINTFORMW 「うちの最高の泳ぎ、ううん、最高の力……全部転校生くんに捧げるっち！　しっかり見ててっちよ♪」
ELSE
PRINTFORMW 「ふふっ、二人の息はぴったりっち。最高の波に乗って、一気にゴールまで駆け抜けるっちよ！」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くんが組んでくれたデッキだっち、自信持って挑むっちよ！　ビシバシ勝っちゃうっち♪」
ELSEIF A == 1
PRINTFORMW 「がんばり屋さんの転校生くんに、勝利のプレゼントを届けたいっちね。うち、本気出すっちよ～！」
ELSE
PRINTFORMW 「緊張なんて波に流しちゃったっち！　転校生くん、うちの背中を押してほしいっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「さてさて、校内定期戦っちね！　全国優勝経験のあるうちの実力、見せつけてやるっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くん、作戦の指示は任せたっちよ。うちは水を得た魚みたいに大暴れしてくるっち！」
ELSE
PRINTFORMW 「相手も気合い入ってるっちね～。でも、のんびり構えつつ、勝負どころは逃さないっちよ！」
ENDIF
ENDIF

CASE 1
;--- 圧勝 ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「圧勝っち――！　えへへ、転校生くん、ただいまっち！　ぎゅーって抱きしめて褒めてほしいっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くんの愛のパワーで、波を切り裂いて大勝利だっち！　うち、今すっごく幸せっちよ～♪」
ELSE
PRINTFORMW 「完璧な勝利っちね！　転校生くんと一緒に掴んだ栄光、一生の宝物にするっち♪」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「やったっち、完勝だっち！　転校生くんの指示通りに動いたら、あっという間に勝てちゃったっちね♪」
ELSEIF A == 1
PRINTFORMW 「ふふん、どうっちか転校生くん！　うちのかっこいいとこ、ちゃんと目に焼き付けてくれたっち？」
ELSE
PRINTFORMW 「ぷはっ！　文句なしの勝利っちね。転校生くんとハイタッチっち！　いぇーい♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「わお、大勝利っち！　まるで魚雷みたいに一気に突っ走っちゃったっちね～♪」
ELSEIF A == 1
PRINTFORMW 「相手を寄せ付けない圧勝っち！　ふふん、君咲学院水泳部の実力、思い知ったっちか！」
ELSE
PRINTFORMW 「転校生くんのデッキ、完璧だったっちよ。息つく暇もないくらいの快勝だっち！」
ENDIF
ENDIF

CASE 2
;--- 勝利 ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「勝ったっちよ、転校生くん！　あなたの笑顔が見られて、うち、胸がいっぱいだっち……♪」
ELSEIF A == 1
PRINTFORMW 「ふふっ、二人で掴んだ勝利っちね。これからもずっと、転校生くんの隣で泳ぎ続けたいっち♪」
ELSE
PRINTFORMW 「転校生くんが信じてくれたから、最後まで諦めずに腕を振れたっち。ありがとうっちね♪」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「勝利のゴールタッチっち！　転校生くん、うち頑張ったっちよ～♪　頭なでてほしいっち！」
ELSEIF A == 1
PRINTFORMW 「ふぅ、いい勝負だったっちね！　でも最後は転校生くんへの想いが勝敗を分けたっち……なんてね♪」
ELSE
PRINTFORMW 「勝ててよかったっち～！　転校生くんの喜ぶ顔が見たくて、全力で泳ぎ切っちゃったっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「よーし、勝ち星ゲットっち！　いい流れに乗れたっちね、転校生くん♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ、ナイスゲームっち！　転校生くんのサポートのおかげで、きっちり勝ちを拾えたっちよ」
ELSE
PRINTFORMW 「勝負ありっちね！　しっかり練習してきた成果が、ちゃんと結果に結びついたっち♪」
ENDIF
ENDIF

CASE 3
;--- 辛勝 ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「ハァ……ハァ……き、厳しかったっちけど……転校生くんの顔が浮かんで、踏みとどまれたっち……！」
ELSEIF A == 1
PRINTFORMW 「あぶなかったっち～……！　でも負けたくなかったっち、転校生くんにカッコ悪いとこ見せたくないっちから……！」
ELSE
PRINTFORMW 「ぷはぁっ……！　ぎりぎりタッチの差で勝てたっち……転校生くん、ちょっと支えてほしいっち……♪」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「うひゃ～、心臓が口から飛び出るかと思ったっち！　でも勝ちは勝ちっちよね、転校生くん♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ……薄氷の勝利っちね。転校生くんの声援が聞こえなかったら、危なかったかもしれないっち」
ELSE
PRINTFORMW 「手強い相手だったっちけど……転校生くんとの特訓を思い出して、なんとか競り勝てたっち！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ぷはっ、大接戦だったっちね～！　コンマ何秒の差で逃げ切ったっち、危ない危ない！」
ELSEIF A == 1
PRINTFORMW 「ふぅ……まさに河童の川流れになるとこだったっち。勝てたのは幸運だったっちね」
ELSE
PRINTFORMW 「冷や汗かいたっちよ～！　でもこの接戦をモノにできたのは大きいっちね、転校生くん！」
ENDIF
ENDIF

CASE 4
;--- 惜敗 ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「くぅ……あと一歩届かなかったっち……ごめんね、転校生くん……次は絶対に勝つっちから……！」
ELSEIF A == 1
PRINTFORMW 「悔しいっち……！　転校生くんに勝利を届けたかったのに……っ。次は絶対に、リベンジだっち！」
ELSE
PRINTFORMW 「負けちゃったっちけど……転校生くんが隣にいてくれるだけで、すぐに前を向けそうだっち……ありがとね」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「惜しかったっち～……！　タッチの差でかわされちゃったっち。う～、悔しいっちよ～！」
ELSEIF A == 1
PRINTFORMW 「転校生くん、いいデッキ作ってくれたのに……うちの力不足だっち。次はもっと鍛えてくるっちね！」
ELSE
PRINTFORMW 「う～ん、波に乗り切れなかったっちね。でも次は負けないっちよ、転校生くんも付き合ってね！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「あちゃ～、惜敗っち！　最後の最後で詰めを誤っちゃったっちね、反省反省」
ELSEIF A == 1
PRINTFORMW 「うぐぐ、悔しいっちけど相手が一枚上手だったっち。次はリベンジ果たすっちよ、転校生くん！」
ELSE
PRINTFORMW 「あとほんの少しだったっちね～。負けは負けっち、しっかり分析して次へ繋げるっち！」
ENDIF
ENDIF

CASE 5
;--- 惨敗 ---
IF TALENT:88 || TALENT:89\t; 【親愛】/【相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「うう……完膚なきまでにやられちゃったっち……。転校生くん、情けないとこ見せてごめんっち……」
ELSEIF A == 1
PRINTFORMW 「こんなボロボロのうちでも……転校生くんは優しく迎えてくれるっちね……。次は絶対、笑顔にするっち！」
ELSE
PRINTFORMW 「悔しくて涙が出そうっちけど……転校生くんの前では泣かないっち。もっと強くなって戻ってくるっちよ！」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「ぐすっ……手も足も出なかったっち……。転校生くん、頭ポンポンして慰めてほしいっち……」
ELSEIF A == 1
PRINTFORMW 「完全に呑まれちゃったっちね……。でも転校生くん、うち、ここで諦めたりしないっちよ！」
ELSE
PRINTFORMW 「うわ～ん、大波に呑まれて沈没だっち～！　転校生くん、次勝つための特訓、ビシバシ頼むっち！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うひゃ～、見事なまでにコテンパンだっち！　上には上がいるっちね～、参った参った！」
ELSEIF A == 1
PRINTFORMW 「完敗っち……水底まで叩き落とされた気分だっちよ。出直してイチから鍛え直すっち！」
ELSE
PRINTFORMW 「うーん、完敗っちね！　でも落ち込んでても始まらないっち、転校生くん、反省会いくっちよ！」
ENDIF
ENDIF

ENDSELECT
RETURN 0
'''

def get_unaware_virgin_text():
    return '''@CHAR_UNAWARE_VIRGIN_71
; 無自覚処女喪失
IF TALENT:153 || TALENT:85\t; 【恋慕】 / 【愛】
A = RAND:3
IF A == 0
PRINTFORMW 「えっ……？　うち、処女じゃなかったっちか……？　そんな、水泳の練習で破れちゃったことあったんかな……」
ELSEIF A == 1
PRINTFORMW 「転校生くんに、ちゃんと初めてを捧げるつもりだったのに……。……ごめんね、嘘ついたわけじゃないっちよ……？」
ELSE
PRINTFORMW 「あたし、水泳ばっかりやってきたから……身体のこと、無頓着すぎたっちね……。でも、心は転校生くんが初めてだっちよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おや……？　血が出ないっちね。そういえば激しく泳いでるとき、股にチクッと痛みが走ったことあったような……」
ELSEIF A == 1
PRINTFORMW 「あたし、スポーツやってたから自然に破れちゃってたっちかね……。うひゃ、全然気づかなかったっち」
ELSE
PRINTFORMW 「膜はなくても、こういうことするのは転校生くんが初めてだっちよ？　……って、なんか恥ずかしいっちね」
ENDIF
ENDIF
RETURN 0
'''

def get_com310_text():
    return '''@COM310_K71
; 散策
IF TFLAG:18 >= 0\t; 【成功（失敗ではない）】
IF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「転校生くんと二人でお散歩、すっごく楽しいっちね♪　ほら、腕組んで歩いてもいいっちか？」
ELSEIF A == 1
PRINTFORMW 「風が気持ちいいっちね～。のんびり歩いてると、転校生くんとどこまでも行けちゃいそうだっち♪」
ELSE
PRINTFORMW 「ふふっ、校内を二人で歩いてると、みんなが羨ましそうに見てくるっちね。ちょっと誇らしいっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「のんびり散策するのもいい気分転換っちね！　おや、あそこに咲いてる花、水色で綺麗だっち♪」
ELSEIF A == 1
PRINTFORMW 「転校生くんと歩いてると、普段見慣れた校舎もなんだか新鮮に見えてくるっちね～」
ELSE
PRINTFORMW 「ふふん、いい散歩コース見つけたっち！　今度しゃっちんたちにも教えてあげようっちかね」
ENDIF
ENDIF
ELSE\t; TFLAG:18 == -1 【失敗】
IF TALENT:153 || TALENT:85\t; 【恋人】/【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「あれれ、急に雨が降ってきちゃったっち……！　転校生くん、雨宿りするっち！　こっちこっち！」
ELSEIF A == 1
PRINTFORMW 「うわっ、段差につまずいちゃったっち……！　転校生くん、支えてくれてありがとっちね、恥ずかしい～」
ELSE
PRINTFORMW 「目的地、通り過ぎちゃったっちかね……？　あはは、転校生くんとのおしゃべりに夢中になりすぎたっち♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おっとっと、工事中で行き止まりっちか～。うーん、こっちのルートは失敗だったっちね」
ELSEIF A == 1
PRINTFORMW 「うひゃ、強い風で砂埃が目に入っちゃったっち……！　転校生くん、ちょっとふーってしてほしいっち」
ELSE
PRINTFORMW 「うーん、歩き回ったらちょっと喉が渇いちゃったっちね。転校生くん、自販機でジュースおごって～？」
ENDIF
ENDIF
ENDIF
RETURN 0
'''

with open('ERB/CHAR/CHAR_71_棗ひびき_新設.ERB', 'rb') as f:
    content = f.read().decode('cp932')

lines = content.splitlines(keepends=True)

replacements = {
    '@KOJO_CLUB_K71': get_club_text,
    '@KOJO_TAIKI_K71': get_taiki_text,
    '@KOJO_PUSH_OVER_71': get_push_over_text,
    '@KOJO_EVENT_COM_71': get_event_com_text,
    '@COUNTER_KOJO_K71': get_counter_kojo_text,
    '@LOOK_VIDEO_KOJO_K71': get_look_video_text,
    '@KOJO_LUNCH_K71': get_lunch_text,
    '@KOJO_LUNCH_EXERCISE_K71': get_lunch_exercise_text,
    '@KOJO_DECK_BATTLE_K71': get_deck_battle_text,
    '@CHAR_UNAWARE_VIRGIN_71': get_unaware_virgin_text,
    '@COM310_K71': get_com310_text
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

print('Successfully applied Hibiki Part 1!')
