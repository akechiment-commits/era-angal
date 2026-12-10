# -*- coding: utf-8 -*-
"""
Complete, robust script to apply character-matched rewrites to all target files.
Preserves CP932 and CRLF.
"""
import glob
import re
import os

# Definitions of rewritten blocks

# --- K01 (Kanae) ---
k01_66 = """\tCASE 66\t;Ｗフェラ
\t\t; ※【コマンド】対象一人が主人と助手の二本の男根に交互・同時に奉仕する
\t\t; ※【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「二人分だなんて……っ。私のお口一つでは、とても間に合いません……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あ、あちらもこちらも……交互になんて、息を吸う暇もありません……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「同時に見つめられながらだなんて……っ。どこまで私を困らせれば気が済むのですか……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむ……っ、交互に口元を寄せて……ふふ、二人ともそんなに熱くして……存外、悪くない眺めです……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふっ、二本同時に舌を這わせるのも……だんだん要領が掴めてきました……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「両側から熱い視線を浴びながら奉仕するの……胸がドキドキして、熱くなってしまいます……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K03 (Chiyo) ---
k03_66 = """\tCASE 66\t;Ｗフェラ
\t\t; ※【コマンド】対象一人が主人と助手の二本の男根に交互・同時に奉仕する
\t\t; ※【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あわわ……っ、二本も同時に目の前にあるなんて、わたしのお口足りなくなっちゃいます……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぇぇ……交互にぺろぺろするの、あっちもこっちもで忙しいよぉ……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んむっ……両方から熱いのが当たって……わたし、どうしたらいいか迷っちゃいます……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えへへ……二人とも待っててね？ 交互に優しくちゅってしてあげるからね……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ん……じゅるっ……♪ 二人同時に喜んでもらえると、わたしもすっごく嬉しいです……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ、二本ともピクピクしてて可愛い……っ。いっぱい甘やかしてあげますね……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K04 (Kiko) ---
k04_66 = """\tCASE 66\t;Ｗフェラ
\t\t; ※【コマンド】対象一人が主人と助手の二本の男根に交互・同時に奉仕する
\t\t; ※【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむ……っ！ 二本、同時に、なんて……。あたしのお口、塞がっちゃって……息、できない……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっち、舐めて……こっち、吸って……。忙しくて、あたし、クラクラ、しちゃう……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「お、おろろ……。二つの先っぽ、交互に、なんて……。あたし、どうしたらいいの……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んちゅ……っ。ふふ、二本とも、熱くて、ビクビク、してる……。あたし、夢中に、なっちゃう……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「交互に、お口で、吸い付くの……すっごく、ドキドキ、しちゃう……。もっと、奉仕、します……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「二人とも、あたしのお口で、感じてくれてる……？ えへへ、もっと、いっぱい、してあげるね……♪」
\t\t\tENDIF
\t\tENDIF"""

k04_67 = """\tCASE 67\t;足コキする
\t\t; ※【コマンド】助手がキャラの男根を足で愛撫する
\t\t; ※【キャラ受け】助手に足でされる側（37足扱きと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃぅ……っ！ %LOCALS%の足の裏で、あたしのここ、踏まれるの……変な感じ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「お、おろろ……。足でシゴかれるたび、ゾクゾクして……あたし、腰が浮いちゃう……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「や、やだ……っ。足の指先で先っぽを擦られるの……くすぐったくて、変になっちゃう……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、あぁっ……♪ つるつるした足裏で挟まれるの……手より熱くて、たまらないよぉ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふ……っ、足先で器用に扱かれるの……すっごく気持ちいい……。もっと、踏んでぇ……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「足で擦り上げられるたび……じわじわ熱くなって……あたし、我慢できなくなっちゃう……っ♪」
\t\t\tENDIF
\t\tENDIF"""

k04_78 = """\tCASE 78\t;母乳飲み
\t\t; ※【コマンド】助手がキャラの胸から分泌される母乳を吸い飲む
\t\t; ※【キャラ受け】母乳を飲まれる側（分泌状態前提）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぁ……っ！ %LOCALS%に、胸、ちゅうちゅう、吸われてる……。お乳、飲まれちゃう……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「は、恥ずかしいのに……吸われるたび、胸の奥、じんって熱くなって……変な気分……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「おろろ……。あたしのお乳、そんなに美味しいのかな……？ 恥ずかしくて顔から火が出そう……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んんっ……♪ ちゅうちゅう音を立てて飲んでくれるの……胸がキュンってして、嬉しいな……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふあぁ……っ、全部吸い出される感覚……ゾクゾクして、頭がぽわぽわになっちゃう……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「えへへ……いっぱい飲んでね？ %LOCALS%に飲んでもらえるなら、あたし、幸せだよ……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K40 (Hayate) ---
k40_67 = """\tCASE 67\t;足コキする
\t\t; ※【コマンド】助手がキャラの男根を足で愛撫する
\t\t; ※【キャラ受け】助手に足でされる側（37足扱きと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ……おい、足で踏みつけるように扱くなんて、どんな趣味してんだよ……っ!?」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くそっ……手と違って足裏のひんやりした感触が……変にゾクゾクしてきちまうじゃねーか……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちょ、指先でそこ突くなって！ 声が我慢できなくなんだろ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「へへっ、足で踏まれて感じてる姿なんて……あんたに見られたら一生からかわれちまうな……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ん、あぁっ……♪ 足裏でぎゅっと挟まれるの、マジでヤバい……もっと強く擦ってくれよ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くぅ……っ、足先で弄ばれるの……ゾクゾクが止まんねぇ……！ このままイかせてくれ……っ♪」
\t\t\tENDIF
\t\tENDIF"""

k40_81 = """\tCASE 81\t;フィストファック
\t\t; ※【コマンド】助手が対象の膣に拳を挿入する
\t\t; ※【キャラ受け】助手に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「う、嘘だろ……っ!? 腕ごと入るわけねーだろ！ 裂けちまうって……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ぐっ……ぁぁっ……！ お腹の奥まで、みっちり広げられて……息ができねぇ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「や、やめろ……っ！ あたし、こんな無茶なこと耐えられねーよぉ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……っ、はぁ……っ！ お腹の中が全部埋まっちまう感覚……ヤバい、頭が真っ白になる……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅっ……♪ 拳が蠢くたびにお腹の奥が熱くなって……壊れちまいそうなのに気持ちいい……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「へへ……っ、あたしの中、こんなに広げられちまって……もう元に戻れねーかもな……っ♪」
\t\t\tENDIF
\t\tENDIF"""

k40_82 = """\tCASE 82\t;アナルフィスト
\t\t; ※【コマンド】助手が対象のアナルに拳を挿入する
\t\t; ※【キャラ受け】助手にアナルへ拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「おい待てって……っ！ お尻に拳なんて、絶対に無理だってば……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひぃっ……ぁぁっ……！ 尻の奥が引き裂かれそうなくらい突っ張って……痛ぇよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くそっ……こんな太いのがお尻に入り込むなんて……あたし、どうかしちまいそうだ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、ぐぅぅ……っ！ お尻の奥まで拳で抉られるの……痺れるような熱さで狂いそうだ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あ、あはぁっ……♪ お尻がこんなに広げられてんのに……ゾクゾクして腰が勝手に動いちまう……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「へへ……お尻の中、拳の形がわかるくらいみっちりだ……っ。もっと奥まで突っ込んでくれよ……っ♪」
\t\t\tENDIF
\t\tENDIF"""

k40_83 = """\tCASE 83\t;両穴フィスト
\t\t; ※【コマンド】助手が対象の膣とアナルに同時に拳を挿入する
\t\t; ※【キャラ受け】両穴に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「り、両方同時だと……っ!? ふざけんな、身体が真っ二つに裂けちまうぞ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ぎ、ぐあぁぁっ……！ 前も後ろも腕で塞がれて……お腹が張り裂けそうだよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「た、助けてくれ……っ！ 息もできねぇし、お腹の中がめちゃくちゃにされちまう……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あ、はぁぁっ……！ 前も後ろもお腹の奥で擦れ合って……あたし、完全に狂っちまいそうだ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅぅ……っ♪ 両穴を腕で抉られるの……凄すぎて、涙もヨダレも止まんねーよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「へへっ……お腹の中、全部あんたの腕で支配されちまってる……最高に気持ちいいぞ……っ♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K68 (Fumi) ---
k68_79 = """\tCASE 79\t;乳搾り
\t\t; ※【コマンド】助手がキャラの胸を手で搾って母乳を出す
\t\t; ※【キャラ受け】母乳を搾られる側（分泌状態前提）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあっ!? ちょっと……っ、胸をそんなふうに搾らないでよ……っ、ミルクが溢れ出ちゃうじゃないの……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くっ……そんな手つきで根元から絞られたら……っ、恥ずかしい雫が止まらなくなっちゃう……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「や、やめなさいよバカ……っ！ じわじわ搾り出されるの……恥ずかしくて顔から火が出そうなのよ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふあぁっ……♪ 搾られるたびに胸の張りが解けて……変に気持ちよくなってきちゃうなんて悔しいわぁ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ん、んくぅ……っ！ 先端からピュッて飛び出るの、じっと見ないでよぉ……っ、もっと搾ってぇ……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはぁ……っ♪ %LOCALS%の手、すっごく気持ちいい……全部絞り尽くして空っぽにしてちょうだい……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K69 (Hajime) ---
k69_37 = """\tCASE 37\t;足扱き
\t\t; ※【コマンド】キャラが足を使って助手の男根を愛撫する
\t\t; ※【キャラ奉仕】キャラが助手に足で奉仕する側（67と混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふふ、足でお手入れするの、なんだか照れちゃうな……。痛くないように、優しく足裏で撫でるね」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「足の指先で挟むの、ちょっと難しいけど……こうして擦り上げると気持ちいいかな……？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「足先で触るたびにビクビク跳ねるんだね……っ。なんだか不思議で、ドキドキしちゃうな」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えへへ、わたしの足裏で擦り上げられるの、すっごく感じてくれてるね……もっとシゴいてあげるね……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「両足でぎゅって挟んで、優しく上下させてあげる……ふふ、先端から汁が溢れて足がぬるぬるだよ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「足の裏で押し潰すように擦るの……喜んでもらえて嬉しいな。いっぱい出していいからね……♪」
\t\t\tENDIF
\t\tENDIF"""

k69_66 = """\tCASE 66\t;Ｗフェラ
\t\t; ※【コマンド】対象一人が主人と助手の二本の男根に交互・同時に奉仕する
\t\t; ※【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あ……二本同時に目の前に並ぶと、迫力があってドキドキしちゃうね……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっちをお口でくわえて、こっちを手で扱いて……忙しくてお顔が火照っちゃうよ……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「交互に舌を這わせるね……じゅるっ。二人とも待ってて、順番に気持ちよくするからね……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむ……ちゅっ……♪ 二本ともすっごく熱くて、わたしのお口が足りなくなっちゃいそうだよ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふ、二人同時に喜んでくれるの、なんだかとても誇らしいな……いっぱい吸い付いてあげるね……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「左右から頬に熱いのが当たって……すっごく幸せな気分だよ。二人とも一緒にイっていいからね……♪」
\t\t\tENDIF
\t\tENDIF"""

k69_79 = """\tCASE 79\t;乳搾り
\t\t; ※【コマンド】助手がキャラの胸を手で搾って母乳を出す
\t\t; ※【キャラ受け】母乳を搾られる側（分泌状態前提）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふあぁ……っ、そんなふうに両手で搾られると……白いお乳がぽたぽた零れちゃうよぉ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「胸が張って少し重たかったから……絞り出してもらえると、なんだかホッとしちゃうな……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「や、優しくしてね……？ 根元からぎゅーってされると、甘い痺れが走っちゃうの……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん……っ♪ %LOCALS%に手で絞り出されるの、胸の奥がじんじんしてすっごく気持ちいいよ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふ、勢いよくピュッて飛んじゃったね……恥ずかしいけど、もっといっぱい搾ってほしいな……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはぁ……胸のお手入れしてもらうの、なんだか赤ちゃんになったみたいで幸せだなぁ……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K70 (Hotori) ---
k70_79 = """\tCASE 79\t;乳搾り
\t\t; ※【コマンド】助手がキャラの胸を手で搾って母乳を出す
\t\t; ※【キャラ受け】母乳を搾られる側（分泌状態前提）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「おおう……っ!? そんなにグイグイ搾られたら、ミルクがピュッて飛び出ちゃうッスよぉ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふあぁ……っ！ 胸がパンパンに張ってたから、搾り出されるとマジで助かるッス……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うわっ、手加減してほしいッス……！ 根元からグーって絞られるの、変な声が出ちゃうんで……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んあぁ……っ♪ 搾られるたびに熱いのがビューって……っ！ 恥ずかしいけど、めっちゃスッキリするッス……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、勢いよく飛び散っちゃってるッスね！ %LOCALS%の手つき、マジで気持ちよすぎるッス……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ～、全部搾り取って空っぽにしてほしいッス……遠慮しないでジャンジャン絞っちゃってくだサイ……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K38 (Kaloa) ---
k38_81 = """\tCASE 81\t;フィストファック
\t\t; ※【コマンド】助手が対象の膣に拳を挿入する
\t\t; ※【キャラ受け】助手に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「エエッ!? ウソデショ……手ガ丸ゴト入ルナンテ、私ノオ腹壊レチャウヨ～っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ヒィッ……アアッ……！ オ腹ノ中ガパンパンニ広ゲラレテ……息ガ苦シイヨ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ヤ、ヤメテ～ッ！ ソンナ大キイノ、私ノ体ニ入ルワケナイヨォ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ハァ……ッ、ハァ……ッ！ オ腹ノ奥マデみっちり埋マル感覚……スゴイ、頭ガポワポワニナルヨ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「クゥッ……♪ 腕ガ動クタビニ中ガ熱クナッテ……壊レソウナノニ気持チイイヨ～ッ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「アハッ、私ノ中、コンナニ広ゲラレチャッタネ……スッゴク深クテ、トケチャイソウダヨ……♪」
\t\t\tENDIF
\t\tENDIF"""

k38_82 = """\tCASE 82\t;アナルフィスト
\t\t; ※【コマンド】助手が対象のアナルに拳を挿入する
\t\t; ※【キャラ受け】助手にアナルへ拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「チョット待ッテヨ～ッ！ お尻ニ手ナンテ、絶対ニ入ラナイヨ～ッ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ウワァッ……！ お尻ガ裂ケチャイソウダヨ……痛クテ涙ガ出チャウ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ソンナ太イノ無理ダヨォ……ッ！ %LOCALS%、オ願イダカラ抜イテ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ン、グゥゥ……ッ！ お尻ノ奥マデ手デ抉ラレルノ……熱クテ痺レチャウヨ～ッ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ア、アハァッ……♪ お尻ガコンナニ広ゲラレテルノニ……ゾクゾクシテ腰ガ勝手ニ動クヨ……ッ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「スゴイ……お尻ノ中、腕ノ形ガ分カルクライみっちりダヨ……モット奥マデ突イテェ……♪」
\t\t\tENDIF
\t\tENDIF"""

k38_83 = """\tCASE 83\t;両穴フィスト
\t\t; ※【コマンド】助手が対象の膣とアナルに同時に拳を挿入する
\t\t; ※【キャラ受け】両穴に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「リ、両方同時ナンテ無理ダヨ～ッ！ 私ノ体ガ二ツニ裂ケチャウヨ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ギャァァッ……！ 前モ後ロモ腕デ塞ガレテ……オ腹ガ破裂シチャウヨォ……ッ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「タ、助ケテヨ～ッ！ 息ガ出来ナイヨ、オ腹ノ中グチャグチャニサレチャウ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ア、ハァァッ……！ 前モ後ロモオ腹ノ奥デ擦レ合ッテ……私、完全ニ狂ッチャイソウダヨ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「クゥゥ……ッ♪ 両穴ヲ腕デ抉ラレルノ……スゴスギテ、涙モヨダレモ止マラナイヨォ……ッ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「アハッ……オ腹ノ中、全部%LOCALS%ノ腕ニナッチャッタ……最高ニ気持チイイヨ……♪」
\t\t\tENDIF
\t\tENDIF"""

# --- K39 (Momo) ---
k39_81 = """\tCASE 81\t;フィストファック
\t\t; ※【コマンド】助手が対象の膣に拳を挿入する
\t\t; ※【キャラ受け】助手に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ!? ちょっと待ってよ、腕丸ごと入れる気!? 裂けちゃうじゃん、バカ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「痛っ……ぁぁっ……！ お腹の中、無理やり押し広げられて……息が詰まりそう……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「や、やめてよぉ……っ！ こんな無茶なサイズ、入るわけないでしょ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……っ、はぁ……っ！ お腹の奥までみっちり埋まる感覚……ヤバい、頭おかしくなりそう……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅっ……♪ 腕が動くたびにお腹の中がぐちゃぐちゃに擦れて……変に気持ちよくなってきちゃう……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはっ、あたしの中、こんなに広げちゃって……もう戻れなくなっても知らないんだからね……っ♪」
\t\t\tENDIF
\t\tENDIF"""

k39_82 = """\tCASE 82\t;アナルフィスト
\t\t; ※【コマンド】助手が対象のアナルに拳を挿入する
\t\t; ※【キャラ受け】助手にアナルへ拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ちょ、冗談でしょ!? お尻に拳なんて入るわけないじゃん……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひぃっ……ぁぁっ……！ お尻が引き裂かれそう……っ、痛い、抜いてよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「嘘でしょ……こんなの入ったらお尻壊れちゃう……っ、やめてってばぁ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、ぐぅぅ……っ！ お尻の奥まで拳で抉られるの……痺れるくらい熱くて狂いそう……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あ、あはぁっ……♪ お尻がこんなに広げられてるのに……ゾクゾクして腰が勝手に浮いちゃう……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ……お尻の中、拳の形がわかるくらいみっちりじゃん……もっと奥まで突っ込んでよぉ……♪」
\t\t\tENDIF
\t\tENDIF"""

k39_83 = """\tCASE 83\t;両穴フィスト
\t\t; ※【コマンド】助手が対象の膣とアナルに同時に拳を挿入する
\t\t; ※【キャラ受け】両穴に拳を挿入される側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「り、両方同時なんて絶対に無理……っ！ あたしの身体が真っ二つに裂けちゃうよ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ぎ、ぐあぁぁっ……！ 前も後ろも腕で塞がれて……お腹が張り裂けそうだよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「た、助けてよ……っ！ 息もできないし、お腹の中めちゃくちゃにされちゃう……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あ、はぁぁっ……！ 前も後ろもお腹の奥で擦れ合って……あたし、完全に狂っちゃいそう……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅぅ……っ♪ 両穴を腕で抉られるの……凄すぎて、涙もヨダレも止まんないよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはっ……お腹の中、全部%LOCALS%の腕に支配されちゃってる……最高に気持ちいいじゃん……♪」
\t\t\tENDIF
\t\tENDIF"""

# Function to update a file
def update_cases(fpath, replacements):
    with open(fpath, 'r', encoding='cp932', newline='') as f:
        content = f.read()
    
    # Normalize CRLF
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    
    for cid, new_block in replacements.items():
        # Match from CASE cid up to next CASE or ENDSELECT
        pat = rf'(\tCASE {cid}\b.*?)(?=\n\tCASE |\n\tENDSELECT|\Z)'
        new_block_norm = new_block.replace('\r\n', '\n')
        content, count = re.subn(pat, new_block_norm, content, flags=re.DOTALL)
        if count != 1:
            print(f"Warning: {fpath} CASE {cid} replaced {count} times!")
            
    # Write back with CRLF
    lines = content.split('\n')
    out_text = '\r\n'.join(lines)
    with open(fpath, 'wb') as f:
        f.write(out_text.encode('cp932'))
    print(f"Updated {fpath} ({len(replacements)} cases)")

# Apply replacements to each file
# 1. K01
f_k01 = glob.glob('ERB/CHAR/CHAR_01_*新設.ERB')[0]
update_cases(f_k01, {66: k01_66})

# 2. K03
f_k03 = glob.glob('ERB/CHAR/CHAR_03_*新設.ERB')[0]
update_cases(f_k03, {66: k03_66})

# 3. K04
f_k04 = glob.glob('ERB/CHAR/CHAR_04_*新設.ERB')[0]
update_cases(f_k04, {66: k04_66, 67: k04_67, 78: k04_78})

# 4. K40
f_k40 = glob.glob('ERB/CHAR/CHAR_40_*新設.ERB')[0]
update_cases(f_k40, {67: k40_67, 81: k40_81, 82: k40_82, 83: k40_83})

# 5. K68
f_k68 = glob.glob('ERB/CHAR/CHAR_68_*新設.ERB')[0]
update_cases(f_k68, {79: k68_79})

# 6. K69
f_k69 = glob.glob('ERB/CHAR/CHAR_69_*新設.ERB')[0]
update_cases(f_k69, {37: k69_37, 66: k69_66, 79: k69_79})

# 7. K70
f_k70 = glob.glob('ERB/CHAR/CHAR_70_*新設.ERB')[0]
update_cases(f_k70, {79: k70_79})

# 8. K38
f_k38 = glob.glob('ERB/CHAR/CHAR_38_*新設.ERB')[0]
update_cases(f_k38, {81: k38_81, 82: k38_82, 83: k38_83})

# 9. K39
f_k39 = glob.glob('ERB/CHAR/CHAR_39_*新設.ERB')[0]
update_cases(f_k39, {81: k39_81, 82: k39_82, 83: k39_83})

print("All replacements executed.")
