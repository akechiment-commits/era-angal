# -*- coding: utf-8 -*-
"""Fill @KOJO_ASSI_COM_K62 Batch 3a (header + CASE 0..59) in CHAR_62_黒森すず_新設.ERB."""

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

    start_marker = "@KOJO_ASSI_COM_K62\n"
    end_marker = "\t; ※【コマンド】対象から助手にキスさせる（対象が能動）\n"
    s_idx = text.index(start_marker)
    e_idx = text.index(end_marker, s_idx)

    new_block = """@KOJO_ASSI_COM_K62
CALL AITE_YOBI, 62, ASSI
LOCALS '= @"%RESULTS%"
; ※台詞はコマンド名の反復・説明ではなく、その瞬間の反応だけを書くこと（【共通の作法】参照）。
SELECTCASE SELECTCOM
\t; ※【コマンド】助手が対象の体を手で愛撫する
\t; ※助手に触られる側
\tCASE 0\t;愛撫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……ちょっと待て%LOCALS%、手つきがくすぐったいぞ……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「な、なんだよ弟くんまでじっと見て……%LOCALS%、もう少しゆっくりにしてくれ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ううっ……女の子に撫でられるのはまだ慣れないんだ……笑うなよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の指、柔らかくて気持がいいな……もっと続けてもいいぞ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ククク、上手いな%LOCALS%……お姉ちゃんの体が勝手に緩んでしまうじゃないか」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ……そこ、いいところだ……。弟くんも見てないで羨ましがるといい♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の女性器を舐める（対象は舐められる側）
\t; ※舐められる側（助手が舐める）
\tCASE 1\t;クンニ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあっ！？　ま、待て%LOCALS%、そこを直接舐めるな……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……弟くんが見てる前で、そんな音まで立てるなよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……だめだ、腰が浮く……！　%LOCALS%、少し落ち着かせてくれ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の舌、あったかくて……っ、息が止まりそうだ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……そこばかり責めるなよ%LOCALS%、頭が痺れてくるだろうが……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……上手すぎるぞ、おまえ……。もう声なんか隠せないじゃないか」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象のアナルを指で愛撫する
\t; ※アナルを触られる側
\tCASE 2\t;アナル愛撫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……！？　どこに触れてるんだ%LOCALS%、そこは駄目だ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてくれぇ……！　恥ずかしくて消えてしまいそうだ、見ないでくれ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くっ……力が抜けそうにないぞ……。お願いだから乱暴にするなよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……%LOCALS%の細い指だから、変に奥まで響くんだな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……嘘だろ、そこを弄られて熱くなるなんて……くそっ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……力を抜けばいいのか？　%LOCALS%、様子を見ながらにしてくれ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手の前で自慰する（見られる羞恥の場面）
\t; ※助手の前で自慰する。見られる羞恥が軸
\tCASE 3\t;自慰
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うぅ……%LOCALS%までそんな近くで見るなよぉ！　指が震えて動かないじゃないか……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「見ないでくれ……！　弟くんだけでも恥ずかしいのに、おまえの視線まで突き刺さる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……こんな格好、晒したくないのに……っ、早く終わってくれ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク……%LOCALS%がそんなに熱心に見つめるから、余計に昂ぶってしまうな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……見られていると思うと、指の動きまで速くなるんだ……んっ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「どうだ、弟くんも%LOCALS%も目を逸らせないだろう？　……ほら、もっと見ろよ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がふたなりキャラの男根を口で愛撫する
\t; ※【キャラ受け】助手にフェラされる側（通常フェラ31・逆フェラ38と混同注意）
\tCASE 4\t;フェラする
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！？　ま、待て%LOCALS%、急に口に含むなよ……びっくりするだろうが！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ……そんな熱心にしなくていいんだ……っ、頭が真っ白になる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ、だめだ……弟くんの前でそんな声を漏らすわけには……んっ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……%LOCALS%の口の中、熱くてとろけそうだ……そのまま続けてくれ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……舌使いがずるいぞおまえ……。もう腰が勝手に跳ねるじゃないか」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……無理に奥まで咥えなくていいからな？　苦しかったら言えよ、%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の胸を揉む
\t; ※胸を揉まれる側
\tCASE 5\t;胸愛撫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ……%LOCALS%、あまり強く掴むなよ……っ、恥ずかしいだろうが」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「な、何だよ……おまえに比べられるみたいで落ち着かないじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ひゃんっ！　先端まで指先で転がすなよぉ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の手のひら、優しくて気持ちいいな……。もっと甘えてもいいか？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふふっ、随分と丁寧に揉むじゃないか♪　胸の奥までじんわり熱くなるよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ……そこ、尖ってきたのが分かるだろう？　%LOCALS%のせいだぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手と対象がキスする
\t; ※助手とのキス（相互）
\tCASE 6\t;キスする
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……！？　ぷはっ、ちょっと待て%LOCALS%、唇が柔らかすぎて照れるじゃないか……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ……弟くんが見てるのに、息が混ざって頭がくらくらするよ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ん……顔が近いと眼帯の中まで見透かされそうで落ち着かないんだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……ちゅ……♪　%LOCALS%の唇、甘い匂いがするな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「はぁ……もっと深く合わせてみようか、%LOCALS%？　ほら、目を閉じろよ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んむ……っ。離したくなくなるくらい、心地いいんだな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】何もしない。TARGETとASSIは行為をせず、待機する。
\t; ※【助手反応】待機中にターンが進む。
\tCASE 7\t;何もしない
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「……ふぅ。少し息が整ったな。%LOCALS%も休んでおくといい」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「なんだよ、二人して様子見か？　……静かだと逆にそわそわするな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くん、黙ってこっちを見つめるなよ……。気まずくなるだろうが」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、束の間の休息だな%LOCALS%。……ほら、ちょっと手を繋いでもいいぞ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「焦らされるのも悪くないが……%LOCALS%はもう次のことを考えている顔だな？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふぅ、一息ついたら次はボクから仕掛けてやるさ♪　覚悟しておけよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の膣に指を挿れる
\t; ※指を入れられる側
\tCASE 8\t;指挿入れ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！　%LOCALS%、いきなり中まで届いて……っ、息が詰まる……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……そんな音が出たら、弟くんにも聞こえちまうだろうが……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……指が細くて、奥の変なところに当たるんだ……っ、ちょっと待って……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の指が中をなぞるたび、力が抜けていくよ……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……そこ、優しく掻き回されるともう駄目だ……もっと動かしてくれ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……中がとろとろになってるのが、おまえの指に全部ばれてるな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象のアナルを舐める
\t; ※アナルを舐められる側
\tCASE 9\t;アナル舐め
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……！？　ばか、%LOCALS%！　そんな汚いところまで舐めるんじゃないっ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてよぉ……！　恥ずかしくて死にそうだ、顔を離してくれ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うそだろ……なんでそこまでしてくれるんだよ……っ、気まずすぎる……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……そんなところまで舌が這うと、背筋がぞくぞくする……っ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……%LOCALS%が一生懸命なせいで、変な熱が抜けないじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……くそ、こんなの気持ちいいなんて認めたくないのに……っ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象にローターの振動を当てる
\tCASE 10\t;ローター
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ！？　び、びりびり震えて……っ、%LOCALS%、強すぎるってば！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だめだ、これ……声が勝手に跳ねて抑えられないよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「待ってくれ……っ、直接押し当てられたら腰が抜ける……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……細かい震えが一番弱いところに響いて……っ、たまらないな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……%LOCALS%の手加減、絶妙すぎるぞ……頭が真っ白になってくる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もっと強く当ててもいいぞ、おまえなら分かってるだろう……？」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の膣にバイブを挿れる
\t; ▼状態分岐: TEQUIP:11=1ならバイブ装着後、0なら今回のコマンドで取り外した後。
\tCASE 11\t;バイブ
\t\tIF TEQUIP:11
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……奥までずっしり震えて……っ、%LOCALS%、これ以上深くしないでくれ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁっ……中がいっぱいで息ができない……！　見ないでくれよぉ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んぐっ……勝手の中で暴れるな……っ！　誰か止めてくれ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……中からずっと揺さぶられて、足に力が入らないよ%LOCALS%……♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……おまえの手で出し入れされると、頭まで痺れてくるじゃないか……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……奥まで埋まって気持ちいいな……もっと%LOCALS%の好きなようにしてくれ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……はぁ……やっと抜けたか……。まだ中がじんじん震えてる気がするぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……名残惜しいような、ほっとしたような……少し息を整えさせてくれ%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「抜いたばかりなのに、中がぽっかり熱くて変な気分だ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象のアナルにバイブを挿れる
\t; ▼状態分岐: TEQUIP:13=1ならアナルバイブ装着後、0なら今回のコマンドで取り外した後。
\tCASE 13\t;アナルバイブ
\t\tIF TEQUIP:13
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「いやっ……そっちまで太いのを入れないでくれ%LOCALS%……！　怖いよぉ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぐっ……苦しくて力が抜けない……！　お願いだからゆっくりしてくれ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ひゃうっ……奥で震えるせいで体ごと揺れるじゃないか……っ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んんっ……そっちの奥まで鳴らされると、頭がどうにかなりそうだ%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ああっ……きついのに、震えのせいで少しずつ馴染んでいく……くそっ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……おまえに見られながら広がるなんて、恥ずかしいのに止まらないよ……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁっ……抜けてもまだ開いたままみたいな感覚が残って落ち着かない……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……助かったぞ%LOCALS%。まだ後ろがひくひくしてるな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やっと外れたか……少しこのまま休ませてくれ、力が戻らん」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象のクリトリスに吸引キャップを付ける
\t; ▼状態分岐: TEQUIP:14=1ならクリキャップ装着後、0なら今回のコマンドで外した後。
\tCASE 14\t;クリキャップ
\t\tIF TEQUIP:14
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃあっ！？　吸われてる……っ！　%LOCALS%、それずっとは無理だ、外してくれ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……勝手に引っ張られて、立っていられなくなる……っ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んっ、くぅっ……そんな小さいところばかり責めるなんて卑怯だぞ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……吸い付かれたまま震えるせいで、腰が勝手に跳ねるよ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……離してくれない感覚、くせになりそうだ……っ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……おまえの悪戯な顔、目に焼き付いて頭が真っ白だ……♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……やっと開放されたか。外れた瞬間が一番びりっとくるな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「はぁっ……少し風に当たるだけでまだ敏感じゃないか。%LOCALS%のせいだぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ、ジンジンしてる……。ちょっと触らないでおいてくれ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の乳首に吸引キャップを付ける
\t; ▼状態分岐: TEQUIP:15=1ならクリップローター装着後、0なら今回のコマンドで外した後。
\tCASE 15\t;二プルキャップ
\t\tIF TEQUIP:15
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃんっ！？　胸の先が引っ張られて……っ、%LOCALS%、これ痛いから弱めてくれ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだ、こんなの付けられたまま見られるなんて……っ、恥ずかしすぎる！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んっ……息をするたびに胸の先が揺れて落ち着かないよぉ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……胸の先ばかりずっと吸われて、甘い痺れが降りてくるよ%LOCALS%……♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……おまえがイタズラに揺らすせいで、余計に感じるじゃないか……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……これ付けたまま抱きついたらどうなるかな？　%LOCALS%……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……やっと外れた。先端が硬くなったままで恥ずかしいじゃないか」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……服が擦れただけで飛び上がりそうだな。少し休ませろよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ、解放された瞬間の冷たさが余計に響くよ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の胸に搾乳機を付けて吸引する
\t; ▼状態分岐: TEQUIP:16=1なら搾乳機装着後、0なら今回のコマンドで外した後。
\tCASE 16\t;搾乳機
\t\tIF TEQUIP:16
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うわっ、なにこれ……っ！　%LOCALS%、勝手に出されて恥ずかしすぎるよぉ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだ、弟くんまでじっと見るな……！　こんな姿、見世物じゃないんだ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んっ……吸い上げられるたびに胸の奥がうずいて変な声が出そう……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ああっ……リズムよく吸われると、体中の力が抜けていくみたいだ%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……こんなにたっぷり出るなんて、おまえに見せつけるみたいで照れるな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……%LOCALS%も手伝ってくれるのか？　優しく頼むぞ……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……やっと止まったか。胸が軽くなった気がするが、恥ずかしさが勝つな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……まだじんわり滲みそうだ。%LOCALS%、拭くものを貸してくれ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「お姉ちゃんとしたことが、妙にぐったりしたぞ……。少し休ませてくれ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象がオナホールを持ち、助手（ふたなり時等）に使う奉仕
\t; ▼状態分岐: TEQUIP:17=1ならオナホール装着後、0なら今回のコマンドで外した後。
\tCASE 17\t;オナホール
\t\tIF TEQUIP:17
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「えっ、ボクが%LOCALS%のをこれで握って動かすのか……！？　手加減が分からんぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「きつかったらすぐ言えよ？　……なんだかボクまで変な気分になってきたな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「っ、音が生々しくて照れるな……。おまえが気持ちいいならいいんだが」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、どうだ%LOCALS%？　お姉ちゃんの動かすリズム、気に入っただろう♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえのびくつく反応が手の中に全部伝わってくるぞ。……逃がさないからな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「もう少し速くしてやろうか？　無理そうなら遠慮なく合図しろよ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ、外したぞ%LOCALS%。……おまえの顔、随分とろけていたじゃないか」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やっと終わったな。少し手が疲れたから、次はおまえが構ってくれよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「どうだった？　……ま、満足したなら何よりさ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の局部にシャワーの水圧を当てる
\t; TEQUIP:18=1なら局部シャワー中、0なら今回のコマンドで停止後。
\tCASE 18\t;シャワー
\t\tIF TEQUIP:18
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃあっ！？　%LOCALS%、熱いお湯をそこに直撃させるなよ……っ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……水の勢いが強すぎて、勝手に腰が震えるじゃないか……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「待ってくれ……お湯が跳ねる音が恥ずかしすぎるぞ……！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……お湯の勢いがちょうどいいところへ当たって……っ、やばいなこれ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……あったかくて溶けそうだ%LOCALS%。水圧、わざと変えてるだろう……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……お湯の音に紛れて、ボクの声まで大きくなってしまうな……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……お湯が止まったら急に肌寒いな。おまえ、悪戯が過ぎるぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ、綺麗になったというか余計に火照ったというか……落ち着かないな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「水が苦手なのに、おまえのせいで変な汗までかいたじゃないか……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象のアナルにビーズを挿れる
\t; ▼状態分岐: TEQUIP:19=1ならアナルビーズ挿入後、0なら今回のコマンドで取り外した後。
\tCASE 19\t;アナルビーズ
\t\tIF TEQUIP:19
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひっ……！？　いくつも繋がって入ってくる感覚、気持ち悪いよ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……奥でころころ当たって動けない……っ、引っ張らないでくれ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んぐっ……こんなの恥ずかしすぎる……。早く終わらせてくれよぉ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……一つずつ飲み込むたび、背中に電流が走るみたいだ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んんっ……ちょっと待って、いっぺんに動かされたら声が出る……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……おまえの手加減で全部決まるんだから、意地悪するなよ……？」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ……！？　引き抜く時の方がすごい感覚だ……息が切れる……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「はぁ、はぁ……一つずつ抜けるたびに腰が浮くじゃないか、%LOCALS%……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やっと全部出たか……。まだ後ろがひくひくして力が入らないよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がふたなりキャラに正常位で挿入される、または助手がキャラに挿入する
\t; ※【キャラ受け／キャラ攻め】体位：正常位
\tCASE 20\t;正常位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%と正面から目を合わせながら繋がるのは、やっぱり照れるな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ……急に深く動くなよ！　ちゃんと呼吸を合わせろって……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ううっ……おまえの顔が近いと、嘘がつけなくなって困るじゃないか……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……%LOCALS%の温もりが全部伝わってきて、すごく安心するよ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……もっとぎゅっと抱きしめてくれ。おまえの顔を見ながらだと昂ぶるな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……いいぞ、このリズムで続けよう。苦しくなったらちゃんと言えよな？」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が後背位で挿入する、またはされる
\t; ※【体位：後背位】
\tCASE 21\t;後背位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！　後ろから支えられると逃げ場がないみたいで、心臓が跳ねるな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ、ちょっと待って%LOCALS%……ペースが速すぎるってば……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……顔が見えない分だけ、音が丸聞こえで恥ずかしいよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……奥まで深く当たる角度で、腰が砕けそうだ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……髪を揺らしながら激しくされるの、たまらないな……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……大丈夫か？　互いの息が合うと、どこまでも行けそうだな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラのアナルに挿入する
\t; ※【キャラ受け】
\tCASE 22\t;アナルセックス
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ぐっ……き、きついぞ%LOCALS%……！　急に入れたら駄目だ、待ってくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……後ろを使われるなんて、頭が追いつかないよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……無理に動かさないでくれ……少しずつ馴らさないと壊れる……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……きついのに、%LOCALS%のが奥まで入ってくる感触に痺れる……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……締め付けがすごいだろう？　ゆっくりほぐしてくれよ、%LOCALS%……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……後ろでここまで乱れるなんて、おまえにしか見せられない顔だな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】TARGETがASSIに挿入する（逆レイプ）。
\t; ※【役割】TARGETが挿入側。ASSIは受け手。
\tCASE 23\t;逆レイプ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ、待ってくれ%LOCALS%……ボクがリードする側か！？　痛くないか？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「むぅ……おまえの中が熱くて、ボクの方が飲まれそうじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「つ、辛かったらすぐ止めろよ！　ボクも加減が分からないんだからな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、どうだ%LOCALS%。お姉ちゃんが奥まで届かせてやるぞ……無理はするなよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%の中、とろとろで締め付けてくるな……。いい声で鳴けよ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、ボクの顔を見ろ。痛ければすぐ合わせるから、遠慮なく言えよな☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラと対面座位で交わる
\t; ※【キャラ受け】体位：対面座位
\tCASE 24\t;対面座位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……抱きつかれたまま動かされると、体重がかかって深く入る……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ、%LOCALS%の首にしがみつかないと落ちそうで怖いよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……息が頬にかかって、恥ずかしさで耳まで熱くなる……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……こうして抱き合いながら繋がれるの、なんだか甘くて好きだな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの肩に顎を乗せたまま揺られると、とろけそうだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もっときつく抱きしめてくれ。心音まで重なってるぞ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラと背面座位で交わる
\t; ※【キャラ受け】体位：背面座位
\tCASE 25\t;背面座位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……後ろから抱えられたままじゃ、弟くんの視線が丸見えじゃないか……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひゃんっ！　%LOCALS%、胸まで一緒に触りながら動かすなよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……体を預けるしかなくて、力が抜けてしまいそうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……背中からおまえに包まれて、奥まで責められるの最高だな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……首筋に息を吹きかけるなよ、背中までぞくぞくするじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……このまま全部任せて、甘えてもいいか……%LOCALS%」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラのアナルに正常位で挿入する
\t; ※【キャラ受け】
\tCASE 26\t;正常位アナル
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……顔を見ながらそっちへ挿れられるなんて、恥ずかしくて目を閉じたい……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「待ってくれ%LOCALS%……ゆっくりだぞ、本当に少しずつ頼む……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……きついし熱くて、まともに息ができないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んんっ……おまえの真剣な顔を見ながら後ろで感じるなんて、どうかしてるな……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……ほぐれてきたのか、奥までずんずん響いて気持ちいいよ%LOCALS%……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……おまえの腕に掴まってないと耐えられないな……優しく頼むぞ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラのアナルに後背位で挿入する
\t; ※【キャラ受け】
\tCASE 27\t;後背位アナル
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……そんな無防備な格好で後ろを使われるなんて……っ、見ないでくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ぐっ……%LOCALS%、急に深く突くなよ！　呼吸が乱れて辛いんだからな……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだぁ……お尻ばかり責められて、頭がおかしくなりそうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……後ろから思い切り突かれると、腰が勝手に上がってしまうよ%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……深く入るたびに痺れが広がって、もう何も考えられない……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……%LOCALS%の熱いのが奥まで届いてる……。もっとゆっくり味わわせてくれ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラのアナルに対面座位で挿入する
\t; ※【キャラ受け】
\tCASE 28\t;対面座位アナル
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んぐっ……重みでずしっと入ってくる……！　%LOCALS%、支えててくれないと怖いよ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ、しがみつくしかないじゃないか……恥ずかしくて顔が上げられない……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くっ……少し動くだけで奥が圧迫されて息が詰まるんだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んんっ……抱きつきながらだと、そっちの窮屈ささえ甘く感じるな%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの肩に額を預けて、奥までじんわり蕩かされるのがいいんだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……ゆっくり揺れてくれ。おまえの鼓動と一緒に感じたい……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手がキャラのアナルに背面座位で挿入する
\t; ※【キャラ受け】
\tCASE 29\t;背面座位アナル
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……後ろから抱きすくめられて逃げられないのに、そんな深く……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてくれ%LOCALS%……！　お腹まで一緒に撫でられたら我慢できなくなる……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……体ごと揺さぶられて、声を出さずに耐えるのが精一杯だ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……後ろを塞がれたまま前まで可愛がられたら、頭が飛ぶよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……おまえの腕の中に閉じ込められて溶けていくのが、悪くない気分だ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……背中からしっかり支えてくれ。もう自分で立てそうにないぞ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を手で愛撫する
\t; ※【キャラ奉仕】キャラが助手に奉仕する側
\tCASE 30\t;手淫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えっ、ボクの手で擦るのか？　……っ、こんなに熱くて硬いんだな、%LOCALS%のは」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「力加減が分からないんだ。痛かったらすぐ言えよ？　……少し動かし方が分かったかも」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんに見られながらこういうのをするのは、妙に落ち着かないな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、お姉ちゃんの指使いはどうだ%LOCALS%？　びくびく跳ねているのが丸分かりだぞ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、ここを親指で撫でてやると気持ちいいんだろう？　正直に声を上げろよ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「手のひらの上で熱くなっていくのが楽しいな。……我慢せずに任せていいぞ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を口で愛撫する
\t; ※【キャラ奉仕】キャラが助手に奉仕する側（4・38と混同注意）
\tCASE 31\t;フェラチオ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んむっ……！？　%LOCALS%、急に動くなよ……っ、息が詰まりそうになるだろうが」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅ……んっ。匂いが近くて頭がくらくらするな……。これで合ってるのか？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「口の中がいっぱいだ……っ。あまりじっと見ないでくれ、恥ずかしい……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ、れろ……♪　%LOCALS%が腰を浮かせるたび、ボクも嬉しくなってしまうな」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ちゅぱっ……先端から丁寧に舐めてやろう。お姉ちゃんに任せておけよ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ぷはっ……すごい勢いで脈打ってるな%LOCALS%。もうすぐ出そうなのか？」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を胸で愛撫する
\t; ※【キャラ奉仕】キャラが助手に奉仕する側
\tCASE 32\t;パイズリ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「むぅ……ちゃんと挟めているのかこれ……？　%LOCALS%、変な顔をするなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「胸の間に熱いのが擦れて、こっちまで変な気分になってくるな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「大きさには自信がないんだから、あまり贅沢を言わないでくれよ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、どうだ%LOCALS%？　お姉ちゃんの胸の柔らかさ、しっかり味わうがいい♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……先っぽが覗くたびに気持ち良さそうに震えるな。ほら、もっと擦ってやるぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ボクの胸でこんなに熱くしてくれるなら、いくらでも包んでやるさ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の男根を股間で挟んで愛撫する
\t; ※【キャラ奉仕】キャラが助手に奉仕する側
\tCASE 33\t;素股
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……太ももで挟んで動かすと、ボクの弱いところまで擦れて変な声が出る……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ、だめだ%LOCALS%、ずれて変なところへ当たりそうで怖いぞ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……ぬるぬる滑って余計に恥ずかしいじゃないか……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……これ、おまえに奉仕してるつもりなのにボクまで気持ちよくなってくるな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……擦れ合う熱がすごくて、腰が勝手に動いてしまうよ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、%LOCALS%も我慢せずに揺れていいんだぞ。一緒に気持ちよくなろうぜ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の上に跨がって挿入される、または跨がって助手に挿入する
\t; ※【体位：騎乗位】
\tCASE 34\t;騎乗位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、自分で動けって……！？　重みがかかって奥まで当たりすぎるよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「見上げるような目で見るなよぉ……！　恥ずかしくて腰が止まるじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……おまえの好きな速さが分からん。辛かったらちゃんと言えよな？」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、上から見下ろすのも悪くないな%LOCALS%♪　ほら、お姉ちゃんのペースに合わせろ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……自分で動くたびに深いところを突いて、頭が痺れる……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……しっかり腰を支えててくれよ？　%LOCALS%と一緒にどこまでも行くぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが自らの体に泡をつけて助手に密着奉仕する
\t; ※【キャラ奉仕】
\tCASE 35\t;泡踊り
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ、ぬるぬる滑って支えきれないぞ%LOCALS%……っ、変なところが当たるだろうが！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「泡だらけで全身くっつけるなんて、恥ずかしくて顔が上げられないよ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ひゃっ……くすぐったいってば！　暴れたら滑って転ぶぞ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の肌がすべすべで、体ごと溶けて混ざりそうだな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「フハハ、お姉ちゃんの密着技はどうだ？　どこを擦っても柔らかいだろう☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ……あったかくて気持ちいいな、%LOCALS%。このまま離れないでいてやるよ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが助手の上に跨がってアナルに挿入される
\t; ※【キャラ受け】
\tCASE 36\t;騎乗位アナル
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ、自分の体重で後ろへ沈めるなんて……っ！　%LOCALS%、支えてくれないと無理だ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「下から突き上げないでくれぇ……！　奥まで一気に入って苦しいよぉ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……こんな姿を見下ろされるより、見られる方がずっと恥ずかしい……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……自分で腰を落とすたびに、後ろの奥までぎゅうっと満たされるよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……すごい締め付けだろう？　おまえの下でこんなに乱れるなんてな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……ボクの好きなタイミングで動くから、%LOCALS%はそこで見ていろよ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが足を使って助手の男根を愛撫する
\t; ※【キャラ奉仕】キャラが助手に足で奉仕する側（67と混同注意）
\tCASE 37\t;足扱き
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「えっ、足で踏むようにするのか！？　……痛かったらすぐ言えよ、%LOCALS%」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「なんだか罰当たりな気もするが……おまえがこれでいいなら、優しく擦るぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「つ、土踏まずに熱いのが当たってくすぐったいな……。あまり動くなよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「フハハ！　この堕天使の足裏に跪くとは、見上げた覚悟だな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、足指で挟んで転がしてやろう。……痛くないな？　いい顔をしているぞ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ククク、足で弄ばれてこんなに震えているじゃないか。もっと悦んでいいのだぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】キャラが臀部を使って助手の男根を愛撫する
\t; ※【キャラ奉仕】
\tCASE 38\t;尻素股
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……お尻の割れ目に熱いのが挟まって……っ、そこを擦り付けられるのは照れるぞ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「変なところへ入りそうで落ち着かないな……。%LOCALS%、ずらすなよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うぅ……後ろから押し当てられて、顔まで見られてるみたいで恥ずかしい……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……お姉ちゃんのお尻の挟み心地はどうだ、%LOCALS%？　柔らかいだろう♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの腰の動きが伝わって、ボクまで変な気分になるじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、もっとしっかり挟んで動かしてやるから、気持ちよくなれよ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】オナホールを使って助手の男根を愛撫する
\t; ※【キャラ奉仕】
\tCASE 39\t;オナホ手淫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「これで擦ってやればいいのか？　……強すぎたら合図してくれよ、%LOCALS%」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「むぅ……道具越しでも熱いのが脈打ってるのが分かって、少し緊張するな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんの見ている前でこんな奉仕をするの、やっぱり落ち着かないよ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、これの締め付けは容赦ないだろう？　%LOCALS%が耐えられるか試してやろう♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、先端のあたりを小刻みに動かしてやるぞ。……いい声で鳴くじゃないか☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「お姉ちゃんの手つきにすっかり翻弄されているな♪　いつでも出していいぞ、%LOCALS%」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の尻を平手で叩く
\t; ※される側（SM系）
\tCASE 40\t;スパンキング
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあっ！？　い、痛いだろうが%LOCALS%！　急に叩くなよぉ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ぐっ……ぴりぴり痺れてじんじんする……！　もうやめてくれっ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだぁ……音が部屋に響いて、屈辱で涙が出そうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……い、痛いのに、叩かれた跡が熱くなって頭がぼんやりする……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くっ……容赦ないな、%LOCALS%……。でも、その気迫は嫌いじゃない……っ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……同じ場所ばかりだと流石に染みるぞ。少しは手加減しろよ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象を鞭で打つ
\t; ※される側（SM系）
\tCASE 41\t;鞭
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「いぎゃあっ……！？　や、やめろ%LOCALS%！　本気で痛いんだよぉっ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひっ……風を切る音だけで体が竦む……っ！　お願いだからもう打たないで！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うあぁっ……焼けるように痛い……っ！　助けてくれ、弟くん……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ、くぁ……！　痛烈な一撃だが……っ、おまえの目を見ていれば耐えてやる……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひぅっ……肌が熱く燃えるみたいだ……。少し息を整えさせてくれ、%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くそっ……この痛みごと受け止めてやるさ……！　だが連続は勘弁しろ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の体に針を刺す
\t; ※される側（SM系）
\tCASE 42\t;針
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひぃっ……！？　だめだ、そんな尖ったものを近づけるな%LOCALS%！　怖いっ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「いたいっ、やめてくれぇっ！　ちくちく刺さって気が狂いそうだ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「いやだ……っ、動かずに我慢しろなんて無理だよ……震えが止まらない！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……鋭い痛みが一点に突き刺さって、背筋が凍るな……%LOCALS%」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅっ……痛いが、おまえの手つきを信じて息を止めて耐えてやる……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ひっ……あまり深い場所ばかり狙うなよ……っ、まだ慣れるものじゃないんだ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に目隠しをして視界を奪う
\t; ※付けられる側
\t; ▼状態分岐: TEQUIP:43=1ならアイマスク装着後、0なら今回のコマンドで外した後。
\tCASE 43\t;アイマスク
\t\tIF TEQUIP:43
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うわっ、何も見えない……っ！　%LOCALS%、急に暗くされたら怖くなるだろうが……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「音ばかり近くに聞こえて落ち着かないよ……。どこにいるか声を出してくれ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「眼帯の上からまで塞ぐなよぉ……心細くて動けないじゃないか……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、闇に包まれて視界を奪われたか……。かえって肌に触れる感覚が冴えるな%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「見えないと、次にどこへ触れられるか待ち遠しくて心臓が鳴るぞ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、声くらいは聞かせてくれよ%LOCALS%。おまえの気配だけ頼りにしているんだからな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「まぶしいな……やっと光が戻ったか。%LOCALS%、急に外すから目がくらむぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふぅ……視界があるだけでこんなにほっとするものなんだな。眼帯がずれてないか？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やっと顔が見えた。……ずっと闇の中だったから、なんだか少し心細かったぞ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象を縄で縛って拘束する
\t; ※縛られる側
\t; ▼状況注記: TEQUIP:90中に縄を解除すると、COMF44では触手が拘束をほどく。
\t; TEQUIP:44=1なら拘束中、0なら今回のコマンドで解除した後。
\tCASE 44\t;縄
\t\tIF TEQUIP:44
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ぐっ……腕が動かないじゃないか%LOCALS%！　きつすぎるぞ、少し緩めろ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「やだぁ……こんな風に縛られて無抵抗にされたら、本当に怖くなるよぉ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「くそ、堕天使の翼を封じる気か……！　早く解いてくれ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くっ……締め上げられる感触が肌に食い込んで、なんだか妙にぞくぞくするな%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「身動きが取れないのをいいことに、これから好きにするつもりなんだろう？　……痛いのは無しだぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ククク、縛られたくらいで屈するボクではないがな……痺れないようには気をつけろよ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……やっと腕が伸ばせるな。跡が赤く残ってやしないか？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「自由になったな……少し肩を揉んでくれよ、%LOCALS%。固まってしまったぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ、血が巡ってきた気がする。……次はほどほどにしておけよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に猿轡を噛ませて声を奪う
\t; ※口枷をはめられる側。台詞は唸りや抗議の断片になる
\t; ▼状態分岐: TEQUIP:45=1ならボールギャグ装着後、0なら今回のコマンドで外した後。
\tCASE 45\t;ボールギャグ
\t\tIF TEQUIP:45
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んむぅっ……！？　ふぐっ、んんっ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅっ……んぁっ、ふっ……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んぐっ……！　んんぅ……っ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んんっ……♪　むぅっ、ふっ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ふぐっ……んっ……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んむぅ……あぅっ……！」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ぷはっ……はぁ、はぁ……やっと喋れる！　顎が痛くなったじゃないか%LOCALS%……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「げほっ……口の中が乾いたぞ。言いたいことも言えないのは本当に苦しいんだからな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふぅ……水をもらってもいいか？　ずっと声が出せないのも考えものだな……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に浣腸してプラグで栓をする
\t; ※される側（浣腸）
\t; ▼状態分岐: TEQUIP:46=1なら浣腸プラグ挿入後、0なら取り外し後（抜去時は内容物が排出される）。
\tCASE 46\t;浣腸器＋プラグ
\t\tIF TEQUIP:46
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ！？　な、なんだこの冷たくて気持ち悪い感覚は……！　お腹が張って苦しいよ%LOCALS%！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「いやだぁっ！　もう限界だ、早く外してくれよぉ……っ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぐっ……恥ずかしすぎて涙が止まらない……っ、見ないでくれ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んぐっ……お腹の底からぐるぐる満たされて、立っているのもやっとだ%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あっ……今は押すな、本当に耐えられなくなる……っ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁっ……栓を外される時のことを考えるだけで、頭がくらくらするぞ……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「いやぁぁっ……！　見ないでくれ、頼むからこっちを見るなっ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うわぁんっ……こんな恥ずかしい姿、誰にも見られたくなかったのに……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ、はぁ……くそっ、顔が熱くて上げられないよぉ……%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の体にローションを塗り広げる
\t; ※塗られる側
\tCASE 50\t;ローション
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……！　%LOCALS%、急にひんやりしたものを垂らすなよ、びっくりするだろ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うわ、ぬるぬるして気持ち悪いぞ……！　肌が光って恥ずかしいじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……指がすべるたびにくすぐったくて力が抜けるよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……ぬるぬるに塗り広げられて、%LOCALS%の手のひらがすごく滑らかだ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……冷たかったのが、すぐ体温で温まってとろけそうだぞ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ククク、これで準備万端というわけか？　……ほら、どこから触れても滑るぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に媚薬を使う
\t; ※飲まされる側
\tCASE 51\t;媚薬
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……なんだこの怪しい飲み物は……っ！　急に体が火照って落ち着かないじゃないか！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だめだ%LOCALS%、毒を盛ったわけじゃないだろうな……！？　鼓動が速すぎて怖いぞ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あっ……息が熱くて、触れられただけで飛び跳ねそうだ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁっ……禁断の秘薬が体に回っていくな%LOCALS%……。もう指一本触れられただけで痺れそうだ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……体の芯からじんじん疼いて、おまえを欲しがってしまうじゃないか……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ククク、これじゃ我慢なんてできなくなるな……。ちゃんと責任を取れよ、%LOCALS%☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象に利尿剤を使い排尿を促す
\t; ※飲まされる側
\tCASE 52\t;利尿剤
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……ちょっと待て%LOCALS%、お腹のあたりが急に苦しくなってきた……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「いやだ、こんなの飲んでいられるか……！　少しトイレに行かせてくれよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「うそだろ……っ、我慢できないかもしれない……笑うなよ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……下腹部がずっしり重くなってきたぞ%LOCALS%。……意地悪するなよ？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くぅっ……揺らされたら本当に危ないんだってば……。おまえ、狙ってやってるだろう」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……こんな状態で我慢比べなんて、とんだ悪趣味だぞ%LOCALS%……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象をビデオカメラで撮影する
\t; ※撮られる側
\t; TEQUIP:53=1なら撮影中、0なら今回のコマンドで撮影終了後。
\tCASE 53\t;ビデオカメラ
\t\tIF TEQUIP:53
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「やだっ、レンズをこっちへ向けるな%LOCALS%！　こんな姿を記録に残すなよぉ……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あっ……赤いランプが点いてる……っ！　お願いだから止めてくれ、消すんだ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「撮られてると思うと余計に声が出なくなる……っ、顔だけは映すなよ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、この堕天使の艶姿を映像に刻もうというのか？　……だが絶対におまえたちだけの秘密だぞ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「カメラを向けられると逆に昂ぶってしまうな……%LOCALS%もちゃんと一緒に映れよ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「あっ……恥ずかしいけど、記録に残るなら最高のボクを映させてやるさ！」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……やっと終わったか。あとで見返すなんて絶対に許さないからな、弟くん」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「%LOCALS%、その映像は厳重に封印しておけよ……誰かに見られたら生きていけん」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「撮影が終わった途端、どっと恥ずかしさが押し寄せてきたぞ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】屋外で対象と行為に及ぶ
\t; ※助手と野外で行為。晒される羞恥が軸
\t; TEQUIP:54=1なら屋外プレイ中、0なら今回のコマンドで部屋に戻った後。
\tCASE 54\t;野外プレイ
\t\tIF TEQUIP:54
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちょ、ちょっと待て%LOCALS%……こんな外で何をする気だ！？　誰か来たら終わりだぞ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「風が直接肌に当たって落ち着かない……っ！　足音が聞こえた気がする、もう戻ろうよ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「やだぁ……空の下でこんな姿になるなんて、正気の沙汰じゃないぞ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、見つかるかもしれないスリルで心臓が早鐘を打っているぞ……%LOCALS%も同じか♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「外だからって声まで押し殺さなきゃならないのが、かえって堪らないな……っ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「もし見られたら弟くんのせいだからな！　……ほら、見張りは頼んだぞ%LOCALS%☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「はぁ……やっと室内に戻れたか。誰にも見つからなくて本当によかったぞ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「外気に晒されていたせいか、部屋に戻ると急に気が緩むな、%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「今のは完全に背徳の儀式だったな……。もうしばらく部屋から出たくないぞ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】人目や恥ずかしい格好で対象を晒す
\t; ※晒される側
\t; TEQUIP:57=1なら鏡の前、0なら今回のコマンドで鏡の前を離れた後。
\tCASE 57\t;羞恥プレイ
\t\tIF TEQUIP:57
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ううっ……鏡の前に立たせるなよ%LOCALS%！　自分のみっともない顔が見えて死にそうだ……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「目を逸らしたいのに、おまえの笑顔まで鏡に映って逃げられないよぉ……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「見ないでくれ……！　こんなに赤い顔、鏡越しに見られるのは耐えられない……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……自分の蕩けた顔まで鏡に映っていて、余計に熱くなるな%LOCALS%……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「鏡の中で%LOCALS%と目が合うたび、恥ずかしいのに嬉しくてたまらないぞ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、鏡を見ろよ。……おまえもだいぶいい顔をしているじゃないか、%LOCALS%☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……鏡の前から離れてようやく息がつけるな。今のボク、酷い顔だっただろう……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あんなふうに映されるのは反則だぞ%LOCALS%。思い出しただけで耳まで熱い」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……もう、鏡を見るたび今のこと思い出しそうじゃないか」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】風呂場で対象と行為に及ぶ
\t; ※助手と入浴中の行為
\t; TEQUIP:58=1なら浴室プレイ中、0なら今回のコマンドで部屋へ戻った後。
\tCASE 58\t;お風呂場プレイ
\t\tIF TEQUIP:58
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……浴槽は怖いから、いきなり水を跳ねさせるなよ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「湯気でぼーっとするのに、声が浴室に反響して余計に恥ずかしいじゃないか……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「足元が滑るから気をつけろよ！　転んだら笑えないからな……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ん……湯船は苦手だが、%LOCALS%がそばで支えてくれるなら怖くないな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あったかい湯気に包まれて、%LOCALS%の肌もいつもより艶っぽく見えるぞ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「のぼせないように気をつけながら、もう少しだけこうして温まろうか♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ふぅ……部屋へ戻ると湯冷めしそうだな。しっかり体を拭いておくぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「のぼせてないか、%LOCALS%？　ほら、水でも飲んで一息つこうぜ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「眼帯が濡れちまったな……乾いたのと取り替えるからちょっと待てよ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】新妻プレイ。TARGETの裸エプロンを着用・解除する。
\t; ※【ASSIPLAY条件】助手プレイでは、着用済みの裸エプロンを解除する場合だけ実行可能。新規着用は不可。
\tCASE 59\t;新妻プレイ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ、急に結び目をほどくなよ%LOCALS%……！　心の準備ができてないのに丸見えじゃないか！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「脱がされた瞬間がいちばん恥ずかしいんだからな……っ！　弟くんも見るなよ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「せめて自分で外させてくれよぉ……。変な格好をしてたのが余計に際立つだろ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……%LOCALS%の手でほどかれると、なんだかすっかり裸にされた気分になるな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「お姉ちゃんの新妻姿、もう見納めか？　……ほら、惜しいなら弟くんも何か言えよ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ふふん、脱がされる直前の期待した顔、しっかり見ていたからな♪」
\t\t\tENDIF
\t\tENDIF
"""

    updated = text[:s_idx] + new_block + text[e_idx:]
    write_cp932_crlf(TARGET, updated)
    print("Batch 3a (ASSI_COM CASE 0..59) completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
