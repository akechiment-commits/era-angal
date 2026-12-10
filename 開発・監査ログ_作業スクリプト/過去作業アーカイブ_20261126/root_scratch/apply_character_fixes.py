# -*- coding: utf-8 -*-
"""
Apply precise rewrites for identified inconsistencies across target characters.
Preserves CP932 and CRLF.
"""
import glob
import re

# 1. K01 (Kanae): CASE 66 rewrite
# Polite, bookish, analyzing, flustered by dual simultaneous service
k01_case66 = """\tCASE 66\t;Ｗフェラ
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

# 2. K03 (Chiyo): CASE 66 rewrite
# Sweet, gentle, flustered, caring
k03_case66 = """\tCASE 66\t;Ｗフェラ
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

# 3. K04 (Kiko): CASE 66, CASE 67, CASE 78 rewrite
# Staccato dots "〜、〜……", timid, "あたし", "おろろ"
k04_case66 = """\tCASE 66\t;Ｗフェラ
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

k04_case67 = """\tCASE 67\t;足コキする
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

k04_case78 = """\tCASE 78\t;母乳飲み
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

# Write replacement helper
def replace_case(content, cid, new_block):
    # Regex to replace CASE cid ... up to next CASE or ENDSELECT
    pat = rf'(\tCASE {cid}\b.*?)(?=\n\tCASE |\n\tENDSELECT|\Z)'
    new_content, count = re.subn(pat, new_block, content, flags=re.DOTALL)
    return new_content, count

print("Definitions loaded.")
