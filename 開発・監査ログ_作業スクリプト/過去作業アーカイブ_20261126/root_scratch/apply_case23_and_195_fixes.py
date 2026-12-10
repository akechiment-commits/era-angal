# -*- coding: utf-8 -*-
"""
Apply precise character-aligned rewrites for CASE 23 and CASE 195.
Aligns with in-game mechanics:
- CASE 23: Assistant acts assertively on character (character is received/embraced assertively by assistant).
- CASE 195: Assistant is on top acting on character (character is receiving assistant from below).
"""
import glob
import re

# === CASE 195 Rewrites for K68 and K70 ===
# K68 (Fumi): Tsundere, receiving assistant from below
k68_195 = """\tCASE 195\t;騎乗位する
\t\t; ※【コマンド】助手がキャラの上に跨がって挿入する
\t\t; ※【キャラ受け】助手が上に跨がり動く側（キャラは下で支えて受ける側）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ちょ、ちょっと……っ！ なんであんたが上から覆いかぶさってくるのよ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「重いわよバカ……っ！ 下から見上げるなんて……恥ずかしくて顔が見られないじゃない……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「勝手に動かないでって言ってるでしょ……っ！ 息が合わなくて苦しいわよぉ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、くぅ……っ♪ 上から見下ろされるの……悔しいのに、ゾクゾクが止まらないじゃない……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あんたばっかり気持ちよさそうに揺れないでよ……っ、あたしもしっかり支えてあげるから……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふあぁ……っ♪ %LOCALS%が上で乱れる姿……すっごく綺麗で見惚れちゃうわぁ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K70 (Hotori): Relaxed gyaru, receiving assistant from below
k70_195 = """\tCASE 195\t;騎乗位する
\t\t; ※【コマンド】助手がキャラの上に跨がって挿入する
\t\t; ※【キャラ受け】助手が上に跨がり動く側（キャラは下で支えて受ける側）
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「おおう、%LOCALS%があたしの上に乗っかってくるんスか!? 逃げ場ゼロっしょ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふあぁ……下から見上げると迫力あるッスね……。ゆっくり動いてほしいッスよぉ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うわっ、重力で奥まで深く当たって……息が止まりそうッス……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んふぅ……っ♪ 上で必死に揺れてる%LOCALS%……マジで可愛すぎて唆るッスねぇ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、下からしっかり腰を支えてあげるッスから……好きなだけ揺らしちゃっていいッスよ～♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ～、あたしの上でトロけてる表情……最高のご馳走ッスね♪ 一緒にイッちゃおッス……♪」
\t\t\tENDIF
\t\tENDIF"""

# === CASE 23 Rewrites for all 12 characters ===
# Assistant assertively embraces character from above

# K01 (Kanae): Polite, analyzing, flustered by sudden assertive embrace
k01_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ま、待ってください……っ！ 押し倒すなんて、乱暴すぎます……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「手首を押さえられて……身動きが取れません。やめてください……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「そんなに強引に迫られたら……私、抵抗しきれません……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん……っ、いつもと違って強引なあなたも……存外、悪くないと思ってしまいます……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふっ、私を組み敷いて必死になっているお顔……とても愛らしいですよ……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「逃げられないように抱きすくめられて……胸の鼓動が重なってしまいます……♪」
\t\t\tENDIF
\t\tENDIF"""

# K02 (Yuki): Quiet, restrained, trapped under assistant
k02_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「急に、押し倒すなんて……。……手加減、して……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「（組み敷かれてる……。逃げ道、完全に塞がれた……）」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「強引なのは、こわい……。……ゆっくり、して……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……。強引に呑み込まれるの……身体が熱くて、逆らえない……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「（必死に腰を揺らしてる……。息遣い、全部聞こえる……）」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふ、ふ……。上から迫る顔、可愛い……。もっと、好きにして……」
\t\t\tENDIF
\t\tENDIF"""

# K03 (Chiyo): Sweet, worried, yielding
k03_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぇぇっ!? き、急に押し倒すなんて、わたしびっくりしちゃいます……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あわわ……そんなに強い力で抱きつかれたら、身動きが取れませんよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちょ、ちょっと待ってください……っ、心の準備がまだできてなくて……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……♪ そんなに必死に求められると、わたし全部受け入れたくなっちゃいます……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「えへへ、強引な%LOCALS%もすっごく情熱的で……胸がキュンキュンしちゃいます……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ、ぎゅーって組み伏せられたまま……二人で熱い海に溺れちゃいましょうね……♪」
\t\t\tENDIF
\t\tENDIF"""

# K04 (Kiko): Timid, trembling, staccato dots
k04_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃぅっ……!? き、急に、押し倒されちゃって……あたし、どうしたらいいの……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「お、おろろ……。手首、ぎゅって、押さえられて……逃げられないよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「乱暴に、しないで……っ。あたし、怖くて、身体が、震えちゃう……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、あぁっ……♪ 強引に、呑み込まれるの……胸が、じんじんして……熱いよぉ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふあぁ……っ、%LOCALS%が、上から、激しく動くの……あたし、とろけちゃう……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「えへへ……強引に、抱きしめられるの……あたし、嫌じゃないかも……もっと、きて……っ♪」
\t\t\tENDIF
\t\tENDIF"""

# K38 (Kaloa): Foreigner, katakana mix, flustered by sudden tackle
k38_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ワッ!? 急ニ押シ倒スナンテ、%LOCALS%モ情熱的スギルヨ～ッ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「チョ、チョット待ッテヨ～ッ！ ソンナニ強ク抱キツカレタラ動ケナイヨ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「乱暴ナノハ困ルヨォ……私、心ノ準備ガマダダヨ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ン、フゥ……♪ 強引ニ呑ミ込マレルノ……私ノ中マデ熱クナッテ痺レチャウヨ～ッ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「アハッ、上カラ迫ル%LOCALS%ノ顔……スッゴク綺麗デ、私トケチャイソウダヨ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「モット強ク抱キシメテネ♪ 二人デイッショニ、最高ノ場所マデ泳ギ切ッチャオウヨ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K39 (Momo): Gyaru, playful tsundere
k39_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「きゃっ!? ちょっと……いきなり押し倒すとか、何の冗談よぉ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「腕、ぎゅって掴まれて……動けないじゃん。ちょっとは手加減してよ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「強引すぎるってば……っ。あたしにも心の準備ってものがあるんだからね……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、くぅ……っ♪ 強引に呑み込んでくるくせに……すっごく熱くて、たまんないじゃん……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、必死な顔で見下ろしてきちゃって……そんなに早くあたしと交わりたかったの……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ……逃がさない気配、伝わってくるよ。いいよ、このまま好きにしちゃいなよ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K40 (Hayate): Tomboy, athlete, resistant then enjoying
k40_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ!? おい、いきなりタックルみたいに押し倒すなんて反則だろ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くそっ、上から組み敷かれちまうと……身動きが全然取れねぇじゃねーか……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「待てって、少しは落ち着けよ！ そんなに焦らなくたって逃げやしねーよ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、あぁっ……♪ 強引に呑み込まれるの……ゾクゾクして腰が勝手に跳ねちまう……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「へへっ、あんたに上から力づくで奪われるの……悔しいのになんか燃えてきちゃうな……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「いいぜ、そこまで必死ならとことん付き合ってやるよ！ 二人で派手に果てようぜ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K67 (Mashiro): Cheerleader, energetic, flustered
k67_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ!? ちょっと%LOCALS%……っ、急に押し倒すなんて乱暴すぎるぞ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ……っ、両手を押さえつけられて……アタシ、身動きが取れないぞ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「転校生くん、助けてくれ……っ！ %LOCALS%が急に襲いかかってきて……アタシ困っちゃうぞ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、ふぅ……っ♪ 強引に呑み込まれるの……すっごく熱くて、頭がクラクラしてきちゃうぞ……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、必死な顔で腰を揺らす%LOCALS%……すっごく可愛くて煽られちゃうぞ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ……っ、上から組み敷かれたまま見つめ合っちゃうの……すっごくドキドキして止まらないぞ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K68 (Fumi): Tsundere, high pride
k68_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「きゃっ!? ちょっと、いきなり押し倒すなんて……何の真似よバカ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「手首を押さえつけるなんて……乱暴すぎるでしょ！ 離しなさいよ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「な、何よその目は……！ あたしを力づくで組み敷いて、何を企んでるのよ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、くぅ……っ♪ あんたなんかに強引に奪われるなんて……悔しいのに気持ちいいじゃない……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはぁ……っ、必死な顔で腰振っちゃって……あたしを夢中にさせた責任、取りなさいよね……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふん、逃がさない気なら覚悟しなさい！ あんたの体、あたしので全部蕩けさせてあげるわ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K69 (Hajime): Gentle, miko, yielding
k69_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「きゃっ……!? %LOCALS%、急に押し倒すなんて……わたし、びっくりしちゃったよ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「両手をぎゅって掴まれて……動けないな。少しだけ、手加減してくれると嬉しいな……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「強引に迫られるの、なんだかドキドキして……息が苦しくなっちゃうね……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん……っ♪ 強引に呑み込んでくれる感触……すっごく温かくて、わたし全部許しちゃいそうだよ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふ、必死なお顔で求めてくれるの……お姉さんとして、すっごく愛おしくなっちゃうな……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはぁ……ぎゅーって組み敷かれたまま……二人でひとつに溶け合っていこうね……♪」
\t\t\tENDIF
\t\tENDIF"""

# K70 (Hotori): Laid-back gyaru
k70_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「おおうっ!? 急にタックルかまして押し倒すとか、マジでビビるッスよぉ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「上からガッチリ組み敷かれて……あたし、完全に逃げ場ナシっしょ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちょ、ちょっと落ち着いてほしいッス！ そんなに急がなくても逃げないんで……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んふぅ……っ♪ 強引に呑み込まれちゃうの……熱くてゾクゾクがヤバいッスねぇ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、必死な顔で腰振っちゃって！ %LOCALS%ってば、マジで情熱的ッスね～♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふ～、組み敷かれたまま見つめ合っちゃうの……最高にエモくてアガるッスね♪ 一緒にイこ……♪」
\t\t\tENDIF
\t\tENDIF"""

# K71 (Hibiki): Energetic, sporty, "〜っち"
k71_23 = """\tCASE 23\t;逆レイプ
\t\t; ※【コマンド】助手がキャラを強引に押し倒して交わる
\t\t; ※【キャラ受け】助手に強引に押し倒され受け入れられる側
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わわっ!? %LOCALS%、急に押し倒すなんて……反則だっちよぉ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ……っ、上から組み敷かれちゃうと、うち全然身動きが取れないっち……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちょっと待つっち……！ 力づくで迫られるの、緊張して心臓が飛び出そうだっちよ……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん、あぁっ……♪ 強引に呑み込まれるの……熱くて、腰が勝手に浮いちゃうっち……っ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あはっ、必死な顔で腰を揺らす姿……すっごく可愛くて、うちも興奮しちゃうっちよ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「逃がさないでっちね♪ このままぎゅーって繋がったまま、二人で天国まで行っちゃおっち……♪」
\t\t\tENDIF
\t\tENDIF"""

# Helper to replace CASE
def update_case(fpath, cid, new_block):
    with open(fpath, 'r', encoding='cp932', newline='') as f:
        content = f.read()
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    pat = rf'(\tCASE {cid}\b.*?)(?=\n\tCASE |\n\tENDSELECT|\Z)'
    new_norm = new_block.replace('\r\n', '\n')
    content, count = re.subn(pat, new_norm, content, flags=re.DOTALL)
    if count != 1:
        print(f"ERR: {fpath} CASE {cid} count={count}")
    lines = content.split('\n')
    with open(fpath, 'wb') as f:
        f.write('\r\n'.join(lines).encode('cp932'))

# Apply CASE 195
update_case(glob.glob('ERB/CHAR/CHAR_68_*新設.ERB')[0], 195, k68_195)
update_case(glob.glob('ERB/CHAR/CHAR_70_*新設.ERB')[0], 195, k70_195)

# Apply CASE 23 for all 12
c23_map = {
    1: k01_23, 2: k02_23, 3: k03_23, 4: k04_23,
    38: k38_23, 39: k39_23, 40: k40_23,
    67: k67_23, 68: k68_23, 69: k69_23, 70: k70_23, 71: k71_23
}

for cno, block in c23_map.items():
    fp = glob.glob(f'ERB/CHAR/CHAR_{cno:02d}_*新設.ERB')[0]
    update_case(fp, 23, block)

print("OK")
