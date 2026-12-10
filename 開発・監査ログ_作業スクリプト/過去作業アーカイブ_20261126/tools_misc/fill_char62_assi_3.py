# -*- coding: utf-8 -*-
"""Fill @KOJO_ASSI_COM_K62 Batch 3c (CASE 300..393 + CASEELSE) in CHAR_62_黒森すず_新設.ERB."""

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

    # Fix tiny typo from Batch 3a
    text = text.replace("気持がいいな", "気持ちいいな", 1)

    start_marker = "\t; ※【コマンド】対象と助手が並んで勉強する\n"
    end_marker = "\n\n;=========================================================\n; Part 13: 嫌悪分岐（追加分）"
    s_idx = text.index(start_marker)
    e_idx = text.index(end_marker, s_idx)

    new_block = """\t; ※【コマンド】対象と助手が並んで勉強する
\t; ▼発生条件: TFLAG:18==-1はCOMF300の日常判定の失敗結果（コマンドは実行済み）。
\tCASE 300\t;一緒に勉強する
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ……難解な呪文のような数式だな、%LOCALS%。頭が痛くなってきたぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うぅ、ちっとも頭に入ってこない……。少し休憩させてくれよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お姉ちゃんとしたことが、空回りしてしまったな……。次は気を取り直そう」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あれっ……おまえの横顔ばかり見ていて、ノートが真っ白じゃないか%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くそ、今日は集中が途切れて駄目だな……。%LOCALS%が近すぎるせいだぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「せっかく並んでいるのに問題が解けないとはな。一息入れてやり直そうか♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふふん、分からないところがあればお姉ちゃんに聞け、%LOCALS%。教えてやらんでもないぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほう、そこをそう解くのか……。おまえもなかなかやるな、感心したぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ひとりで机に向かうより、%LOCALS%と一緒の方が随分と捗るものだな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、二人で知恵を合わせれば無敵だな%LOCALS%♪　ご褒美にお茶でも飲もうか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえが隣で鉛筆を走らせる音、なんだか心地よくて落ち着くな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「よく頑張ったな、%LOCALS%☆　次はもう少しおまえの近くに寄って教えてやろうか？」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が会話する
\t; ▼発生条件: TFLAG:18==-1はCOMF301の日常判定の失敗結果（コマンドは実行済み）。
\tCASE 301\t;会話
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「……おや、今のは冗談のつもりだったんだが、あまり面白くなかったか？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅ、話が噛み合わなかったな……%LOCALS%とは少し話題を選んだ方がよさそうだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「気まずい沈黙が降りたな……。ま、こういう時もあるさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むっ、スベったか……？　%LOCALS%まで真顔で見つめるなよ、照れるだろ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あれ、少し言いすぎたかな。……ごめん%LOCALS%、そんなつもりじゃなかったんだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「話が空回りしちまったな♪　おまえの声を聞いていたら、余計なことまで喋りそうになるよ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「フハハ、闇の使徒たるボクの語る真実、少しは理解できたか%LOCALS%？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの話は案外面白いな。……また気が向いたら続きを聞かせてくれよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「こうして他愛ない話をしてる時間も、悪くないものだな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、%LOCALS%と話していると時間があっという間だな♪　もっと聞かせてくれよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえが笑ってくれると、お姉ちゃんもつい調子に乗っちまうじゃないか☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「次は軽音の曲の感想でも聞かせろよ♪　%LOCALS%の意見なら素直に聞けるからな」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】助手が対象に贈り物をする
\t; ▼発生条件: TFLAG:18==-1は贈り物が好みに合わなかった結果。
\tCASE 302\t;プレゼント
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「……えっと、これをボクに？　気持ちは受け取るが、趣味が少しズレてないか%LOCALS%？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅ……悪くはないんだが、漆黒の堕天使にはちょっと眩しすぎるな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ありがとう、%LOCALS%。次は黒い銀細工とかにしてくれると嬉しいぞ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっと……ボクの好みとは少し違ったが、%LOCALS%が選んでくれたなら大事にするよ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あはは、おまえらしいチョイスだな……。でもボクのために迷ってくれたのが嬉しいさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「次は一緒に選びに行こうぜ、%LOCALS%☆　そうすれば外れないだろう♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほう、これはなかなか渋い品じゃないか！　%LOCALS%、おまえにしてはいい目利きだぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぼ、ボクのためにわざわざ用意してくれたのか……？　ありがとうな、%LOCALS%」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「大事にしまっておくよ。……おまえに借りを作った気分だな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「わっ、これボクの好みど真ん中じゃないか♪　さすが%LOCALS%、よく分かってるな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「嬉しいぞ！　お姉ちゃんからもそのうちお返しをしてやるから期待していろよな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえから貰った宝物がまた増えたな……。ずっと大切にするよ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】助手が対象に触れる他愛ないスキンシップ
\t; ▼発生条件: TFLAG:18==-1はCOMF303の日常判定の失敗結果（コマンドは実行済み）。
\tCASE 303\t;スキンシップ
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃっ……急に脇腹を突くなよ%LOCALS%！　変な声が出るだろうが！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おい、眼帯の紐に指を引っ掛けるなっ！　危ないだろうが」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「びっくりして肩が跳ねちまった……。触れ方が不意打ちすぎるんだよ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっと、そこはくすぐったいから駄目だぞ%LOCALS%！　つい避けてしまったじゃないか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あはは、少し力が強すぎたみたいだな♪　もう一回優しくやってみろよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「不器用だな、%LOCALS%☆　ほら、お姉ちゃんから触れてやろうか？」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の手、案外あったかいんだな。あまり子供扱いするなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くすぐったいけど……おまえが相手ならまあ悪くはないさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「そ、そんなにぺたぺた触るな……。落ち着かなくなるだろ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「えへへ、こうして%LOCALS%と肩を並べて触れ合うの、安心するな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、腕くらい組んでもいいんだぞ？　……あったかくていいだろう☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「%LOCALS%に撫でられると、なんだか喉が鳴りそうなくらい心地いいな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手がのんびり過ごす
\t; ▼発生条件: TFLAG:18==-1はCOMF304の日常判定の失敗結果（コマンドは実行済み）。
\tCASE 304\t;まったりする
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「……なんだか互いに無言すぎて、かえってそわそわしてくるな%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ふぅ……くつろごうとしたのに、おまえの視線が気になって休まらんぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「くそ、低血圧のせいか眠気ばかり来て会話にならん……。すまないな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あれ、少し退屈させてしまったか%LOCALS%？　何か音楽でも流そうかな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「だらけすぎて足が痺れちまったな……♪　ちょっと姿勢を変えさせてくれ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「静かすぎると、おまえに甘えたくなって困るじゃないか☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「はぁ……たまにはこうして%LOCALS%と肩の力を抜くのも悪くないな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「静かで穏やかな時間だ……。ひとりでいるよりずっと温かい気がするよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぁ……眠くなってきそうだ。もう少しだけこうしていてもいいか？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「%LOCALS%がそばにいてくれると、何もしなくても幸せな気分になるな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、こっちへもたれていいぞ☆　お姉ちゃんの肩くらい貸してやるさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ん……平和すぎてこのまま眠ってしまいそうだよ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が一緒に掃除する
\tCASE 305\t;掃除当番
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「けほっ、けほっ……！　埃を舞い上げすぎだぞ、%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うわっ、バケツの水が飛び散るなよ……！　ボクが拭く羽目になるだろうが」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぅ……片付けたはずなのに、前より散らかって見えるのは気のせいか？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あはは、お姉ちゃんとしたことが雑巾を落としちまった♪　ごめん、%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「埃っぽくてくしゃみが出そうだ……っ、くしゅん！　笑うなよな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「息が合わないどころか絡まっちまったな……。やり直しだ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「よし、この闇の結界も見違えるほど綺麗になったな！　%LOCALS%も助かったぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「二人で手分けすると案外早く片付くものだな。……おまえ、掃除が上手いんだな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぅ、埃も取れてさっぱりしたな。お疲れさん、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ぴかぴかになったな、%LOCALS%☆　息ぴったりの共同作業だったぜ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、頬に埃がついてるぞ。……取ってやったから、お礼にちゅーしてもいいか♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「綺麗になって気持ちいいな♪　お茶でも淹れて休もうぜ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象が助手の髪を手で梳く
\t; ▼発生条件: TFLAG:18==-1は髪を梳く際に痛みが出た結果。
\tCASE 306\t;髪梳き
\t\tIF TFLAG:18 == -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……引っ掛けてしまったか！　すまん%LOCALS%、痛かっただろう……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ごめん、絡まっていたのに無理に指を通してしまったな……。すぐほぐすぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぅ、人の髪を扱うのって難しいんだな……。申し訳ない、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ、ごめんっ！　痛かったな、%LOCALS%……お姉ちゃんが不器用で悪いな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「毛先が絡んでたのに気づけなかったよ。ほら、頭を撫でて機嫌直してくれ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「次はもっと慎重に解いてやるから許してくれよ、%LOCALS%……」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほう、%LOCALS%の髪はなかなか艶があって指通りがいいな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「痛くないか？　……よし、絡まりが取れて綺麗になったぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「こうして触れてると、いい香りがして妙に照れてしまうな……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「さらさらだな、%LOCALS%♪　お姉ちゃんの手つき、心地よくて眠くなるだろう☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの髪に触れていられるの、なんだか特別に許されたみたいで嬉しいよ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「よし、完璧に整ったな♪　……ほら、次はボクの番だぞ？」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が櫛で助手の髪を梳かす
\t; ▼発生条件: TFLAG:18==-1は櫛が引っかかり痛みが出た結果。
\tCASE 307\t;櫛で梳かす
\t\tIF TFLAG:18 == -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……引っ張ってしまったな！　痛い思いをさせて悪い、%LOCALS%！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くそ、力任せに通すつもりはなかったんだ……。毛先から丁寧にやり直すよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「すまない%LOCALS%、痛かったよな……無理に通したのはボクのミスだ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ、ごめん%LOCALS%！　痛かっただろう、すぐ手で優しくほぐしてやるからな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの綺麗な髪を傷つけたら大変だ……。もっと慎重にするよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「あちゃー、引っ掛かっちまったか。ごめんな、すぐ直してやるぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、引っかからないように押さえながら通すからじっとしていろよ、%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえも普段から手入れしてるんだな。すっと通って気持ちいいぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「よし、まとまったな。……後ろ姿まで綺麗だぞ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くしを通すたびに艶が増すな、%LOCALS%♪　見惚れてしまいそうだ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、うなじが見えて色っぽいぞ……なんてな♪　綺麗になったじゃないか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お姉ちゃんの腕前はどうだ？　気に入ったならいつでも呼べよ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が素材を探しに行く
\t; ▼発生条件: TFLAG:18==-1は素材が見つからなかった結果。TFLAG:17は入手素材のランク。
\tCASE 309\t;素材探し
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ……今日は闇の秘宝も姿を隠しているようだな、%LOCALS%。手ぶらで戻るか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「何も見つからなかったか……。まあ、無駄足もたまにはあるさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「歩き回って少し疲れたな。次は場所を変えて探してみようぜ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「お目当ては外れたけど、%LOCALS%と散歩できたから結果オーライだな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くそ、せっかく二人で探したのにな。次はきっと掘り出し物を見つけてやる☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「収穫ゼロか……それじゃあ帰り道に甘いものでも探して帰るか、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おお、これはなかなか上等な品じゃないか！　%LOCALS%、でかしたぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「二人で手分けしたおかげでいいものが見つかったな。よし、持ち帰ろう」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「フハハ、この堕天使の眼力に狂いはなかったようだな！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「見つけたぞ、%LOCALS%☆　おまえと組むと運気まで跳ね上がるみたいだな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「大収穫だな！　さあ、これを使って何を生み出すか楽しみだぜ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえの引きも凄いな、%LOCALS%♪　ご褒美に握手……いや、ハグでもするか☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が一緒に調合する
\t; ▼発生条件: TFLAG:18<0は調合失敗の結果。
\tCASE 310\t;調合
\t\tIF TFLAG:18 < 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うわっ、変な煙が上がってきたぞ%LOCALS%！　急いで離れろっ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「くそ、分量を少し見誤ったか……。おまえに怪我がなくて何よりだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「げほっ……失敗作だな。見なかったことにして片付けよう」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あちゃー、闇の魔力が暴走しちまったな……♪　大丈夫か%LOCALS%、煤がついてないか？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「惜しかったな！　おまえと目が合って手が狂ったせいにしておいていいか☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「失敗も成功の母だぞ、%LOCALS%♪　換気したらもう一回挑もうぜ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、見ろ%LOCALS%！　完璧な配合で仕上がったぞ。さすがボクたちだ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「よし、思っていたより綺麗にできたな。おまえの手際も良くて助かったよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「フハハ、禁断の秘薬ここに完成なり！　……ま、普通の出来だな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「大成功だぞ%LOCALS%♪　お姉ちゃんとおまえのコンビにかかれば造作もないな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぴかぴかに仕上がったじゃないか！　……おまえが手伝ってくれたおかげだな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「いい香りだぞ%LOCALS%♪　せっかくだから、今度弟くんにも見せて驚かせてやろうぜ☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手の頭を撫でる
\t; ▼発生条件: TFLAG:18==-1は子ども扱いに怒っている結果。
\tCASE 312\t;頭を撫でる
\t\tIF TFLAG:18 == -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「わっ、怒るなよ%LOCALS%！　子供扱いしたわけじゃないんだ、ただ労おうと思って……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「髪型を崩したならすまなかった……。つい手が伸びてしまったんだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「むぅ、睨まれるとは不覚だな……。次は事前に断っておくさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっと、子供扱いは禁物だったか♪　ごめんな%LOCALS%、つい可愛くて触れたくなったんだ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「膨れた顔も可愛いが、嫌ならすぐに引っ込めるから許してくれよ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「しまった、お姉ちゃんぶるのが裏目に出たな……。次は肩でも組むか？」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、よく頑張ったな%LOCALS%。……べ、別におまえを子供扱いしてるわけじゃないぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「髪が柔らかいな……。おまえが素直にしてくれると、なんだか照れるじゃないか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「たまにはこういうのもいいだろう？　無理するなよ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「よしよし、偉いぞ%LOCALS%♪　お姉ちゃんにいくらでも甘えていいんだぞ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「目を細めて気持ち良さそうにするじゃないか♪　ずっと撫でていてやろうか？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「こうして頭を撫でていると、大事な妹……いや、恋人を守ってる気分になるな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手のために願掛けする
\t; ※【分岐】TFLAG:17で初詣／通常の願掛け／七夕／流星雨／流れ星を選ぶ。TFLAG:18==-1は願いを逃した結果。
\tCASE 313\t;願掛け
\t\tSELECTCASE TFLAG:17
\t\tCASE 0
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「人が多すぎて上手く拝めなかったな、%LOCALS%……ごめん、次はもう少し空いてる時にしよう」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「お賽銭を落として慌ててしまった……。神様も苦笑いしてるだろうな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「雑念が入って願いが散っちまったぞ。まあ、気持ちだけは込めたからな！」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「神に祈るなど堕天使の流儀には反するが……%LOCALS%の無病息災くらいは願ってやるさ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「寒いな……。ほら、今年もこうして並んで参拝できて悪くはないぞ、%LOCALS%」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「何を祈ったかは秘密だ。……おまえに良いことがあるように、くらいにしておけ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「今年も%LOCALS%とずっと笑っていられますように、ってお願いしたぞ♪　照れるなよ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「甘酒でも買って温まろうぜ、%LOCALS%♪　新年の幕開けに相応しいな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえのためなら、堕天使だって頭を下げて祈るさ♪　今年もよろしくな」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 1
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くそ、肝心の願いを唱え損ねた気がするぞ……。%LOCALS%、すまんな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「なんだか神様がよそ見をしていた気がするな。やり直しが効けばいいんだが」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「気持ちが空回りしたか……。だがボクが%LOCALS%を応援しているのは本当だぞ」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「%LOCALS%の願いが叶うよう、一応このボクからも念を送っておいたぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「神頼みばかりするなよと言いたいが……おまえのためなら悪くないさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「叶うといいな、%LOCALS%。……そんな驚いた顔をするなよ、照れるだろ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、%LOCALS%の幸福をお姉ちゃんがしっかり祈願してやったぞ♪　きっと届くさ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの笑顔がずっと見られますようにって願ったんだ。……内緒だぞ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「願い事なら、ボクが自分の手で叶えてやるくらいで丁度いいのにな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 2
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くそ、短冊の文字が滲んでしまったな……。気持ちだけは天に届け」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「雲が厚くて天の川が見えないな……。少し残念だぞ、%LOCALS%」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「せっかくの七夕なのにうまくまとまらなかったな。来年にリベンジだ」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、%LOCALS%の無事を短冊に書いて結んでおいたぞ。読むんじゃないぞ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「星に願いを託すのも、たまには風流でいいものだな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえは何を願ったんだ？　……ま、叶うようボクも応援してやるよ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「見てみろ%LOCALS%、二人で結んだ短冊が揺れてるぞ♪　きっと叶うな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「天の川みたいに離れ離れになんてならないさ。おまえはずっとボクの隣だ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お姉ちゃんとおまえの願い事、星たちも照れて輝いてるに違いないな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 3
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……今の凄いのを見逃したぞ！　慌てて願い損ねたじゃないか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「星が速すぎて三回唱えるなんて無理だぞ、%LOCALS%……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「見惚れてしまって願い事を忘れたな。ま、綺麗だったからよしとしよう」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「すごい光の雨だな……！　%LOCALS%、ちゃんとおまえのために祈ったからな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「夜空を見上げているとおまえと二人きりの世界みたいで、なんだか妙な気分だ……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「これだけの流星なら、ひとつくらいボクの願いも聞いてくれるだろうさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「見ろよ%LOCALS%、夜空がロックン・ロールしてるみたいに輝いてるぞ♪　おまえの幸せを願ったさ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「こんなに綺麗な流星群を%LOCALS%と並んで見られるなんて、最高だな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえの手を握りながら祈ったんだ、叶わないはずがないだろう♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 4
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……消えるのが早すぎるよぉ！　ひとことも言い終わらなかったぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「見失ったか……！　次のが流れたら今度こそ捕まえてやる」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「願いが間に合わなかったな……。ま、星に頼らず自力で叶えてみせるさ」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっ、今の見えたか%LOCALS%！　ギリギリおまえのことを願えたぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「一瞬の輝きってのは悪くないな……。何だか少し胸が熱くなったよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「いいタイミングだったな。きっと良い前触れだぞ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「バッチリ間に合ったぞ、%LOCALS%♪　今夜の星はボクたちの味方だな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえと同じ流れ星を見られるなんて、それだけで奇跡みたいじゃないか♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お姉ちゃんの秘密の願い、星には伝わったはずだ。……楽しみにしてろよ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「%LOCALS%に良いことがありますように、とな」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「願いは口にするより、心で念じるのが効くのだ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、次はおまえが祈る番だぞ」
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手が炬燵で温まる
\t; TEQUIP:7=1なら炬燵に入った後、0なら今回のコマンドで炬燵を片付けた後。
\tCASE 314\t;炬燵にあたる
\t\tIF TEQUIP:7
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あぁ……生き返るな。低血圧の身にはこの温もりが天国そのものだよ、%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ちょ、%LOCALS%、中で足が当たったぞ……！　妙な誤解を招く動きをするな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ぬくぬくして動きたくなくなるな……。堕天使を堕落させる罠に違いない」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、%LOCALS%もこっちへ入れ♪　あったかいところで足を絡めて休もうぜ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ん……おまえの体温まで伝わってきて、もうここから出られそうにないな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「みかんでも剥いてやろうか？　……それとも、このまま寄り添って眠るか♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うぅ……出た途端に寒さがしみるな。もう少し温まっていたかったぞ、%LOCALS%」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「さて、名残惜しいが切り上げるとするか。……少しぼーっとしてるな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁ、芯まで温まって幸せだった。片付けも手伝うぞ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が散歩する
\t; TFLAG:17=0は並んで歩く、1は手つなぎ、2以上は寄り添う歩き方。
\t; ▼発生条件: TFLAG:18==-1は日常成功判定の失敗結果。口上時点では散歩コマンドは実行済み。
\tCASE 315\t;お散歩する
\t\tSELECTCASE SIGN(TFLAG:17)
\t\tCASE 0
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「歩く速さが微妙に合わないな……。すまん%LOCALS%、ボクの歩幅が狭かったか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ちょっと風が強くて髪が乱れるぞ……。もう少し落ち着いた道へ行こう」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぅ、低血圧のせいか少し足取りが重いな。休ませてくれ」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「こうして%LOCALS%と並んで歩くのも、風が気持ちよくて悪くないな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「何か面白い店でもあったら寄ってみるか？　たまには気分転換も大事だぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、はぐれないようについて来いよ。……ボクが迷うわけないだろうが」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おまえと歩くだけで、いつもの通学路まで特別なステージに見えるぞ%LOCALS%♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「次はどこへ行こうか？　お姉ちゃんが新しい曲の鼻歌でも歌ってやるぞ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「肩が触れ合うくらい並んでいると、自然と笑みがこぼれてくるな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 1
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……汗ばんでると思われたら恥ずかしいな……。ちょっと手を拭かせてくれ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぎこちなくて腕が変に振れてしまうぞ、%LOCALS%……少し力を抜けよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「知り合いとすれ違いそうで、つい手を引っ込めてしまった……。悪いな」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ま、迷子にならないように握っておいてやるだけだ……！　照れるなよ、%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの手、細くて温かいんだな……。もう少しだけこのまま歩こうか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「手をつないで歩くなんて何年振りだろうな……。ちょっと落ち着かないぞ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら、しっかり手を繋いで離すなよ%LOCALS%♪　ずっとこうしていたいな☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「指先を絡めると、おまえの鼓動まで伝わる気がするよ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「誰に見られても構わんさ。ボクとおまえはこんなに仲良しなんだからな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おわっ……くっつきすぎて足がもつれたぞ！　危ないな%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あまり寄りかかりすぎると歩きづらいぞ……。ちょっと離れてバランスを取ろう」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「つまずきそうになって恥ずかしかったじゃないか……。前も見て歩けよ」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「こ、こんなにぴったり寄り添って歩いたら、すれ違う人が見るだろうが……%LOCALS%！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえの腕があったかくて、少しだけ心細さが消えていく気がするな……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「……まあ、風が冷たい時くらいならくっついてやってもいいさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「えへへ、こうして%LOCALS%と体を寄せて歩くの、幸せすぎて溶けそうだぜ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「お姉ちゃんにぴったりくっついてろよ☆　どこへ行くにも一緒だぞ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、少し遠回りして帰ろうか？　まだおまえと離れたくないからな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象が助手に髪を梳いてもらう
\t; ※【主導権分岐】TFLAG:45=1は対象が助手の髪を梳く、0は助手が対象の髪を梳く。TFLAG:17=0は手櫛、それ以外は櫛。
\t; ▼発生条件: TFLAG:18==-1は髪梳きへの反応が悪い結果。
\tCASE 316\t;髪を梳いて貰う
\t\tIF TFLAG:45 == 1
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……ごめん、毛先で引っ掛かってしまったな、%LOCALS%！　痛かっただろう」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うまく梳けなくてすまない。ちょっと急ぎすぎたな……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「むぅ、絡まりを取るのは意外と根気が要るな。やり直すぞ」
\t\t\t\tENDIF
\t\t\tELSEIF TFLAG:17 == 0
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ほら、手で優しく通してやるからじっとしてろよ、%LOCALS%。……なかなか綺麗な髪だな」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「痛くないか？　指に吸い付くみたいで、なんだか妙に落ち着くな」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「よし、これで乱れは直ったぞ。……お礼など不要だ」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「さらさらで指が気持ちいいな、%LOCALS%♪　ずっと触っていたくなるよ☆」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「ほら、頭を預けてリラックスしろ。お姉ちゃんが綺麗に整えてやるからな♪」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「いい香りだな……%LOCALS%。こんな近くで触れられるのは役得だよ♪」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「引っ張らないように慎重に梳かすからな、%LOCALS%。……どうだ、整ったか？」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「おまえの髪、しっかり艶があるんだな。少し羨ましいくらいだ」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「よし、絡まりも取れたな。これで人前でも恥ずかしくないだろう」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ククク、お姉ちゃんの手にかかれば天使の輪も思いのままさ、%LOCALS%♪」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「ほら、鏡を見てみろよ☆　一段と可愛くなっただろう、%LOCALS%♪」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「おまえが気持ち良さそうに目を閉じる顔、可愛くてたまらないな♪」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF TFLAG:18 == -1
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「いたっ……！　%LOCALS%、絡まってるのに引っ張りすぎだろうが……っ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うぅ、涙が出そうだぞ……。もう少し優しく梳いてくれよぉ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「びっくりしたな！　眼帯の紐まで引っ掛けるんじゃないぞ」
\t\t\t\tENDIF
\t\t\tELSEIF TFLAG:17 == 0
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の指先が柔らかくて、なんだか照れくさいな……」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「あまりじっと後ろを見られるのは落ち着かないぞ……。でも悪くないな」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「手つきが優しいな。……ありがとな、%LOCALS%」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ん……%LOCALS%に撫でられるみたいに梳かれると、眠ってしまいそうだぞ♪」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「気持ちいいな☆　ずっとこのままおまえに甘えていたいよ、%LOCALS%♪」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「えへへ、お姉ちゃんの髪を可愛がれるのは%LOCALS%だけの特権だからな♪」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tIF ABL:9 <= 2
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「ほほう、手際がいいな%LOCALS%。……これならボクの漆黒の髪も喜ぶだろう」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「丁寧にありがとうな。おかげでだいぶすっきりしたよ」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「誰かに髪を整えてもらうのって、少し照れるけど悪くないな……」
\t\t\t\t\tENDIF
\t\t\t\tELSE
\t\t\t\t\tA = RAND:3
\t\t\t\t\tIF A == 0
\t\t\t\t\t\tPRINTFORMW 「んっ……%LOCALS%に梳いてもらうのが一番心地いいな♪　もうちょっと続けてくれ☆」
\t\t\t\t\tELSEIF A == 1
\t\t\t\t\t\tPRINTFORMW 「おまえのそばだと、お姉ちゃんもすっかり甘えんぼになってしまいそうだな♪」
\t\t\t\t\tELSE
\t\t\t\t\t\tPRINTFORMW 「よし、綺麗になったな！　ありがとう%LOCALS%、お礼にちゅーでもしてやろうか♪」
\t\t\t\t\tENDIF
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象が助手に頭を撫でてもらう
\t; ▼発生条件: TFLAG:18==-1は対象が助手の頭を撫でるのを早めにやめた結果。
\tCASE 318\t;頭を撫でてもらう
\t\tIF TFLAG:18 == -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あっ……もう終わりか？　い、いや、別にもっと撫でてほしかったわけじゃないぞ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「な、なんだか中途半端で落ち着かないな……。照れたのなら仕方ないが」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「むぅ……お姉ちゃんの頭を撫でるのに遠慮したのか？　変な奴だな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あれ、もう手を引っ込めるのか%LOCALS%？　せっかく気持ちよかったのにケチだな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「もっと甘やかしてくれていいんだぞ？　恥ずかしがるなよ、%LOCALS%☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「お預けされたみたいで物足りないじゃないか……。次はたっぷり頼むぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ううっ……お姉ちゃんの頭を撫でるとはどういう了見だ%LOCALS%……でも、悪くないな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「子供扱いするなと言いたいところだが……手があったかくて力が抜けるな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「……あまりジロジロ見ないでくれよ。顔が緩んでしまうじゃないか」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ん……%LOCALS%の手、優しくて安心するな♪　もう少し撫でていてくれよ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「えへへ……おまえの前では、ついお姉ちゃんぶりも忘れて甘えちまうな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「このまま目を閉じてしまいそうだよ……。おまえに撫でられるのが一番好きだ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が学食で食事する
\t; TEQUIP:2==38/39なら自宅で食事、ほかのデート中なら外食、デート中でなければ学食。
\tCASE 320\t;学食に行く
\t\tIF TEQUIP:2 == 38 || TEQUIP:2 == 39
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「家で向かい合って飯を食うなんて、少し照れるな……%LOCALS%。まあ、冷めないうちに食べろ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ひとりで食べる夜より、こうして誰かと卓を囲む方がずっと美味く感じるものだな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、お茶を淹れておいたぞ。遠慮せずゆっくり食べていけ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「えへへ、こうして%LOCALS%と家でご飯を食べるの、まるで家族か新婚さんみたいだな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ほら、一口あーんしてやろうか？　……照れるなよ、美味しいぞ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえが美味しそうに食べる顔を見てるだけで、お姉ちゃんもお腹がいっぱいになりそうだよ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSEIF TEQUIP:2
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「お出かけ先での食事も悪くないな、%LOCALS%。……どれにするか決まったか？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「なかなか落ち着いたいい店じゃないか。ゆっくり味わっていこうぜ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ん……美味いな。おまえが選んでくれたおかげか、疲れまで取れる気がするよ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、%LOCALS%と分け合って食べる料理は格別だな♪　そっちも一口くれよ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえとテーブルを挟んで笑っていると、ずっとこの時間が続けばいいと思うよ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「食後のデザートも一緒に頼もうぜ、%LOCALS%♪　お姉ちゃんのおごりでもいいぞ！」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「よし、昼のエネルギー補給だ！　%LOCALS%、おまえもちゃんと食わないと午後に倒れるぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「学食でこうして隣に座って食べるのも、なかなか悪くないな……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ん、今日の定食は当たりだな。おまえの頼んだ方も美味しそうだぞ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ほら%LOCALS%、隣が空いてるぞ♪　一緒にお昼にしようぜ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あはは、頬っぺたに付いてるぞ♪　じっとしてろ、お姉ちゃんが拭いてやるからな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「%LOCALS%と食べる学食が一番だな♪　午後の部活も頑張れそうだよ」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が出かけて遊ぶ
\t; TFLAG:17=1はゲームセンター、2はお化け屋敷、0はその他の外出先。TFLAG:18==-1は日常判定失敗後の反応。
\tCASE 321\t;遊びに行く
\t\tSELECTCASE TFLAG:17
\t\tCASE 1
\t\t\tIF TFLAG:18 < 0
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くそ、音が大きすぎてリズムが狂った……！　次こそハイスコアを叩き出してやるぞ%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「むぅ、もう少しで取れたのに……！　見兼ねて笑うなよな」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「今回は運気が低迷していただけだ。次は負けないからな！」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「音ゲーなら軽音部の副部長に任せろ！　……ほら、%LOCALS%も一緒にやってみるか？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「賑やかだなここは。おまえとこうして遊ぶのも案外楽しいものだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「よし、この調子で景品も狙っていくぞ！　見ていろよ%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「フハハ、見たかこの神業プレイを♪　%LOCALS%の分まで景品を取ってやるぞ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「二人で協力プレイすると燃えるな♪　ほら、おまえの腕もなかなかのものじゃないか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「えへへ、次は二人で写真でも撮ってみないか、%LOCALS%♪　いい記念になるぞ☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASE 2
\t\t\tIF TFLAG:18 < 0
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ひゃあっ！？　ば、馬鹿者、驚くところじゃないのに急に掴みかかるなよ%LOCALS%……！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うわっ……し、心臓に悪いな今の……。堕天使だって不意打ちには驚くんだぞ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「暗すぎて足元が見えないじゃないか……！　早く出口へ行こうぜ……」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ククク、闇の住人たるボクに幽霊など恐るるに足らん……っ、ひっ、今のは風だ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「怖ければお姉ちゃんの手を握っていけよ、%LOCALS%。……ボクが怖がってるわけじゃないぞ！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぅ、外に出るとほっとするな……。おまえが隣にいて助かったさ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「きゃっ♪　おどろいて抱きついてきてもいいんだぞ、%LOCALS%☆　お姉ちゃんが守ってやるさ！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「暗闇の中で%LOCALS%と手を握り合ってるの、なんだかドキドキして楽しいな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふふん、悪霊どももボクたちの仲の良さには退散するしかないようだな☆」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF TFLAG:18 < 0
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ、ちょっと調子が噛み合わなかったな……。次はリベンジだ、%LOCALS%」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「混んでいて思うように動けなかったな。少し休んでから帰ろうか」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「歩き回って足が疲れたぞ……。情けないところを見せたな」
\t\t\t\tENDIF
\t\t\tELSEIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「たまにはこうして%LOCALS%と息抜きに出掛けるのも悪くないな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえと一緒だと、ありふれた景色も少し新鮮に映るぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、面白そうな店を見つけたぞ。少し寄っていこうぜ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「%LOCALS%と遊ぶ日は一日があっという間だな♪　まだまだ遊び足りないぜ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「えへへ、おまえの楽しそうな笑顔を見るだけで、お姉ちゃんも元気が出るよ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「次はどこへ繰り出そうか？　おまえが行きたい場所へ付き合ってやるさ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】対象と助手がデートする
\t; ※助手とデートする場面
\t; TEQUIP:2=0ならデート終了後、1以上なら継続中または場所変更後。TFLAG:18==-1は希望と違う場所。
\tCASE 323\t;デート
\t\tIF TEQUIP:2 == 0
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふぅ、もう戻る時間か……。%LOCALS%のおかげで悪くない一日だったぞ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「だいぶ歩き回ったな。また気が向いたら付き合ってやってもいいさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「少し照れくさかったが、おまえと過ごせて楽しかったよ、%LOCALS%」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「あーあ、もう終わりかぁ……。%LOCALS%と過ごす時間は名残惜しいな♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「楽しかったな☆　またすぐ次の予定も立ててくれよ、約束だぞ♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「帰ったあとも、もう少しだけボクの部屋でゆっくりしていけよな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSEIF TFLAG:18 == -1 || TFLAG:17 == 3
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ……ここも悪くはないが、ボクの行きたかった場所とは少し違うな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「まあ、おまえが選んだ場所なら文句は言わんさ。せっかく来たんだし楽しんでみるよ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「次はボクの希望も聞いてくれよな、%LOCALS%？」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちょっと予想外の行き先だったけど、%LOCALS%と一緒ならどこだって楽しいさ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ふふん、お姉ちゃんの行きたい場所は次のお楽しみにしておいてやるよ☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「せっかくここへ来たんだ、しっかり思い出を作っていこうぜ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「よし、なら案内を頼むぞ%LOCALS%。……あまり恥ずかしいところへは連れて行くなよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「おまえと二人で出掛けるなんて、少し改まった気分だな……。悪くはないさ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ほら、はぐれるなよ。……お姉ちゃんも楽しみにしていたんだからな」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「フハハ、おまえとの特別な旅路の始まりだぞ、%LOCALS%♪　思い切り楽しもうぜ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「手、繋いで歩いてもいいだろう？　せっかくの二人きりなんだからな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「今日一日、%LOCALS%を笑顔にしてみせるから期待していろよな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】軽く唇を触れ合うキス
\t; ※助手とのキス（軽い）
\tCASE 340\t;バードキス
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「わっ、少し鼻が当たったぞ%LOCALS%……！　急に来るからだろうが」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「タイミングがズレて妙に照れくさいじゃないか……。もう一回やり直したいぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぅ、緊張して顔が硬かったのが自分でも分かったよぉ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっと、触れ方が甘かったか♪　ほら%LOCALS%、もう一回ちゃんとしてやろう☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「あはは、息が合ってないな♪　目を開けておまえを見ていたせいだ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「そんな掠めるだけじゃ物足りないだろ？　次は逃がさないぞ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちゅっ……ふぁ、これだけでも心臓が飛び出しそうに跳ねるんだな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ん……一瞬だったけど、%LOCALS%の唇が柔らかくてびっくりしたぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「挨拶みたいなものだろ……！　そんな嬉しそうに笑うなよ、照れるだろ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ちゅっ♪　ほら、可愛いご挨拶だぞ%LOCALS%☆　顔が真っ赤じゃないか」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ん……軽いのも甘酸っぱくて悪くないな♪　もう一回くらいしたくなるぞ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「えへへ、おまえの唇が触れた瞬間、胸がぽかぽかするよ%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】優しいキス
\t; ※助手とのキス
\tCASE 341\t;ソフトキス
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「むぅ、ちょっと歯が当たったぞ%LOCALS%……。ボクが硬くなりすぎたかな」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「息を止めてしまって苦しくなったじゃないか……。まだ下手だな、ボクも」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「角度が微妙に合わなかったな。……なんだよ、笑うなっ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「おっと、少し急ぎすぎたな%LOCALS%♪　次はもっと優しく合わせてやるよ」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「唇が滑って照れるじゃないか……。まあ、これも可愛げのうちだな☆」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「焦らなくても逃げやしないぞ、%LOCALS%。もう一回ゆっくりやろうぜ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ん……ちゅ……。おまえの唇があったかくて、なんだか力が抜けていくな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぷはっ……優しいんだな、%LOCALS%。こんなふうにされると断れなくなる……」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んっ……瞳を閉じてると、おまえの優しさだけが伝わってくるよ」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ……ちゅぅ……♪　%LOCALS%の温もりが唇から溶け込んでくるみたいだ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「はぁ……このまま何度でも重ねていたくなるな。……もう一回、いいか？♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「おまえと触れていると、世界が甘く甘く染まっていくよ、%LOCALS%♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】舌を絡める深いキス
\t; ※助手とのキス（深い）
\tCASE 342\t;ディープキス
\t\tSELECTCASE TFLAG:18
\t\tCASE -1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んぶっ……！？　ぷはっ、息が詰まったぞ%LOCALS%！　急に奥まで来るなよぉ……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「うぅ……唾液がこぼれそうで恥ずかしいじゃないか……もう少し加減してくれ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「はぁ、はぁ……舌の動かし方が分からなくて噛みそうになったぞ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ぷはっ……おまえが激しいせいで息が追いつかないじゃないか%LOCALS%♪　少し待てってば」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「んっ……ちょっとがっつきすぎだぞ、お互いに☆　呼吸を整えてからまた繋ごう♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「くそ、唇がぶつかって笑っちまったな。……ほら、気を取り直してもう一回だ♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tCASEELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んむっ……ちゅ……っ、%LOCALS%の舌が絡まって、頭の中まで痺れてくるよぉ……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ぷはっ……こんな深いところまで味わわれるなんて、立っていられなくなる……っ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んん……息まで混ざり合って、おまえに飲まれてしまいそうだ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「んっ、れろ……ちゅぷ……♪　%LOCALS%の甘い蜜、一滴残らず飲み干してやるぞ☆」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「はぁっ……舌先を吸い合うたび、お腹の奥まで熱くなってたまらないな♪」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「んむ……離したくないよ、%LOCALS%……もっとおまえの奥を頂戴♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDSELECT
\t; ※【コマンド】服の上から助手が対象の胸を揉む
\t; ※着衣のまま触られる側
\tCASE 360\t;胸愛撫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……こんな状況で急に掴むなよ%LOCALS%！　誰かに見られたらどうするんだ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「あっ、だめだ……声が漏れたら怪しまれるだろうが……っ、落ち着けよお姉ちゃん」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……擦れる感触が余計にくすぐったくて我慢できないよぉ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……こんな時に触ってくるなんて大胆だな%LOCALS%♪　声が出たらおまえのせいだからな☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……ばれたら大変なのに、そのせいで余計にどきどきするじゃないか……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ほら、周りの様子も気にしながら続けろよ……%LOCALS%♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】服の上から助手が対象の体を愛撫する
\t; ※着衣のまま触られる側
\tCASE 361\t;愛撫
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃうっ……！　ちょっと待て%LOCALS%、人前でそんなところを撫でるな……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……足音がしたらどうするんだよ……っ、手が止まらないじゃないか！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……息を殺して耐えるのが苦しいぞ……。早く終わってくれ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……バレたらおしまいなのに、%LOCALS%の指遣いが気持ちよすぎて堪らないな♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……こっそり悪いことをしているスリルで、頭がクラクラするぞ☆」
\t\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……声が出ないように唇を噛むから、おまえの好きにしていいぞ%LOCALS%♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】着衣のまま助手が対象の膣に指を挿れる
\t; ※着衣のまま入れられる側
\tCASE 362\t;指挿入れ
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……！？　ま、待て%LOCALS%、そんな隙間から指を入れてくるなよ……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……水音が聞こえたら絶対にバレる……！　お願いだから止めてくれよぉ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んぐっ……足を閉じていたいのに、勝手に力が抜けそうだ……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……こんな格好のまま中まで掻き回されたら、立っていられないよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……見つかるかもしれないのに、奥がどんどん熱くなっていく……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……弟くんが近くにいるのに平気な顔をしてられるわけないだろう……っ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】服を着たまま挿入する
\t; ※着衣のまま挿入される側
\tCASE 363\t;着衣挿入
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……こんな明るい時間にそのまま入るのか%LOCALS%！？　誰か来たらどうするんだ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「声、抑えなきゃならないのに奥まで響いて……っ、息が止まりそうだ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだぁ……乱れたらすぐにばれてしまうだろうが……落ち着けよ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……このまま繋がってるなんて、背徳感で余計に燃えてしまうな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……誰にも気づかれないように、ゆっくり深く揺れてくれ……☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……おまえがすぐそばで息を殺してると思うと、体が熱くて仕方ないぞ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】着衣のまま対象のGスポットを刺激する
\t; ※着衣のまま刺激される側
\tCASE 364\t;着衣Ｇスポット刺激
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ！？　そこは声が抑えられないってば%LOCALS%……！　今すぐ止めてくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「だめだっ……外に聞こえたらどう言い訳すればいいんだ……っ、待って！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んぐっ……こんな所で腰が崩れるわけにはいかないのに……っ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あぁっ……弱いところばかりこっそり擦り上げられて、声が漏れそうだ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……必死に平気な振りをさせて面白がってるな、おまえ……っ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……もう我慢の限界が近いぞ……。肩に顔を埋めさせてくれ……」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】着衣のまま後背位で交わる
\t; ※着衣のまま挿入される側
\tCASE 365\t;着衣後背位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ……後ろから押さえられて逃げられないのに、足音まで聞こえそうで怖いよぉ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「まっ、待て%LOCALS%、急に奥まで突くな……っ！　声が出たらどうするんだ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだぁ……このまま誰かに入られたら本当に終わりだぞ……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ああっ……後ろからこっそり打ち付けられるの、スリルがあって痺れるよ%LOCALS%……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んんっ……壁に手をついて耐えるしかないじゃないか……もう少し優しく頼むぞ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……誰か来ないか見張っててくれよ？　その間におまえに身を任せるからさ☆」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】着衣のまま騎乗位で交わる
\t; ※着衣のまま挿入される側
\tCASE 366\t;着衣騎乗位
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ、このままで上から動くのか%LOCALS%！？　音が出ないようにするなんて無理だぞ……」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひゃっ……いつ誰に覗かれてもおかしくない体勢で、恥ずかしくて死にそうだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……腰が震えて自分で支えられないよぉ……っ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んんっ……おまえの耳元に息を漏らしながら揺れるの、背徳的だな%LOCALS%♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……今この瞬間だけ、ボクたちの秘密の舞台だぜ☆　声は隠してやるさ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……下から見上げるなよ、照れるだろ。ほら、しっかり掴まっていろ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】服の上から対象にローターを当てる
\t; ※着衣のまま使われる側
\tCASE 367\t;着衣ローター
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ！？　ぶぅんって音が外に漏れるだろうが%LOCALS%……っ！　誰かに聞かれる！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだぁ……震えが直に響いて、普通の顔なんて保てるわけないよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「待ってくれ……っ、震動を強めるな、足がガクガクして立っていられない！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んんっ……外には知られないまま、内側だけがじわじわ痺れてくるな%LOCALS%……♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……%LOCALS%がスイッチを握ったまま悪戯に笑うから、悔しいのに感じるじゃないか☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「はぁっ……音が小さいからって調子に乗るなよ？　ボクの声まで漏れてしまうだろうが♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が抱き合う
\t; ※相互（抱き合う）
\tCASE 370\t;抱き合う
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「わっ、急に抱きついてくるなよ%LOCALS%……。鼓動が聞こえてしまうだろうが」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「……まあ、おまえがどうしてもと言うなら少しだけだぞ。あったかいな……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「弟くんに見られるとちょっと照れるな……。でも悪くない気分だよ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ぎゅっ……♪　%LOCALS%の温もりに包まれると、寂しさなんて全部消えていくな☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、お姉ちゃんの腕の中は特等席だぞ♪　遠慮せずにもっと甘えてこいよ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ん……ずっとこうして寄り添っていたいよ、%LOCALS%。離したくないな♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象にオムツを履かせる
\t; ※オムツを履かされる側
\t; TEQUIP:20=1ならオムツ着用後、0なら今回のコマンドで外した後。
\tCASE 371\t;オムツ
\t\tIF TEQUIP:20 == 1
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「うそだろ%LOCALS%……！　堕天使たるボクにこんな赤ん坊みたいな格好をさせる気か！？」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「ごわごわして歩きづらいし、恥ずかしさで消えてしまいたいよぉ……！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「弟くんの前だけでも勘弁してくれよぉ……頼むから見ないでくれっ！」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「くっ……こんな恥ずかしいものを当てがわれて、%LOCALS%に面倒を見られるみたいだな……」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「もこもこして妙な安心感があるのが一番怖いぞ……。おまえのせいだぞ%LOCALS%！」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「うぅ……どうせならおまえだけが見ていてくれよ。本当に顔が熱いんだからな」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tELSE
\t\t\tIF ABL:9 <= 2
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「ふぅ……やっと外れたか。二度とあんな屈辱的なものを見せるなよ、%LOCALS%！」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「解放されてほっとしたぞ……。今のことは記憶から消してくれ」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「恥ずかしすぎて気力を使い果たしたよ。少し休ませてくれ……」
\t\t\t\tENDIF
\t\t\tELSE
\t\t\t\tA = RAND:3
\t\t\t\tIF A == 0
\t\t\t\t\tPRINTFORMW 「はぁ、やっと外せたな……。%LOCALS%、名残惜しそうな顔をするんじゃないぞ♪」
\t\t\t\tELSEIF A == 1
\t\t\t\t\tPRINTFORMW 「すっかり世話になっちまったな。……たまにはこういう甘やかしも悪くないのかも？」
\t\t\t\tELSE
\t\t\t\t\tPRINTFORMW 「ふぅ、風が当たって涼しいぞ……。次は普通の格好で構ってくれよな♪」
\t\t\t\tENDIF
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】助手が対象の尻を撫でる
\t; ※尻を触られる側
\t; ▼発生条件: TFLAG:18==-1はCOMF372の失敗結果（力が強すぎて対象が痛がる）。
\tCASE 372\t;尻愛撫
\t\tIF TFLAG:18 == -1
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「いたっ……！？　%LOCALS%、掴む力が強すぎて普通に痛いだろうが……っ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うぅ、急に強く揉み潰すなよぉ……。もう少し優しく撫でろって言ったろ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「びっくりして跳ねちまったじゃないか！　加減くらい考えろ、%LOCALS%」
\t\t\tENDIF
\t\tELSEIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃっ……%LOCALS%、お尻ばかりそんなに撫で回すなよ……くすぐったいぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「そ、そんな丸みばかり確かめるな……。弟くんに見られたら恥ずかしいだろ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……優しく撫でられると変に落ち着かなくなるな……」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……%LOCALS%の手つき、滑らかで気持ちいいな♪　もっと撫でていいぞ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ほら、柔らかいだろう？　%LOCALS%が気に入ったなら好きなだけ触っていいからな♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「あはは、おまえの手のひらにすっぽり包まれて、なんだか甘えたくなるよ♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】TARGETがASSIに着衣で挿入する。
\t; ※【キャラ攻め・能動】TARGETが挿入側。ASSIは受け手。
\tCASE 381\t;セックスさせる
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ま、待て%LOCALS%、この格好のままボクが挿れるのか……！？　痛くないか、大丈夫か？」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「声を出したら誰かに聞こえるぞ……。苦しかったらすぐ合図しろよ、%LOCALS%」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「こんな状態で繋がるなんて心臓に悪いな……。ゆっくりしか動かないから安心しろ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、秘密の情事ってやつだな%LOCALS%♪　辛ければすぐ止めるから、おまえも声を噛めよ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ああっ……おまえの中、熱くてきゅっと締まってくるな……。平気ならこのまま続けてやるぞ♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「息を殺して震える%LOCALS%が可愛すぎるな♪　無理のない速さで愛してやるさ」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手がゲームセンターで遊ぶ
\t; ※助手と遊びに行く場面
\tCASE 390\t;ゲームセンター
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ほう、賑やかな魔窟だな%LOCALS%。……せっかく来たんだ、一つくらい遊んでいくか」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「おまえが欲しい景品があるなら、この堕天使が狙ってやらんでもないぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「リズム系の筐体なら負けはしないさ。ほら、隣で見ていろよ%LOCALS%」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「フハハ、どれで遊ぶか決めようぜ%LOCALS%♪　協力プレイで新記録を叩き出そう☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「取れた景品はおまえにやるよ♪　……その代わり、お姉ちゃんの頬にチューくらいしてもいいだろう？」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「%LOCALS%と並んで遊ぶと、時間を忘れて夢中になっちまうな♪」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象の衣装を破く
\t; ※衣装を破られる側
\tCASE 392\t;衣装破り
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うわっ！？　ちょ、何をするんだ%LOCALS%！　破いたら帰れなくなるだろうが！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてくれぇ……ビリッて音だけで怖くなるよぉ……っ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「大切な黒の装束を……！　あとでちゃんと弁償しろよ、%LOCALS%！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「きゃっ♪　そんなに待ちきれなかったのか、%LOCALS%？　……乱暴だな、でも悪くないぞ☆」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「裂け目から風が入って、逆にゾクゾクしてくるじゃないか……♪」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「破いた責任はしっかり取ってもらうからな、%LOCALS%☆　さあ、どうしてくれるんだ？」
\t\t\tENDIF
\t\tENDIF
\t; ※【コマンド】対象と助手が見つめ合う
\t; ※相互（見つめ合う）
\tCASE 393\t;見つめあう
\t\tIF ABL:9 <= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「な、なんだよ%LOCALS%、そんなに真っ直ぐ見つめるな……。眼帯越しでも照れるだろ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「黙って顔を近づけられると、なんだか心の中まで見透かされそうで落ち着かないぞ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……おまえの目も綺麗だな。あ、いや、今のは聞かなかったことにしろ！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ククク、この堕天使の瞳に吸い込まれそうか、%LOCALS%？　……ボクも、おまえから目が離せないよ♪」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「言葉なんて要らないな。こうして見つめ合っているだけで、気持ちが全部伝わる気がするよ☆」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……好きだぞ、%LOCALS%。こんなふうに瞳を映し合えるのは嬉しいな♪」
\t\t\tENDIF
\t\tENDIF
\tCASEELSE
\t\tRETURN 0
ENDSELECT
RETURN 1"""

    updated = text[:s_idx] + new_block + text[e_idx:]
    write_cp932_crlf(TARGET, updated)

    # Full count check across entire file!
    lines = updated.splitlines()
    empty_slots = [
        (i + 1, l)
        for i, l in enumerate(lines)
        if ('PRINTFORMW 「」' in l or l.strip() in ("PRINTFORML", "PRINTFORML "))
        and not l.lstrip().startswith(";")
    ]
    print(f"Batch 3c complete! Total lines: {len(lines)}, Remaining empty slots in ENTIRE FILE: {len(empty_slots)}")
    if empty_slots:
        for ln, l in empty_slots[:20]:
            print("  EMPTY:", ln, l)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
