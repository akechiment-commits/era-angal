# -*- coding: utf-8 -*-
"""Fill @KOJO_ASSI_COM_K62 Batch 3b (CASE 60..257) in CHAR_62_黒森すず_新設.ERB."""

from pathlib import Path
import sys

TARGET = Path("ERB/CHAR/CHAR_62_黒森すず_新設.ERB")


def read_cp932(path: Path) -> str:
    return path.read_bytes().decode("cp932")


def write_cp932_crlf(path: Path, text: str) -> None:
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
    path.write_bytes(text.encode("cp932"))


def main() -> int:
    text = read_cp932(TARGET).replace("\r\n", "\n")

    start_marker = "\t; ※【コマンド】対象から助手にキスさせる（対象が能動）\n"
    end_marker = "\t; ※【コマンド】対象と助手が並んで勉強する\n"
    s_idx = text.index(start_marker)
    e_idx = text.index(end_marker, s_idx)

    new_block = """\t; ※【コマンド】対象から助手にキスさせる（対象が能動）
\t; ※キャラが助手にキスする側（能動）
\tCASE 60\t;助手にキスさせる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うぅ……ボクから迫るなんて照れるじゃないか、%LOCALS%。弟くんもニヤニヤするなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ん……唇が触れただけで、心臓の音がばれてしまいそうだな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「こ、これで満足か？　急に顔を向けられて驚いたんだぞ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ちゅ……♪　ほら%LOCALS%、お姉ちゃんから奪ってやるぞ。目を逸らすなよ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……おまえの唇、やけに柔らかいな。もう一回してもいいだろう？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ククク、真っ赤じゃないか%LOCALS%♪　ボクのキスに酔ったか？」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に助手の女性器を舐めさせる（対象の奉仕）
\t; ※【キャラ攻め】キャラが助手の女性器を舐める側。舐められる1と混同するな
\tCASE 61\t;クンニ強制
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えっ、ボクが%LOCALS%を舐めるのか……！？　痛かったらすぐ合図しろよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……おまえの熱い息がすぐそばで聞こえて、こっちまで照れてくるな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「力加減が分からん……。平気か%LOCALS%？　嫌なら止めるから言えよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ちゅっ……♪　%LOCALS%の甘い声が零れるたび、もっと意地悪したくなるな☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んん……どうだ、お姉ちゃんの舌は？　無理してなければもっと続けてやるぞ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふん、腰が浮いているぞ%LOCALS%。全部おまえの望むままにしてやろうか」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラと助手の二人で主人の男根を股間で挟んで奉仕する
\t; ※【協力奉仕】助手と協力してマスターに奉仕
\tCASE 62\t;ダブル素股
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、%LOCALS%と呼吸を合わせるなんて難しいぞ……！　弟くん、じっと見るなよぉ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひゃっ……二人の太ももに熱さが伝わって、ボクまで変になりそうだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ペースが掴めないな……。%LOCALS%、もう少しゆっくり動こうぜ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、どうだ弟くん♪　ボクと%LOCALS%の挟み撃ちから逃れられると思うなよ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の肌まで一緒に擦れて、おまえに奉仕してるのに気持ちいいな♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら弟くん、贅沢な眺めだろう？　お姉ちゃんたちに身を任せていればいいのだ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象ともう一人の女性器同士を擦り合わせる
\t; ※相互（女性器同士を合わせる）
\tCASE 63\t;貝あわせ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……%LOCALS%、熱いところ同士が当たって……っ、力が抜けてしまうよぉ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……音がくちゅくちゅ響いて、弟くんの前で恥ずかしすぎる……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……うまくリズムが合わないな。急がないでくれ、%LOCALS%……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の柔らかな熱と重なって、全身が蕩けてしまいそうだ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……同じ場所が同時に痺れて、息が揃ってくるのが分かるよ……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もっと強く押し当ててもいいぞ%LOCALS%♪　一緒にイこうぜ……！」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】主人側・助手側・対象の3者による行動の組み合わせ（前後コマンドからの自動遷移を含む）。
\t; ※【行動分岐】TFLAG:40=主人側、TFLAG:41=助手側（1=V挿入、2=A挿入、3=口奉仕）。40側の3は対象→主人、41側の3は助手→対象。同一行動種別の組み合わせは現在の遷移条件では発生しない。
\tCASE 64\t;3P
\t\tIF TFLAG:40 == 1 && TFLAG:41 == 2
\t\t\t; ▼発生条件: 主人側V・助手側A（直接指定を含む）。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……ちょっと待て弟くんっ！　%LOCALS%も一回息を整えさせてくれよぉ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うぐっ……こんなにきつくて息が詰まる……っ、二人して好き勝手するなっ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「やだぁ……頭が追いつかないよぉ……！　お姉ちゃんの声を聞いてくれ、待ってっ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あぁっ……弟くんも%LOCALS%も熱すぎて、体がバラバラになりそうだ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……息が苦しいくらい満たされて、もう声しか出ないよ……っ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……おまえたちに翻弄されるのも悪くないが、ペースが速すぎるってば……！」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:40 == 1 && TFLAG:41 == 3
\t\t\t; ▼発生条件: 主人側V・助手が対象に口奉仕。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃんっ……%LOCALS%の舌がくすぐったいのに、弟くんまで揺らすなよぉ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「まっ、待ってくれっ……声が出ちまうだろうが……！　少し落ち着かせてくれ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぅっ……どこへ意識を向ければいいんだ……！　お姉ちゃんには刺激が強すぎるぞ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%が優しく舐めてくれて、弟くんの熱まで溶けていくよぉ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……二人ともずるいぞ、こんなに気持ちよくされたら腰が抜ける……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……いい声が出てるって言わないでくれ、弟くんも%LOCALS%も……♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:40 == 2 && TFLAG:41 == 1
\t\t\t; ▼発生条件: 主人側A・助手側V。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ぐっ……きつくて息が止まりそうだ……！　弟くん、%LOCALS%、少し力を抜かせてくれ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……おまえたちの熱で頭が真っ白になる……！　急に動かないでくれよぉ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ひっ……逃げ場がないじゃないか……っ！　ゆっくり、ゆっくり頼む……！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%と弟くんにこんなに深く繋がれて、夢を見てるみたいだ……っ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……変な声が出ちまったじゃないか……二人とも見ないでくれよ……♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……もう余裕なんて残ってないぞ。優しく頼むからな、おまえたち……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:40 == 2 && TFLAG:41 == 3
\t\t\t; ▼発生条件: 主人側A・助手が対象に口奉仕。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くっ……そっちが苦しいのに、%LOCALS%まで優しく触れるから力が抜ける……っ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……弟くん、ちょっと待ってくれ！　返事をする余裕もないんだからな……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ひゃっ……変に力が入っちまう……。%LOCALS%、少し様子を見てくれよぉ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……%LOCALS%が丁寧にほぐしてくれるせいで、弟くんのも奥まで入ってくるよぉ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……気持ちよすぎて喋れないじゃないか……二人して好きにしやがって♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……頭がとろけそうだ。今のままゆっくり続けてくれ……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:40 == 3 && TFLAG:41 == 1
\t\t\t; ▼発生条件: 対象が主人に口奉仕・助手側V。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んむっ……！？　弟くん、急に動くな……っ、%LOCALS%まで待ってくれよぉ……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……口が塞がって息が……っ、はぁ、ちょっと止まってくれ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ちゅ……ひゃっ！　揺らされたら上手く舐められないだろうが……っ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ、ちゅぷ……♪　%LOCALS%に揺さぶられながら咥えるの、頭がクラクラするな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅっ……弟くんのまで熱いのに、体ごと突き上げられてたまらないよ……♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ぷはっ……ふぅ、息が乱れっぱなしだ……。二人とも容赦ないな☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:40 == 3 && TFLAG:41 == 2
\t\t\t; ▼発生条件: 対象が主人に口奉仕・助手側A。
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んぐっ……！？　きつくて口に力が入る……っ、弟くんも%LOCALS%も待って……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んむ……っ！　息が苦しいのに動くなよぉ……涙が出そうだ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ぷはっ……ちょっと休ませてくれ……二人を相手にするのは無茶だ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んんっ……ちゅ……っ、%LOCALS%に突かれるたび、喉まで震えてしまうよ……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅ……っ、締め付けが強くなってないか？　……弟くんの熱さで頭が回らないな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……ほら、まだちゃんと舐めてやるからな……二人とも楽しめよ☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSE
\t\t\tRETURN 0
\t\tENDIF
\t; ※【コマンド】TARGETがASSIを犯す（TARGETが挿入側）。
\t; ※【役割】ASSIは受け手。
\tCASE 65\t;助手を犯させる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ま、待て弟くん……ボクが%LOCALS%に挿れるのか！？　嫌じゃないか、平気か%LOCALS%？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「むぅ……おまえの中が熱くて、ボクの方がどうにかなりそうだぞ……。痛かったら言えよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「こんなこと弟くんの前でやるなんて緊張するな……。ペースは合わせるから安心しろ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、お姉ちゃんに全部預けろ%LOCALS%。痛ければすぐ緩めてやるからな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の中、とろけるみたいに温かくて離したくないな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、しっかり掴まってろよ%LOCALS%☆　無理のない速さで進めてやるさ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラ一人が主人と助手の二本の男根に交互・同時に奉仕する
\t; ※【キャラ奉仕】キャラ一人が二本を相手に奉仕（68ダブルフェラと混同注意）
\tCASE 66\t;Ｗフェラ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……二本いっぺんになんて無茶言うなよぉ！　%LOCALS%も弟くんも待てって……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……ぷはっ。顎が疲れるじゃないか……順番にゆっくり頼むぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……右も左も熱くて、口がいくつあっても足りないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、れろ……♪　弟くんのも%LOCALS%のも、お姉ちゃんがまとめて可愛がってやるぞ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぱっ……両方とも元気がいいな♪　取り合いしなくても順番に抜いてやるさ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……二人の匂いに酔いそうだ。ほら、もっと気持ちよくさせてやるからな♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラの男根を足で愛撫する
\t; ※【キャラ受け】助手に足でされる側（37足扱きと混同注意）
\tCASE 67\t;足コキする
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！　%LOCALS%、足で踏むみたいに擦るなよ……痛くないけど恥ずかしいだろ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ、待ってくれ……そんな目で見下ろされながらされると変な気分になる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くっ……足先なのに器用に動かしてきて、我慢できそうにないぞ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の柔らかな足裏で擦られるの、屈辱なのに気持ちいいな……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……おまえの足指に挟まれて、腰が勝手に跳ねるじゃないか%LOCALS%♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ククク、随分と手慣れた足さばきだな☆　もっと好きにいじめてみろよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラと助手の二人で主人の男根を同時に口で愛撫する
\t; ※【協力奉仕】助手とキャラの二人でマスターに奉仕（66Ｗフェラと混同注意）
\tCASE 68\t;ダブルフェラ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の舌とぶつかりそうで緊張するぞ……。弟くん、じっとしてろよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅっ……ふたりで一人のを舐めるなんて、なんだか妙に照れくさいな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……%LOCALS%、息が近すぎてボクまで顔が赤くなるじゃないか……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、れろ……♪　どうだ弟くん？　ボクと%LOCALS%の息の合った技は☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぱっ……先端はボク、根元は%LOCALS%に任せて、一気に蕩かしてやるからな♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……おまえがこんなに嬉しそうな顔をするなら、%LOCALS%と組む甲斐もあるさ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手とキャラが互いの秘所を同時に愛撫し合う
\t; ※【相互奉仕】お互いに愛撫し合う関係
\tCASE 69\t;シックスナイン
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……おまえが急に舐めるから、ボクの舌まで震えちまうだろうが%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひゃっ……こんな格好、どこにも逃げられないじゃないか……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちゅ……あぅっ、自分のを舐められながらだと集中できないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ちゅぱ……♪　負けずに%LOCALS%のことも気持ちよくしてやるからな……あぅっ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「はぁっ……おまえの熱い吐息が当たるたび、もっと舐めたくなってしまうよ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んんっ……どっちが先に音を上げるか勝負だな、%LOCALS%☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の女性器を手で広げて晒す
\t; ※自分の性器を開いて見せる側。晒す羞恥が軸
\tCASE 71\t;秘貝開帳
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ううっ……%LOCALS%までそんな近くで覗き込むなよぉ！　恥ずかしくて死にそうだ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「指先が震えて上手く開けないよ……。こんなの、早く見終わってくれ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんも%LOCALS%も、息を止めてじっと見るんじゃない……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク……お姉ちゃんの秘密の花園、%LOCALS%にもしっかり見せてやろう♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……視線を浴びるだけで、中からじんわり濡れてくるのが分かるだろう？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、見ているだけでいいのか%LOCALS%？　……触りたそうな顔をしているぞ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】制服など学生の格好で行為に及ぶ
\t; TEQUIP:60=1ならスクール水着着用後、0なら今回のコマンドで脱いだ後。
\tCASE 73\t;制服プレイ
\t\tIF TEQUIP:60
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ううっ……ぴっちり張り付いて体の線まで丸分かりじゃないか%LOCALS%……！　恥ずかしい……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「水が苦手なのにこんな格好をさせるなんて、とんだ嫌がらせだぞ弟くん……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「食い込みが気になって落ち着かないよ……。そんなにじろじろ見るなっ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふん、どうだ%LOCALS%？　泳げない堕天使も、この姿なら悪くないだろう♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「肌にぴったり吸い付く感触が、なんだか妙に気持ちを引き締めてくれるな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえがそんなに嬉しそうに見るなら、お姉ちゃんも着た甲斐があったというものさ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……やっと脱げて楽になったな。ぴっちりした生地はやっぱり窮屈だったぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「脱いだら脱いだで妙に開放感があるな……。%LOCALS%、ちゃんと片付けておけよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あー、汗で貼り付いて大変だった……。次はもっと着心地のいい服にしてくれ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】言葉で対象を辱め責める
\t; ※助手に言葉で責められる側
\tCASE 75\t;言葉責め
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うぅ……%LOCALS%、そんな冷たい口調で恥ずかしいことを言わないでくれよぉ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だ、黙れっ！　この堕天使をそんな言葉でからかうな……顔が熱いじゃないか！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんまで隣で聞いているのに、わざと声に出すなんて意地悪だぞ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……%LOCALS%にそんな風に囁かれると、体が勝手に反応してしまうじゃないか……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「おまえの言葉だけで、お腹の奥がじんじん疼いてくるんだ……もっと言ってくれよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……本当に悪い女だな、%LOCALS%は。……嫌いじゃないぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】双頭バイブで対象ともう一人を繋ぐ
\t; ※相互（双頭バイブの両端を分け合う）
\tCASE 76\t;双頭バイブ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……これじゃ%LOCALS%と繋がったまま動けないじゃないか……っ！　恥ずかしすぎる……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「おまえが揺れるたびボクの中まで響くんだよ……っ！　ちょっと待ってくれ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……こんな格好で向かい合うなんて、顔を見られないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%が締め付ける感覚まで伝わってくるみたいで、たまらないよ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……二人でひとつの熱を分け合ってるみたいだな……。もっと動こうぜ、%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……息を合わせて一緒に揺れよう。おまえとなら怖くないさ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラの胸から分泌される母乳を吸い飲む
\t; ※【キャラ受け】母乳を飲まれる側（分泌状態前提）
\tCASE 78\t;母乳飲み
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃんっ！？　ま、待て%LOCALS%、赤ちゃんみたいに吸い付くなよ……っ、恥ずかしい！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……飲む音まで立てるなよぉ……弟くんに笑われるだろうが……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……胸の先がじんじんして変な声が出そうだ……優しくしてくれ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%がそんなに夢中で吸ってくれると、お姉ちゃんも嬉しいよ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……ほら、まだたくさん出るから、おまえの好きなだけ飲んでいいぞ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……舌先でくすぐられると、奥からどんどん溢れてきて止まらないな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラの胸を手で搾って母乳を出す
\t; ※【キャラ受け】母乳を搾られる側（分泌状態前提）
\tCASE 79\t;乳搾り
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……%LOCALS%、牛みたいに搾らないでくれよぉ……！　みっともなくて死にそうだ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ……白い飛沫まで見えて恥ずかしすぎる……っ！　手を止めてくれ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……強く握られたら痛いってば……少し優しくしてくれよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の手つきが上手いせいで、気持ちいいまま溢れてくるな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……指の間からこぼれるのを見られるの、なんだかゾクゾクするぞ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……張っていたのが楽になってきた……。もっと丁寧に揉んでくれよ、%LOCALS%」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の喉奥まで男根を入れる
\t; ※【キャラ受け】口/喉を使われる側（イラマチオ）
\tCASE 80\t;イラマチオ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……げほっ……！　ま、待て%LOCALS%、喉の奥まで押すなっ……苦しい……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んむぅ……っ、息ができない……っ！　涙が出てくる、離してくれぇ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぐっ……ぷはっ……乱暴すぎるぞ……少しはボクのペースを待て……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……くぅっ……激しすぎるぞ、%LOCALS%……！　呼吸の間くらいは空けろよ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「むぅっ……ぷはっ、はぁ……っ、おまえの熱が喉まで叩きつけられて頭が痺れる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んんっ……無茶はするなよ、ボクも必死に受け止めてるんだからな……っ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象のGスポットを刺激する
\t; ※刺激される側
\tCASE 84\t;Ｇスポット刺激
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ！？　そこばかり指で押すな%LOCALS%……っ！　腰が勝手に跳ねるだろうが！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……変な水音まで響いて、どうにかなりそうだ……っ、ちょっと待って！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ、だめだ……そこを掻き上げられたら、すぐに限界が来ちまう……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の指先、ピンポイントで弱いところばかり突いてくるな……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……そこをトントン叩かれたら、頭の中が真っ白に溶けそうだ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……おまえになら、一番感じるところも全部委ねられるよ……%LOCALS%☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手の前で排尿する
\t; ※キャラが放尿する。見られる羞恥が軸
\tCASE 85\t;放尿
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「やだぁ……っ！　見ないでくれ%LOCALS%……こんな情けない音まで聞かれるなんて……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うそだろ……っ、顔が真っ赤で上げられないよ……弟くんも目を逸らしてくれぇ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くそっ……恥ずかしさで泣きそうだ……。早く終わってくれよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……見られていると思うと、かえって力が抜けて勢いよく出ちまう……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……%LOCALS%にこんな姿まで晒すなんて、もう隠し事は何もないな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ……熱くて気持ちいい気さえするのが恐ろしいぞ、%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象を強制的に排尿させる
\t; ※放尿させられる側
\tCASE 86\t;強制放尿
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「いやだっ、やめてくれ%LOCALS%……！　お腹を押したら勝手に出ちまう……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うわぁんっ……止められないよぉ……！　こんな辱め、ひどすぎるだろうが……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「見るなっ……頼むから見ないでくれ……っ！　お姉ちゃんの尊厳が……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……自分で止める間もなく出されて、頭が真っ白になる……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……恥ずかしすぎて体が震えるじゃないか、おまえは意地悪だな%LOCALS%……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ、はぁ……全部出し切らされて、もう力が入らないよ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手のアナルを愛撫する（対象の奉仕）
\t; ※【キャラ攻め】キャラが助手のアナルを愛撫する側
\tCASE 90\t;アナル愛撫させる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えっ、ボクが%LOCALS%の後ろを触るのか！？　……痛かったらすぐ言えよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「そ、そんなにびくっと反応されると、こっちまで緊張するだろうが……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「力を抜いてみろ、%LOCALS%。ゆっくり指先で撫でるだけにしておくからな」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、おまえのそこも随分と素直に緩んでくるな%LOCALS%♪　苦しくないか？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、指先で優しく円を描いてやろう……。びくびく震えて可愛いじゃないか☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「痛ければすぐ止めてやる。……安心してお姉ちゃんの指に任せろよ、%LOCALS%♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象にクスコを挿れて開く（対象はされる側）
\t; ※【キャラ受け】クスコを挿入される側。攻めの203と混同するな
\t; TEQUIP:61=1ならクスコ挿入中、0なら今回のコマンドで引き抜いた後。
\tCASE 110\t;クスコ
\t\tIF TEQUIP:61
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……！？　冷たくて硬いものが中を押し広げて……っ、恥ずかしすぎるよ%LOCALS%！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……そんな奥まで丸見えにされるなんて、絶対に無理だ……閉じてくれよぉ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んぐっ……力が抜けなくて突っ張る……。頼むから早く外してくれ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……奥まで広げられたまま視線を浴びて、変な熱が湧いてくるな%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……そんな真剣に中を覗き込まれると、恥ずかしいのにどきどきするぞ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……ほら、見たいだけ見たらちゃんと優しく扱ってくれよな……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……やっと閉じて抜けたか。硬い感触が消えてほっとしたぞ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……あんなに奥まで見られたかと思うと、今更ながら顔が熱くなるな%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「もうしばらく休ませてくれ……。変な緊張で肩まで凝ったよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】正常位で挿入しながらキスする
\t; ※挿入されながらキス（受け+相互）
\tCASE 120\t;キス正常位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……！？　繋がったまま口まで塞がれたら、息ができなくなるよぉ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……あっ、%LOCALS%、急に奥を突きながらキスされたら頭が回らない……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……おまえの唇も熱くて、逃げ場がない気分だ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ちゅ……♪　唇も体もひとつに溶け合うみたいで、最高だな%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……キスで吐息を分け合いながら突かれるの、たまらなく幸せだぞ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んむ……はぁっ、もっと深く口づけてくれ……。おまえに夢中になりそうだ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】後背位で挿入しながら振り向いてキスする
\t; ※挿入されながらキス（受け+相互）
\tCASE 121\t;キス後背位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……振り向かされてキスされたら、奥まで一気に入って息が詰まる……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んむっ……首が苦しいってば%LOCALS%……でも、おまえの顔が見えると少し安心するな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ……口を塞がれると恥ずかしい声まで全部飲み込まれそうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……こうして振り返って唇を重ねると、後ろの熱まで甘くなるな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……ああっ、唇を離すなよ。このまま激しく揺さぶってくれ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……おまえと目を合わせながら繋がれるのは、やっぱり特別だぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対面座位で挿入しながらキスする
\t; ※挿入されながらキス（受け+相互）
\tCASE 122\t;キス対面座位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……抱きしめられたまま唇を奪われて、もうどうしたらいいか分からないよぉ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……っ、体重が全部かかって深いのに、口まで塞がれたら声も出せない……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ……%LOCALS%の鼓動と息遣いが近すぎて、溶けてしまいそうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ちゅぷ……♪　このまま抱き合って揺れながら、ずっと口づけていようぜ%LOCALS%」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「はぁ……唇を離したくないくらい、おまえの熱に包まれて心地いいんだ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んんっ……首に腕を絡めて、もっと深く感じてやろうか☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】背面座位で挿入しながら振り向いてキスする
\t; ※挿入されながらキス（受け+相互）
\tCASE 123\t;キス背面座位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……顎をクイッと向けられてキスされるの、なんだか心臓に悪いぞ%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「むぅっ……後ろから支えられたまま口まで奪われたら、抵抗する力も残らんよぉ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちゅ……あっ、体勢がきついのに変な声が出そうだ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……後ろから抱きすくめられて、傾けた顔にキスされるのって甘いな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……唇を合わせたまま奥まで突き上げられて、力が抜けていく……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……ほら、おまえの腕の中にいるんだ。好きなだけ口づけていいぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】騎乗位で挿入しながらキスする
\t; ※挿入されながらキス（受け+相互）
\tCASE 124\t;キス騎乗位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……！？　身を乗り出したところを捕まえるなんて、%LOCALS%はずるいぞ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……あっ、キスに夢中になると腰を動かすリズムが狂うだろうが……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……おまえを見下ろしているはずなのに、唇を奪われたら主導権がなくなる……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ちゅ……♪　こうして口づけたまま腰を揺らしてやれば、おまえも逃げられまい%LOCALS%☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……唇を重ねながらだと、深いところまで気持ちよく擦れてくるな♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……ほら、舌を絡めながら一緒にイこうぜ、%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】向かい合って互いの局部を舐め合う
\t; ※相互（女性同士で舐め合う）
\tCASE 160\t;69クンニ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……ボクが舐めようとしてるのに、%LOCALS%まで同じことをしたら集中できん……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んむっ……あぅっ、吐息がかかってくすぐったいぞぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちゅ……やだ、声が漏れるたびおまえに全部聞かれて恥ずかしい……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ちゅ……♪　%LOCALS%の味も声も、お姉ちゃんに全部味わわせてくれ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの舌使いに負けそうなのが悔しいから、ボクも本気を出すぞ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……お互いに熱くなって止まらなくなるな……。ほら、もっと舐め合おうぜ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】挿入前にコンドームを装着する
\t; ※行為前の避妊の実務場面
\t; ※【選択】TFLAG:17=1はPLAYER、2はTARGET。TEQUIPの実行後状態で装着／解除を分岐。
\tCASE 181\t;コンドーム
\t\tIF TFLAG:17 == 1
\t\t\tIF TEQUIP:PLAYER:85
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ちゃんと準備するのは大事だな……。弟くんも気を配れるようになったか」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「ん……それだけ慎重にしてくれるなら、少しは安心できるな」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「%LOCALS%、手元をじっと見てるなよ……。なんだか妙に改まって照れるぞ」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ふふん、ちゃんと着けてくれたなら思い切り楽しめそうだな♪」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「準備万端だな弟くん☆　さあ、ボクと%LOCALS%を満足させてみろよ」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「これで後腐れなく甘えられるな……。ほら、いつでもいいぞ♪」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「えっ、外すのか……？　変な気は起こすなよ、弟くん」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「もう終わりにするならいいんだが……妙に落ち着かないな」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「ちゃんと外した後の始末もしておけよ。%LOCALS%の前でだらしなくするな」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「おっ、生で感じる気か？　……責任はちゃんと取ってもらうぞ♪」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「外した途端、なんだか急に生々しい空気になるな……。いいぞ、来い♪」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「ククク、直の温もりを味わいたくなったか？　お姉ちゃんも嫌いじゃないさ☆」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:17 == 2
\t\t\tIF TEQUIP:85
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「うわっ、ボクの方に着けるのか%LOCALS%！？　……きつくて変な感触だな」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「な、なんだか自分がそういうつもり満々みたいで恥ずかしいじゃないか……」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「ま、まあ安全のためなら仕方ないな。優しく頼むぞ、%LOCALS%」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ククク、ぴったり締め付けられて逆に昂ぶってくるな♪　ほら%LOCALS%、準備できたぞ☆」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「おまえの手で被せられると、それだけで気持ちよくなりそうだ……」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「よし、これで遠慮なくおまえの中へ突っ込めるな♪　覚悟しろよ%LOCALS%」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ふぅ……外れるとやっぱり開放感があるな。少し息をつかせてくれ」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「あー、蒸れて変な気分だった……。ちゃんと拭いてくれよ、%LOCALS%」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「これだけで一段落ついた気分だな。……次はどうするつもりだ？」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「おや、直で味わいたくなったのか%LOCALS%？　おまえが望むなら構わんぞ♪」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「抜いた瞬間の空気まで気持ちいいな……。さあ、次はどう攻めてやろうか☆」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「外した途端、また熱くなってくるな……。おまえのせいだぞ、%LOCALS%」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSE
\t\t\tRETURN 0
\t\tENDIF
\t; ※【コマンド】主人公の精液入りコンドームを対象に飲ませる
\t; ※キャラが飲む側（相手はプレイヤー）
\tCASE 182\t;コンドーム精飲(P)
\t\tSELECTCASE CFLAG:108
\t\tCASE 1
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……！　弟くんの熱いのが喉に落ちて……っ、こんなのまで飲ませるなんて酷いぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅっ……ふぅ、おまえの匂いが口いっぱいに残って落ち着かないじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んん……%LOCALS%に見られながら弟くんのを飲み干すなんて、背徳感でくらくらするな」
\t\t\tENDIF
\t\tCASE 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐ……%LOCALS%のをこんな形で口に含むなんて、味が濃くて驚いたぞ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぷ……おまえの熱まで飲み込んだみたいで、なんだか体中が熱いな%LOCALS%……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……しっかり飲み干してやったぞ。%LOCALS%、そんな照れた顔をするなよ♪」
\t\t\tENDIF
\t\tCASE 3
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「じ、自分のを飲めだなんてどういう了見だ……！？　変な味で頭がどうにかなりそうだ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……自分の熱を喉に流し込むの、恥ずかしすぎて消えたいよぉ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……%LOCALS%も弟くんも笑うな！　こんなこと二度とさせるなよ！」
\t\t\tENDIF
\t\tCASEELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……濃い匂いが鼻に抜けて、息をするのも恥ずかしいじゃないか……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅっ……全部飲み干したぞ。変な気分になってくるな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……こんなものまで味わうことになるなんてな」
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】助手の精液入りコンドームを対象に飲ませる
\t; ※キャラが飲む側（相手は助手）
\tCASE 183\t;コンドーム精飲(A)
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……！？　%LOCALS%の匂いが口の中に広がって……っ、飲み込むのがやっとだよぉ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ……まだ温かくて、喉を通る感触が気持ち悪いのに心臓が鳴る……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……こんなことまでさせるなんて、弟くんも%LOCALS%も容赦ないな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、ごくん……♪　%LOCALS%の一番濃いところ、一滴も残さず頂いてやったぞ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぷ……おまえの精まで体に取り込んだ気がして、悪くない気分だな♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……どうだ%LOCALS%、満足したか？　まだ出せるなら直接でもいいぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に排卵誘発剤を飲ませる
\t; ※薬を飲む/飲まされる場面
\t; ※【選択】TFLAG:17でMASTER／ASSI／TARGETの服用者を選ぶ。
\tCASE 186\t;排卵誘発剤
\t\tIF TFLAG:17 == MASTER
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちょっと待て弟くん、それをおまえが飲むのか……！？　本気で何を考えているんだ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うそだろ……そんな覚悟を決められたら、ボクも落ち着かなくなるじゃないか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「%LOCALS%、こいつ本当に飲んじまったぞ……。冗談では済まなくなるな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、おまえがそこまで本気を見せるなら、お姉ちゃんも応えてやるしかないな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「逃げ道なんかもうないぞ、弟くん☆　その覚悟、しっかり受け取ってやるさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「へぇ……そういうつもりで飲んだのか。なら期待に応えてやろうじゃないか♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:17 == ASSI
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おい%LOCALS%、本気でそれを飲む気か！？　……止めはしないが、無茶はするなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「見てるだけのボクまで緊張してきたぞ……。おまえ、本当にいいのか？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「弟くんも%LOCALS%も、少しは先のことを考えて動けよな……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっ、%LOCALS%も覚悟を決めた顔だな♪　ならお姉ちゃんが責任を持って可愛がってやるぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「随分と大胆な決断だな、%LOCALS%。……おまえの気持ち、ちゃんと受け止めるさ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ククク、そこまで望むなら手加減はなしだぞ。覚悟していろよ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:17 == TARGET
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んぐっ……こんな危ないものまで飲まされるなんて……お腹が熱くなって怖いよぉ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……変な期待をされたら、断るのも怖くなるじゃないか……%LOCALS%……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぅ……体の奥がじんじんして落ち着かないよ。本当にどうするつもりなんだ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ……飲み干したぞ。おまえたちの想いが宿るなら、それも悪くない運命かもな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ククク、お腹の奥から熱くなってきたぞ☆　ちゃんと受け止める準備はできているさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「もう引き返せないな。……覚悟は決めたから、あとは頼んだぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSE
\t\t\tRETURN 0
\t\tENDIF
\t; ※【コマンド】対象に緊急避妊薬を飲ませる
\t; ※薬を飲む/飲まされる場面
\t; ※【選択】TFLAG:17で使用対象を選ぶ。TARGETの場合は薬を提示・準備するだけで服用しない。
\tCASE 187\t;緊急避妊薬
\t\tIF TFLAG:17 == MASTER
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「自分で飲むのか弟くん？　……まあ、後になって慌てるよりは堅実だな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「体を壊さない範囲にしておけよ。少し気遣えるところはあるんだな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「%LOCALS%の前でまで律儀な奴だ……。ま、安心はできたさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほほう、ちゃんと後の始末まで抜かりないじゃないか♪　少し見直したぞ弟くん」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「よし、それなら%LOCALS%と二人で遠慮なくおまえを可愛がれそうだな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お姉ちゃんへの配慮というわけか？　……悪くない心がけだぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:17 == ASSI
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「大丈夫か、%LOCALS%……？　水も用意してあるから、ゆっくり飲めよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「無理をさせてないならいいんだが……。気分が悪くなったらすぐ言えよな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ちゃんとした備えがあるなら安心だな。無理はしないでくれ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「よし、これで心置きなく楽しめるな%LOCALS%♪　体調に変わりはないか？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「抜かりないな、%LOCALS%。……じゃあ遠慮なく続きといこうか☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえも用心深いな♪　まあ、その方がボクも安心して甘えられるさ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSEIF TFLAG:17 == TARGET
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ……わざわざボクの目の前に並べて見せるなよ。そんな覚悟がいるほど無茶する気か？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「備えをしてくれるのは分かるが、まだ飲むわけでもないのに意識しちまうだろうが……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「いざという時の保険か……。あまり頼らずに済めばいいんだがな、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、そこまで用意周到に構えられたら、余計に期待しちまうじゃないか♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「手元に置いておくだけとは、焦らし上手だな☆　%LOCALS%もそう思うだろう？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほほう、いつでも使えるように備えたというわけか。……お姉ちゃんへの配慮、受け取ったぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\t\tRETURN 1
\t\tELSE
\t\t\tRETURN 0
\t\tENDIF
\t; ※【コマンド】対象と助手が互いに挿入し合う
\t; ※相互（ふたなり同士が挿入し合う）
\tCASE 188\t;相互挿入
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……ボクも入れて、おまえのも受け止めるなんて……っ、頭が混乱するよ%LOCALS%！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ、待ってくれ……お互いに動いたらすぐ限界が来ちまうだろうが……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……熱がぶつかり合って、呼吸すらまともにできないぞ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……互いの中を同時に確かめ合えるなんて、夢中になりそうだ%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……締め付け合ったら最後、もう離れられなくなるぞ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……リズムを合わせて一緒に揺れよう、%LOCALS%！　気持ちよすぎる……♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】向かい合って互いの男根をくわえ合う
\t; ※相互（ふたなり同士が咥え合う）
\tCASE 189\t;69フェラ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……%LOCALS%の舌が絡むせいで、ボクまで口が緩みそうじゃないか……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……ひゃっ！　急に奥まで咥えられたら、おまえのを舐められないだろうが……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……お互いに息が荒くなって、恥ずかしすぎるぞぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、れろ……♪　%LOCALS%に負けるわけにはいかないからな、もっと奥まで咥えてやる☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぱっ……ああっ、おまえの口の中が熱すぎて腰が勝手に跳ねる……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……どっちが先に参るか、このまま最後まで勝負だぞ%LOCALS%♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象に優しく接して愛撫する
\t; ※助手に優しくされる側。甘やかされる安堵が軸
\tCASE 190\t;優しくする
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「……ん。%LOCALS%がそんなに優しくしてくれると、強がっているのが馬鹿らしくなるな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「な、なんだよ急に甘やかして……照れるだろうが。……でも、少しだけ落ち着くな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「えへ……手つきが優しくて、眠くなってしまいそうだよ%LOCALS%……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ん……%LOCALS%の隣はやっぱり安心するな♪　もう少しだけこうして甘えてもいいか？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふっ、お姉ちゃんをこんなに骨抜きにしてどうするつもりだ、%LOCALS%☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「おまえの温もりがあると、張り詰めていたものが全部ほどけていくよ……♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を手で愛撫する
\t; ※【キャラ奉仕】
\tCASE 191\t;手淫する
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「こ、こうやって手で上下に動かせばいいのか？　……%LOCALS%、熱いし脈打ってるな」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「強すぎたらすぐ言えよ？　……だんだんおまえの好きな動きが分かってきたぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「じっと手元を見つめられると緊張するじゃないか……弟くんまで見るなよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、お姉ちゃんの指使いにすっかり夢中だな%LOCALS%♪　ほら、ここが弱いんだろう？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「手のひらの中でどんどん硬くなっていくのが楽しいぞ☆　我慢せず任せていいからな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「速くしてやろうか？　……おまえが気持ち良さそうに揺れる顔、嫌いじゃないぜ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を胸で愛撫する
\t; ※【キャラ奉仕】
\tCASE 192\t;パイズリする
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「むぅ……胸で挟むのって意外と体勢がきついな……%LOCALS%、変な動きをするなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あんまり大きくなくて悪いな……。でも一生懸命包んでやるから我慢しろ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ、胸の先まで擦れてボクまで変な気分になってくるじゃないか……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、どうだ%LOCALS%？　ボクの胸に包まれて、もう蕩けそうな顔をしてるぞ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……先っぽに唾液を垂らしてやると、すべりが良くなって気持ちいいだろう☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「お姉ちゃんのぬくもりで全部受け止めてやるから、好きなだけ揺れていいぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】TARGETがASSIに正常位で挿入する。
\t; ※【役割】TARGETが挿入側。ASSIは受け手。
\tCASE 193\t;正常位させる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えっ、ボクが%LOCALS%の上になるのか……！？　苦しくないか、大丈夫か？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……おまえの中がこんなに熱いなんて……。無理してたらすぐ止めろよな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「正面から顔を見ながら動かすのは、する側でも恥ずかしいものだな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の顔を見つめながら奥まで届かせるの、愛おしくてたまらないな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「無理はないか、%LOCALS%？　おまえの呼吸に合わせてゆっくり進めてやるから安心しろ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んんっ……締め付けが強くて離れられそうにないぞ……。おまえも気持ちいいなら頷いてくれ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】TARGETがASSIに後背位で挿入する。
\t; ※【役割】TARGETが挿入側。ASSIは受け手。
\tCASE 194\t;後背位させる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「後ろから挿れると深く入りそうだな……。%LOCALS%、痛かったらすぐ合図しろよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……腰がびくびく震えてるぞ。平気か、もう少しゆっくりにしようか」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「なんだかボクの方が獣になったみたいで、妙に照れてしまうな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、お姉ちゃんがしっかり腰を支えてやるからな%LOCALS%♪　辛ければすぐ言えよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの奥がぎゅっと吸い付いてきて、腰が止まらなくなりそうだ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「そのまま力を抜いてろ、%LOCALS%。いい声が出るまで優しく突いてやるからな♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】ASSIがTARGETのペニス（ふたなり／ペニバン）に上から騎乗する。
\t; ※【役割】TARGETが挿入側。ASSIは上から乗る受け手。
\tCASE 195\t;騎乗位する
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、%LOCALS%が自分から跨いでくるのか……！？　無理はするなよ、重みで深くなるぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……上から締め付けられて、ボクのほうが先に参りそうだ……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「苦しくなったらすぐ体を起こせ。おまえのペースで動いていいからな」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ほほう、今日は%LOCALS%が主導を握る気か♪　好きなだけ腰を使っていいぞ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえが上で揺れる姿、眩しくて目が離せないな……%LOCALS%♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「辛くなったらすぐ合図しろよ？　それまではおまえの思うままに味わわせてやるさ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がペニバンを装着して対象に挿入する（対象はされる側）
\t; ※【キャラ受け】助手がペニバンでキャラに挿入する側
\tCASE 196\t;ペニバン挿入
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！？　硬い感触が一気に入ってきて……っ、%LOCALS%、ゆっくり動かしてくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……女の子にこんなもので貫かれるなんて、頭が真っ白になるよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んぐっ……容赦なく奥まで届くんだな……。息が乱れてきついぞ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の腰遣いが上手くて、本物みたいに奥まで痺れるよ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……おまえに抱かれながら突かれると、体の芯まで熱くなるな……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もっと深く突き上げてくれ、%LOCALS%♪　お姉ちゃんは壊れてもいいぞ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が一緒に入浴して寛ぐ
\t; ※助手との恋人ごっこ（入浴）。相互・甘い空気
\t; ※【分岐】TFLAG:17=0は水かけ、1は体洗い、2は湯船、3は石鹸まみれで抱きつく。選択された行為の後反応を書く。
\tCASE 197\t;お風呂を楽しむ
\t\tSELECTCASE TFLAG:17
\t\tCASE 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……！？　こら%LOCALS%、お湯をかけるなよ！　ボクは水しぶきが苦手なんだぞ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「わっ、顔にかかるだろうが！　……おまえが笑うなら少しは許してやるけどさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ちょっと待て、やり返すのは……あーもう、びしょびしょじゃないか！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふん、お姉ちゃんに水を掛けようとはいい度胸だな%LOCALS%♪　お返ししてやるぞ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「きゃっ……冷たくないお湯だからって調子に乗るなよ♪　はしゃぎすぎるのも楽しいな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「えへへ、こうして%LOCALS%と掛け合いっこしてるの、なんだか子供に戻ったみたいだな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……背中を流してくれるのは嬉しいけど、手が変なところへ伸びてないか%LOCALS%？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くすぐったいってば……。お礼にボクも洗ってやろうか？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んっ……泡の感触が柔らかくて、なんだか緊張がほぐれるな……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の洗い方、優しくてすごく気持ちいいな♪　次はボクが洗ってやる番だぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、じっとしてろよ%LOCALS%。肩から胸まで、泡で綺麗にしてやるからな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁ……こうして世話を焼き合うの、なんだか本当の恋人みたいで照れるな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 2
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ん……深いところまで浸かるのは少し怖いが、%LOCALS%が隣なら落ち着くな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「はぁ、あったかい……のぼせる前には上がろうぜ、な？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「肩まで浸かると息まで緩むな……。弟くんもこういう時間があればいいのに」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふぅ……%LOCALS%と並んでお湯に浸かっていると、嫌なことも全部溶けてなくなるな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの肩にちょっとだけもたれてもいいか？　……あったかくて眠くなりそうだ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「のぼせたらお姉ちゃんがお姫様抱っこで運んでやるさ♪　……たぶん、な」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 3
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うわっ、泡だらけで抱きついてくるなよ%LOCALS%！　滑って転んだらどうするんだ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ひゃっ……つるつる滑って胸が当たってるぞぉ……！　恥ずかしいだろ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ま、待てってば！　ほっぺたにまで泡がついたじゃないか！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あはは♪　泡だらけですべすべだな%LOCALS%！　ほら、お姉ちゃんがぎゅっとしてやるぞ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んっ……滑る肌に吸い付かれて、なんだか溶け合いそうな気分だ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「いい匂いがするな、%LOCALS%。このまま流し落とすのが惜しいくらいだぜ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふぅ、お風呂は苦手だが%LOCALS%と一緒なら悪くないな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「湯冷めしないうちに体を拭かないとな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、のぼせないうちに上がるぞ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「%LOCALS%とのバスタイム、最高に癒やされたぞ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「また二人でこうしてのんびり温まろうな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、タオルを取ってやるからしっかり拭けよ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が屋外で過ごす
\t; ※助手との恋人ごっこ（外出）。相互・甘い空気
\tCASE 198\t;お外を楽しむ
\t\tSELECTCASE TFLAG:17
\t\tCASE 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「外でこうしているだけで誰かに見られそうで落ち着かないな、%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「風は気持ちいいけど、あまり人目のある方へ行くのはやめようぜ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえが楽しそうにしてると、少しは緊張もほぐれる気がするよ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「青空の下で%LOCALS%とこうして過ごせるのは、爽快で悪くないな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、もう少しだけ寄り道していこうぜ。お姉ちゃんが案内してやる☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえと歩く外の世界は、いつもよりずっと輝いて見えるぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちょ、手をつなぐのか%LOCALS%？　……なんだか照れるからあまり振り回すなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの手、あったかいな……。もう少しだけならこのままでもいいぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「知り合いに見られたらどう言い訳するつもりだ……っ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「指を絡めて歩こうぜ、%LOCALS%♪　恋人みたいで胸が弾むだろう☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの歩幅に合わせるのも心地いいな。ずっとこうしていたいくらいだよ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「どこへ行きたいか言ってみろ。今日はボクがおまえの願いを叶えてやるさ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 2
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「木陰に入ると落ち着くな。……おい%LOCALS%、急に寄りかかってくるなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「外での空気を吸うと頭がすっきりするな。……悪くない時間だ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「なんだか少し眠くなってきた……。そろそろ戻らないか？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「こうして%LOCALS%と並んで日向ぼっこするのも、悪魔的に贅沢な時間だな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、お姉ちゃんの肩が空いているぞ。好きなだけもたれていいからな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえと過ごすこのひととき、忘れたくないなって思うよ……%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「外に出ると開放感はあるけど、やっぱりソワソワするな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「%LOCALS%と歩いていると、ちょっとした冒険みたいだな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「そろそろ人目の少ないところへ戻らないか？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、おまえと出かけるならどんな道だってロックン・ロールだぜ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「楽しいな%LOCALS%☆　次はもう少し遠くまで二人で行ってみようか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「外で味わう甘い空気も、おまえが隣にいるから格別なんだよな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象が花嫁衣装などで過ごす
\t; ※助手との新婚ごっこ。相互・甘い空気
\t; ※【分岐】TFLAG:17で抱き上げ／エプロン紐／抱擁／名前呼び／新妻姿を見る。新妻姿は4のみ。
\tCASE 199\t;お嫁さんで楽しむ
\t\tSELECTCASE TFLAG:17
\t\tCASE 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ！？　急に抱き上げるなよ%LOCALS%！　落とされたらどうするんだ……っ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「お姉ちゃんをお姫様扱いするとはいい度胸だな……。恥ずかしいから降ろせ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「わっ、体が軽々浮いてびっくりしたぞ……。おまえ、意外と力があるんだな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「きゃっ♪　%LOCALS%にこんな風に持ち上げられるなんて、悪くない気分だな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「しっかり掴まっていろって？　……ふん、おまえを信じて身を預けてやるさ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「えへへ、なんだか本当に花嫁になったみたいで胸がいっぱいだぞ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「背中の紐を結んでくれるのか？　……くすぐったいから妙なところへ触れるなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「自分で結べるのに……。ま、おまえがやりたいなら任せてやるさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「%LOCALS%、手つきが丁寧すぎてなんだか本物みたいで照れるじゃないか」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふっ、おまえに後ろから紐を結んでもらうの、憧れみたいで嬉しいな%LOCALS%♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほどく時も%LOCALS%の手でやってくれよ？　……その方が楽しみが増えるだろう☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、綺麗に結べたらぎゅってしていいぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 2
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うわっ、いきなり抱きついてくるなよ……心音が聞こえて恥ずかしいだろ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ん……おまえの腕の中、すごく温かいな。少しだけならこのままでもいいぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「こんなおままごとみたいなこと、なんでボクが本気で照れてるんだか……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ん……こうして%LOCALS%に抱きしめられてると、ずっとこの時間が続けばいいと思うよ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「お姉ちゃんも思い切り抱き返しちゃうぞ☆　……ほら、温かくて幸せだろう？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「大好きだぞ、%LOCALS%……。こんなふうに寄り添える関係、素敵だな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 3
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「なっ……急にそんな優しい声で名前を呼ぶなよ、%LOCALS%！　調子が狂うだろうが」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「……あんまり甘く呼ばれると、お姉ちゃんも照れて言葉が出なくなるんだぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、ボクも%LOCALS%の名を呼んでやるからそれで勘弁してくれ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふっ、もう一回呼んでくれよ%LOCALS%♪　ボクもおまえの名を何度でも呼んでやるさ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの声で呼ばれるたび、胸の奥がくすぐったくて幸せになるな……♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「……%LOCALS%。名前を呼び合うだけで、どうしてこんなに甘いんだろうな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 4
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「そ、そんなまじまじとこの姿を見るなよ%LOCALS%……！　似合わないのは分かってるんだ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅ……おまえがそんな優しい顔で見つめるから、余計に照れるじゃないか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほ、褒めても何も出ないぞ……。でも似合ってるなら少しは嬉しいかも」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、どうだ%LOCALS%？　世界一カッコ可愛くて素敵なお嫁さんだろう☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえに見てもらうためなら、こんな可憐な姿だって惜しみなく披露してやるさ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「えへへ、そんなにうっとり眺めるなよ♪　次は%LOCALS%にも着てもらおうかな」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「こういうごっこ遊びも、おまえ相手だと妙に本気になりそうで困るな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「恥ずかしいからあまりじろじろ見るなよ、%LOCALS%」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ま、おまえが楽しそうなら少しは付き合ってやるさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふん、%LOCALS%の専属花嫁ってのも悪くない響きだな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「いつまでもこんな甘い時間を過ごしていられたらいいのにな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、こっちへ来てお姉ちゃんの隣に並べよ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が互いの胸を揉み合う
\t; ※相互（乳同士を擦り合わせる）
\tCASE 200\t;乳の揉み合い
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、おまえのが柔らかすぎてこっちまで照れるな%LOCALS%……！　比べるなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……互いに揉み合うって、変な感覚でくすぐったいぞ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんに見られながらこんなことして、恥ずかしいったらありゃしない……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%のも柔らかくて気持ちいいな♪　ボクのも負けないくらい甘やかしてくれ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……呼吸を合わせて揉み合うと、胸の奥までじわっと熱くなるね♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、お姉ちゃんがたっぷり可愛がってやるぞ、%LOCALS%♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手の指を舐めしゃぶる（対象の奉仕）
\t; ※【キャラ奉仕】キャラが助手の指を舐めしゃぶる側
\tCASE 201\t;指フェラ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……%LOCALS%、急に指を奥まで入れないでくれよ……。くすぐったいな」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……んっ。なんだか妙に艶っぽい気分になって恥ずかしいぞ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……舐めればいいのか？　こんなことしてて変に見えないか」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、れろ……♪　%LOCALS%の細い指先、舐めているとぞくぞくするな☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぱっ……ほら、指先まで綺麗に舐め取ってやるぞ。悪くない気分だろう♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……おまえの指が熱いせいで、ボクの口まで欲しくなってきそうだな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手の乳首同士を擦り合わせる
\t; ※相互（乳首同士を合わせる）
\tCASE 202\t;乳首合わせ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ！？　先端同士がちょんって当たって……っ、電気でも走ったみたいだ%LOCALS%！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……こんなに近くで胸をくっつけるなんて恥ずかしすぎるよぉ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……少し動くだけでびりびりするから、急がないでくれ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……硬くなった先同士が擦れて、息が揃ってしまうな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……おまえの震えまで直接胸に伝わってきて、たまらないよ……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もっとぎゅっと押し付けて擦り合わせようぜ、%LOCALS%☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】膣鏡（クスコ）で相手の膣を開く。
\t; ※【主導権分岐】TFLAG:45=0はASSIがTARGETに使用、1はTARGETがASSIに使用。
\tCASE 203\t;クスコされる
\t\tIF TFLAG:45 == 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひっ……冷たくて硬いものを差し込まれるの、怖くて力が入るよ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……中まで全部見られるなんて恥ずかしすぎる……っ！　早く外してくれ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んぐっ……大きく広げないでくれよぉ……息が苦しくなる……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……こんな道具で押し広げられてまで見られるなんて、変に熱いよ%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……おまえがじっくり覗き込むたび、中がきゅっと締まってしまうな……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……お姉ちゃんの秘奥を晒したんだ、ちゃんと優しくしろよ%LOCALS%」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSEIF TFLAG:45 == 1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ぼ、ボクが%LOCALS%に使うのか……！？　痛かったら絶対すぐに止めろよ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「冷たいから驚くなよ、%LOCALS%。……無理そうなら開かずにすぐ抜くからな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うわ、こっちがする側でも緊張で手が震えるぞ……平気か？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「力を抜けよ、%LOCALS%。痛くないようにゆっくり開いてやるからな……どうだ？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほほう、こんなに可愛く震えていたのか♪　……辛ければすぐ緩めてやるぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「真っ赤になって可愛いじゃないか%LOCALS%☆　ちゃんと見えてるぞ、頑張ったな」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tRETURN 0
\t\tENDIF
\t; ※【コマンド】ASSIがTARGETに命じ、ASSIのアナルに挿入させる。
\t; ※【役割】TARGETが挿入側。ASSIは受け手。
\tCASE 204\t;アナルに入れさせる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ちょ、%LOCALS%、そっちに入れるのか！？　……痛いなら絶対に我慢するなよ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「きつくてボクまで緊張するぞ……。呼吸に合わせてゆっくりしか動かないからな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「むぅ……おまえが望んでも、無理をさせるわけにはいかないんだぞ、%LOCALS%」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……%LOCALS%の後ろ、こんなにきつく締め付けてくるのか……。痛ければすぐ合図しろよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、力を抜いて息を吐け。お姉ちゃんが少しずつ慣らしてやるから安心しろ、%LOCALS%♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ああっ……おまえが切なそうに震える顔を見ていると、余計に大事にしてやりたくなるな♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】ASSI（調教者）が自慰をし、TARGETに見せつける。
\t; ※【観察者】TARGETは自慰を見せられる側。
\tCASE 205\t;自慰見せつけ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、目の前で何を見せてくれるんだ%LOCALS%……！　どこを見ればいいか分からん！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「お、おまえの指の動きと吐息が近すぎて、ボクまで顔が真っ赤になるだろうが……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「そんな恥ずかしそうなのに止めないなんて……目、逸らせなくなるじゃないか……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、随分と見事な見せつけ方だな%LOCALS%♪　見ているボクまで疼いてきそうだ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、遠慮なくもっと乱れてみせろよ？　……我慢できなくなったら手伝ってやるさ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「おまえが自分で気持ちよくなるところ、すごく綺麗で目が離せないぞ%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】挿入しながら対象のGスポットを責める
\t; ※挿入されながら責められる側
\tCASE 255\t;挿入Ｇスポ責め
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ！？　そこを擦りながら突くのは反則だ%LOCALS%……っ！　腰が砕ける！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だめだ、奥の弱い場所ばかり抉られて……っ、意識が飛びそうだ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ、待ってくれっ……そこばかり狙われたら変になるよぉ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……まさにそこを押し上げられて、体の芯から痺れるよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……上手いな、おまえ……♪　ボクが一番弱いところばかり責めやがって……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……止まらないでくれ、もっとそこを擦り上げて……っ！」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】挿入しながら対象の子宮口を責める
\t; ※挿入されながら責められる側
\tCASE 256\t;挿入子宮口責め
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひぎゃっ……！？　一番奥に突き当たって……っ、息が止まるよ%LOCALS%！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だめだっ、そこまで深く押されたらお腹の奥が痺れて壊れる……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぐっ……苦しいのに頭が真っ白になって動けない……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……一番深い扉までノックされて、全身が震えるよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……奥でこつこつ叩かれるたび、意識が飛びそうに気持ちいい……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……おまえになら一番奥まで預けてもいいぞ……そのまま貫いてくれ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の陰毛を剃る
\t; ※剃られる側
\tCASE 257\t;剃毛プレイ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……！？　冷たい刃が当たって怖いぞ%LOCALS%！　絶対に動くなと言われても震えるよぉ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……つるつるにされたら隠すものがなくなって、恥ずかしすぎるじゃないか……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんに見られるのも嫌だし、おまえにそこまでされるのも落ち着かないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……丁寧に剃り上げられて、風が当たるだけで敏感になりそうだな%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ククク、これじゃ全部丸見えだな♪　綺麗にした分だけ、あとで可愛がってくれよ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ひんやりして気持ちいいけど……やっぱりつるつるは少しそわそわするな♪」
\t\t\tENDIF
\t\tENDIF
"""

    updated = text[:s_idx] + new_block + text[e_idx:]
    write_cp932_crlf(TARGET, updated)
    print("Batch 3b (ASSI_COM CASE 60..257) completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
