# -*- coding: utf-8 -*-
"""Fill Parts 4-10 in ERB/CHAR/CHAR_62_黒森すず_新設.ERB cleanly in Suzu's voice."""

from pathlib import Path
import sys

TARGET = Path("ERB/CHAR/CHAR_62_黒森すず_新設.ERB")


def read_cp932(path: Path) -> str:
    return path.read_bytes().decode("cp932")


def write_cp932_crlf(path: Path, text: str) -> None:
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
    path.write_bytes(text.encode("cp932"))


def replace_exact(src: str, old: str, new: str, label: str) -> str:
    cnt = src.count(old)
    if cnt != 1:
        raise ValueError(f"[{label}] expected 1 occurrence, found {cnt}")
    return src.replace(old, new, 1)


def main() -> int:
    text = read_cp932(TARGET).replace("\r\n", "\n")

    # =========================================================
    # Part 4: @KOJO_FAINT_K62, ARG (45 slots)
    # =========================================================
    old_faint = """@KOJO_FAINT_K62, ARG
SIF CFLAG:2 <= -100
\tRETURN 0
; ◆書き方（共通）: 意識のある前後だけが対象（気絶中の台詞は仕様上出ない）。目覚め側は「気づく過程」を丁寧に。
SELECTCASE ARG

CASE 0
;--- 気絶の瞬間（限界を迎える直前） ---
; ▼ 状況: 体力が尽き、意識を失う直前の一言。短く、途切れるように。
; ◆書き方: 倒れる直前の一言。主人公の名を呼ぶ、謝る、何か言いかけて途切れる形が合う。短く。
IF TALENT:85\t; 【恋慕（主人公を呼ぶ）】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 1
;--- 目覚め・処女喪失の発覚 ---
; ▼ 状況: 目覚めた後、意識のない間に純潔が奪われていたと気づいた場面（AFTERTRA の分岐1）。
;   好感度が大きく下がる場面。恋慕があっても動揺が勝つ書き分けを。
; ◆書き方: 純潔を失っていた現実への絶望が核。恋慕側は「あなたに捧げたかった」の無念。通常側は拒絶と怒り。
; 好感度が大きく下がる場面なので、甘い台詞にはしない。
IF TALENT:85\t; 【恋慕（それでも揺れる）】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 2
;--- 目覚め・中出しの発覚 ---
; ▼ 状況: 胎内に残る精液の感触で、気絶中の行為に気づいた場面（AFTERTRA の分岐2）。
; ◆書き方: 体内の違和感から気づく場面。不信と嫌悪が軸。妊娠への恐怖を混ぜてもよい。
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 3
;--- 目覚め・痕跡の発覚 ---
; ▼ 状況: 体の痕跡から、気を失っている間の行為に気づいた場面（AFTERTRA の分岐3）。
; ◆書き方: 体の痕跡から察する場面。処女喪失・中出しの発覚より一段軽いが、不快感と不信は共通。
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 4
;--- 気絶が絡む妊娠発覚 ---
; ▼ 状況: 気絶中の性交で妊娠したと知らされた場面。CFLAG:104 で種提供者を分ける（NINSINと同様）。
; ◆書き方: 気絶中の子を宿した告知。種提供者と恋慕で意味が全く変わる。主人公の子+恋慕=困惑の中の受容。他者の子=絶望。
IF CFLAG:TARGET:104 == 1 && TALENT:85\t; 【主人公の子・恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF CFLAG:TARGET:104 == 1\t; 【主人公の子・恋慕なし】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 5
;--- 衰弱療養入り ---
; ▼ 状況: 体力が尽きて衰弱療養（お休み）に入る別れ際の一言。
; ◆書き方: 別れ際の一言。無理をした謝罪か、心配をかけまいとする虚勢のどちらかが軸。
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 6
;--- 療養から復帰 ---
; ▼ 状況: 体力が回復して復帰した直後の挨拶。久しぶりの能動的な台詞になる。
; ◆書き方: 久しぶりに能動的に喋る場面。回復の報告と、待っていてくれた相手への感謝・甘え。
; ◆過負荷で最大能力が下がっていた場合は、「前より体が弱った」自覚をここに混ぜるのが唯一の置き場所（発生時は気絶中で台詞不可）。
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF"""

    new_faint = """@KOJO_FAINT_K62, ARG
SIF CFLAG:2 <= -100
\tRETURN 0
; ◆書き方（共通）: 意識のある前後だけが対象（気絶中の台詞は仕様上出ない）。目覚め側は「気づく過程」を丁寧に。
SELECTCASE ARG

CASE 0
;--- 気絶の瞬間（限界を迎える直前） ---
; ▼ 状況: 体力が尽き、意識を失う直前の一言。短く、途切れるように。
; ◆書き方: 倒れる直前の一言。主人公の名を呼ぶ、謝る、何か言いかけて途切れる形が合う。短く。
IF TALENT:85\t; 【恋慕（主人公を呼ぶ）】
A = RAND:3
IF A == 0
PRINTFORMW 「弟くん……ごめん、目が……回って……」
ELSEIF A == 1
PRINTFORMW 「あっ……だめ、力が……ぬけ……」
ELSE
PRINTFORMW 「……弟くん、そばに……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「くそ……こんなところで、意識が……」
ELSEIF A == 1
PRINTFORMW 「まっ、て……視界が、暗く……」
ELSE
PRINTFORMW 「……だめだ、もう立ってられない……」
ENDIF
ENDIF

CASE 1
;--- 目覚め・処女喪失の発覚 ---
; ▼ 状況: 目覚めた後、意識のない間に純潔が奪われていたと気づいた場面（AFTERTRA の分岐1）。
;   好感度が大きく下がる場面。恋慕があっても動揺が勝つ書き分けを。
; ◆書き方: 純潔を失っていた現実への絶望が核。恋慕側は「あなたに捧げたかった」の無念。通常側は拒絶と怒り。
; 好感度が大きく下がる場面なので、甘い台詞にはしない。
IF TALENT:85\t; 【恋慕（それでも揺れる）】
A = RAND:3
IF A == 0
PRINTFORMW 「……え、うそだ。ボクが眠っていた間に……おまえ、何をしたんだ」
ELSEIF A == 1
PRINTFORMW 「ちゃんと目を覚ましている時に……弟くんに渡したかったのに……どうしてだよ……」
ELSE
PRINTFORMW 「ひっどいじゃないか……！　そんなの、ボクが望んでいた形じゃない……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……っ！　な、なんだよこれ……ボクの意識がないうちに、何をしたんだ！」
ELSEIF A == 1
PRINTFORMW 「ふざけるな……！　人の無防備に付け込んで……絶対に許さないぞ、貴様！」
ELSE
PRINTFORMW 「気持ち悪い……近づくなっ！　ボクに触るなよ……！」
ENDIF
ENDIF

CASE 2
;--- 目覚め・中出しの発覚 ---
; ▼ 状況: 胎内に残る精液の感触で、気絶中の行為に気づいた場面（AFTERTRA の分岐2）。
; ◆書き方: 体内の違和感から気づく場面。不信と嫌悪が軸。妊娠への恐怖を混ぜてもよい。
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「……なに、これ。おなかの奥が変だ……ボクが寝ている間に、出したのか……？」
ELSEIF A == 1
PRINTFORMW 「弟くんなら、意識のないボクにこんなことしないと思ってたのに……っ」
ELSE
PRINTFORMW 「もしできたらどうするんだよ……！　今は、顔も見たくない……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「うわっ……なにこれ、気色悪い……！　気を失ってた間に何をしたんだ！」
ELSEIF A == 1
PRINTFORMW 「最低だ、貴様……！　こんなことしておいて、どの面下げて見てるんだ！」
ELSE
PRINTFORMW 「やだ、気持ち悪い……！　今すぐあっちへ行け、近づくなっ！」
ENDIF
ENDIF

CASE 3
;--- 目覚め・痕跡の発覚 ---
; ▼ 状況: 体の痕跡から、気を失っている間の行為に気づいた場面（AFTERTRA の分岐3）。
; ◆書き方: 体の痕跡から察する場面。処女喪失・中出しの発覚より一段軽いが、不快感と不信は共通。
IF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「……体がべたついてる。ボクが起きないのをいいことに、勝手に触ったのか……？」
ELSEIF A == 1
PRINTFORMW 「おまえのこと、信じていたのに……こういうのは冗談でも笑えないよ……」
ELSE
PRINTFORMW 「目が覚めるまで待てなかったのか？　……少し、ひとりにしてくれ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……っ、この跡は何だよ。ボクが動けない間に、好き勝手したのか！」
ELSEIF A == 1
PRINTFORMW 「気持ち悪いな……目を離した隙に、とんだ卑怯者だ」
ELSE
PRINTFORMW 「離れろ、貴様！　二度と意識のないボクに触れるなよ！」
ENDIF
ENDIF

CASE 4
;--- 気絶が絡む妊娠発覚 ---
; ▼ 状況: 気絶中の性交で妊娠したと知らされた場面。CFLAG:104 で種提供者を分ける（NINSINと同様）。
; ◆書き方: 気絶中の子を宿した告知。種提供者と恋慕で意味が全く変わる。主人公の子+恋慕=困惑の中の受容。他者の子=絶望。
IF CFLAG:TARGET:104 == 1 && TALENT:85\t; 【主人公の子・恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「あの時の……か。正直驚いたけど、おまえの子なら……ボクが守るしかないな」
ELSEIF A == 1
PRINTFORMW 「意識のないうちだなんて無茶苦茶だぞ、弟くん……。でも、宿った命に罪はないからな」
ELSE
PRINTFORMW 「……ふぅ。覚悟は決めた。この子はお姉ちゃんがちゃんと引き受けてやるさ」
ENDIF
ELSEIF CFLAG:TARGET:104 == 1\t; 【主人公の子・恋慕なし】
A = RAND:3
IF A == 0
PRINTFORMW 「……うそだろ。ボクが気絶してた間のことなのに、どうしてこんな……」
ELSEIF A == 1
PRINTFORMW 「おまえの子だと言われても、納得なんてできるわけないだろう……！」
ELSE
PRINTFORMW 「……最悪だ。こんな形で背負わされるなんて、冗談じゃない……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……誰の子かも分からないものを、ボクの腹に……？　やだ、うそだと言ってよ……」
ELSEIF A == 1
PRINTFORMW 「意識のない間に、知らない誰かの……っ。頭が真っ白で、息ができない……」
ELSE
PRINTFORMW 「なんでボクがこんな目に遭わなきゃならないんだ……っ！　触らないでくれ……」
ENDIF
ENDIF

CASE 5
;--- 衰弱療養入り ---
; ▼ 状況: 体力が尽きて衰弱療養（お休み）に入る別れ際の一言。
; ◆書き方: 別れ際の一言。無理をした謝罪か、心配をかけまいとする虚勢のどちらかが軸。
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「悪いな、弟くん……。ちょっと羽を休めてくるよ。すぐ戻るから、寂しがるなよ」
ELSEIF A == 1
PRINTFORMW 「くそ、低血圧のせいか体が言うことをきかない……。しばらく療養して出直すさ」
ELSE
PRINTFORMW 「心配させるなとは言ったけど、今は無理だ……。休んだら、また呼んでくれ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……ふぅ、少しばかり魔力を消耗しすぎたようだ。少し眠らせてもらう」
ELSEIF A == 1
PRINTFORMW 「おまえに心配される筋合いはないが……今日ばかりは、下がらせてもらうぞ」
ELSE
PRINTFORMW 「むぅ、体が鉛のように重い……。回復するまで放っておいてくれ」
ENDIF
ENDIF

CASE 6
;--- 療養から復帰 ---
; ▼ 状況: 体力が回復して復帰した直後の挨拶。久しぶりの能動的な台詞になる。
; ◆書き方: 久しぶりに能動的に喋る場面。回復の報告と、待っていてくれた相手への感謝・甘え。
; ◆過負荷で最大能力が下がっていた場合は、「前より体が弱った」自覚をここに混ぜるのが唯一の置き場所（発生時は気絶中で台詞不可）。
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「待たせたな、弟くん！　闇の眠りからようやく目覚めたぞ。……えへへ、寂しかったか？」
ELSEIF A == 1
PRINTFORMW 「ただいま。前より少し息が切れやすい気もするけど、おまえの顔を見たら元気が出たよ」
ELSE
PRINTFORMW 「ずっと気にかけてくれてありがとうな。お姉ちゃん、もう大丈夫だから安心しろ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、この堕天使が地獄の底から戻ったぞ！　……ぶっ倒れてたことは忘れろ」
ELSEIF A == 1
PRINTFORMW 「なんとか戻ってはきたが……前より体が重く感じるのは、気のせいか？」
ELSE
PRINTFORMW 「待っていたとは言わせないが……まあ、また相手をしてやらんでもないぞ」
ENDIF
ENDIF"""

    text = replace_exact(text, old_faint, new_faint, "KOJO_FAINT_K62")

    # =========================================================
    # Part 5: @KOJO_CLUB_K62 (30 slots)
    # =========================================================
    old_club = """@KOJO_CLUB_K62
;--- 運動系 (TFLAG:82 == 0) ---
; ◆書き方: 一緒に汗を流した直後。爽快感と、運動の得意・不得意なりの素が出る。活動の感想＋一緒だったことへの反応の二層で書くと厚くなる。
; ◆書き方（共通）: 活動そのものの感想に、主人公と一緒だったことへの反応を重ねると厚くなる。専門（自分の部活）かどうかは CSTR:25 と種別の対応で自前判定する。
IF TFLAG:82 == 0
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF

;--- 表現系 (TFLAG:82 == 1) ---
; ◆書き方: 歌・演奏・演技など表現活動の後。芸術肌の感想と、一緒に磨いた充実感。
IF TFLAG:82 == 1
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF

;--- 知識系 (TFLAG:82 == 2) ---
; ◆書き方: 勉強・研究の後。知的な満足感。教える側/教わる側の含みも。
IF TFLAG:82 == 2
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF

;--- 一緒に自習 (TFLAG:82 == 3) ---
; ◆書き方: 静かに並んで勉強した後。穏やかで短い一言が合う。
IF TFLAG:82 == 3
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF

;--- 生活系 (TFLAG:82 == 4) ---
; ◆書き方: 家事を一緒に手伝った後。家庭的な温かさと、日常の幸福感。
IF TFLAG:82 == 4
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF"""

    new_club = """@KOJO_CLUB_K62
;--- 運動系 (TFLAG:82 == 0) ---
; ◆書き方: 一緒に汗を流した直後。爽快感と、運動の得意・不得意なりの素が出る。活動の感想＋一緒だったことへの反応の二層で書くと厚くなる。
; ◆書き方（共通）: 活動そのものの感想に、主人公と一緒だったことへの反応を重ねると厚くなる。専門（自分の部活）かどうかは CSTR:25 と種別の対応で自前判定する。
IF TFLAG:82 == 0
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「はぁ、はぁ……っ。お、おまえが誘うから付き合ったけど、運動系はきついぞ弟くん……」
ELSEIF A == 1
PRINTFORMW 「汗びっしょりじゃないか……ほら、弟くんが隣にいるから、最後まで走りきれたんだぞ」
ELSE
PRINTFORMW 「足が重い……少しだけ肩を貸してくれ。おまえとこうして体を動かすのも、悪くはないけどな♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ぜぇ、はぁ……こ、これくらい造作もないさ。堕天使の筋力を侮るなよ……水くれ」
ELSEIF A == 1
PRINTFORMW 「運動部は体力の消耗が激しいな……。次は日陰で休ませてくれよ、弟くん」
ELSE
PRINTFORMW 「くそ、息が上がった……！　おまえ、よくそんなに涼しい顔で走れるな」
ENDIF
ENDIF
ENDIF

;--- 表現系 (TFLAG:82 == 1) ---
; ◆書き方: 歌・演奏・演技など表現活動の後。芸術肌の感想と、一緒に磨いた充実感。
IF TFLAG:82 == 1
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、どうだ弟くん。ボクの本気の演奏、魂まで震えただろう？　次は一緒に音を合わせるぞ♪」
ELSEIF A == 1
PRINTFORMW 「今日はやけに指が回るな……おまえが聴いてくれているから、調子に乗っちまうのかもな☆」
ELSE
PRINTFORMW 「いい響きだ。ひとりで弾く音も好きだが、おまえが隣で聴いてくれる時間は特別だよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ！　見よ、これが軽音部副部長のロックン・ロールだ！　もっと痺れていいんだぞ」
ELSEIF A == 1
PRINTFORMW 「表現とは魂の叫びなのだ。おまえも今日ので、少しは音楽の真髄に触れられたな？」
ELSE
PRINTFORMW 「ふぅ、悪くない手応えだ。次の曲のフレーズ、おまえにも感想を聞かせてやるからな」
ENDIF
ENDIF
ENDIF

;--- 知識系 (TFLAG:82 == 2) ---
; ◆書き方: 勉強・研究の後。知的な満足感。教える側/教わる側の含みも。
IF TFLAG:82 == 2
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「ふふん、分からないところがあったら遠慮なく聞け。せっかくおまえと並んで調べるんだからな」
ELSEIF A == 1
PRINTFORMW 「おまえの視点は意外と鋭いな。……よし、次の資料もお姉ちゃんと一緒に読み解くぞ」
ELSE
PRINTFORMW 「頭を使った後は少し眠くなるな……弟くん、もう少しだけこうして話していてくれ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ、知識とは即ち魔道書の解読なり！　おまえも少しは賢くなった顔をしているな」
ELSEIF A == 1
PRINTFORMW 「この分野は中々奥深い……。ほら、そこを書き留めておけよ、弟くん」
ELSE
PRINTFORMW 「ふぅ、目を通しすぎたか。おまえの質問にもちゃんと答えてやったぞ」
ENDIF
ENDIF
ENDIF

;--- 一緒に自習 (TFLAG:82 == 3) ---
; ◆書き方: 静かに並んで勉強した後。穏やかで短い一言が合う。
IF TFLAG:82 == 3
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「静かに並んで机に向かうのも落ち着くな……。弟くんが隣だと、集中が続くよ」
ELSEIF A == 1
PRINTFORMW 「よし、今日の分は片付いた。おまえも頑張ったな、偉い偉い♪」
ELSE
PRINTFORMW 「……ん、ちょっと息抜きだ。このまま帰る前に、少しだけ寄り道しないか？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「黙々と進めれば案外早く終わるものだ。……おまえもちゃんとおとなしくしてたな」
ELSEIF A == 1
PRINTFORMW 「ふぅ、一段落ついたか。さて、この後は少し息抜きをしても罰は当たらんだろう」
ELSE
PRINTFORMW 「ひとりより隣の机に誰かいる方が、ペンも進む気がしたな」
ENDIF
ENDIF
ENDIF

;--- 生活系 (TFLAG:82 == 4) ---
; ◆書き方: 家事を一緒に手伝った後。家庭的な温かさと、日常の幸福感。
IF TFLAG:82 == 4
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「えへへ、おまえと台所や掃除を分け合うの、なんだか本当のきょうだい……それ以上みたいだな♪」
ELSEIF A == 1
PRINTFORMW 「お姉ちゃんに任せろと言ったのに、弟くんの方が手際がいいな……。次は負けないぞ」
ELSE
PRINTFORMW 「片付くと気持ちいいものだな。ほら、一緒にお茶でも淹れて休もうぜ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「家事くらい堕天使の指先ひとつで片付く……と言いたいところだが、おまえに手伝われて助かったよ」
ELSEIF A == 1
PRINTFORMW 「よし、これで部屋も綺麗になったな。……ま、たまにはこういうのも悪くないさ」
ELSE
PRINTFORMW 「雑巾がけも意外と骨が折れるな。おまえ、ちゃんと角まで拭いたか？」
ENDIF
ENDIF
ENDIF"""

    text = replace_exact(text, old_club, new_club, "KOJO_CLUB_K62")

    # =========================================================
    # Part 6: PASSIVEMODE / REVMODE (8 functions, 72 slots, remove RETURN 0 guards)
    # =========================================================
    old_part6 = """@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=反応種別） ---
; ▼ ARG:1（プレイヤーのリアクション種別）: 0=キス 1=クンニ 2=フェラする 3=胸愛撫
;   4=消極的にやる 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり。
;   ARG は彼女が実行するコマンド番号（通常口上 _COM と同じ番号体系）。
; ◆書き方: パートナーターンで彼女が攻める側の台詞。通常口上と主客が逆になる点に注意。宣言・誘い・主導の楽しさが軸。
RETURN 0
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・PASSIVEPHASE（ARG=PREVCOM / ARG:1=彼女の誘い内容） ---
; ▼ ARG:1 は彼女の「誘い」の内容番号（本体 @PASSIVE_NAME）: 0=何もしない 1=臍を舐める
;   2=背中を舐める 3=首筋を舐める 4=耳を舐める 5=乳首を舐める 6=前から抱きつく
;   7=後ろから抱きつく 8=バードキス 9=ソフトキス 10=ディープキス 11=目元を舐める
;   12=頭を撫でる 13=膝枕をしてもらう 14=膝枕される 15=愛を囁く 16=擽る 17=寄り添う
;   18=指フェラ 19=指フェラさせられる 20=髪に顔を埋める 21=微笑む 22=談笑する 23=視姦
;   24=尻を撫でる 25=太ももを撫でる 29=デート 30=押し倒される 31=玉揉み 32=竿扱き
;   33=玉含み 34=フェラチオ 35=秘裂なぞり 36=陰核擦り 37=秘裂舐め 38=秘裂舌挿入
;   39=パイズリ 40=性器擦り合い 41=顔面騎乗クンニ 42=顔面騎乗アナル 43=手で愛撫させる
;   44=胸を揉ませる 45=胸を舌で愛撫させる 46=ぱふぱふ 47=騎乗位（26-28 は欠番）。
;   ※旧注釈の「ARG:1=反応種別」は誤り。反応種別は ACTIVEPHASE 側の ARG:1 のこと。
;   ARG（PREVCOM）は、直前にプレイヤーが実行したコマンド番号。
; ◆書き方: パートナーターンで彼女が受ける側の台詞。主人公の行為への反応。ARG:1 は受け方の書き分けに使う。
RETURN 0
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・地の文（個別地の文。台詞ではなく描写文を書く） ---
; ▼ キーは口上版 ACTIVEPHASE と同じ（ARG=彼女の実行コマンド / ARG:1=反応種別 0-8）。
; ◆書き方: 台詞ではなく三人称の描写文。攻める彼女の仕草・表情を彼女らしく書く。
RETURN 0
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・地の文（受け側フェーズ） ---
; ▼ ARG:1 は彼女の誘い内容番号（口上版 PASSIVEPHASE の注釈の一覧を参照）。
; ◆書き方: 台詞ではなく三人称の描写文。受ける彼女の反応の描写。
RETURN 0
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=反応種別） ---
; ▼ ARG:1（プレイヤーのリアクション種別）: 0=キス 1=クンニ 2=フェラする 3=胸愛撫
;   4=消極的にやる 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり。
;   ARG は彼女が実行するコマンド番号（通常口上 _COM と同じ番号体系）。
; ◆書き方: リバースモードで彼女が攻める側の台詞。反応コマンドへの応答として、主導権を握る側の余裕や昂りを。
RETURN 0
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・PASSIVEPHASE（ARG=PREVCOM / ARG:1=彼女の行動種別） ---
; ▼ ARG:1 は彼女の行動種別（0-22）: 0=キス 1=手淫 2=フェラチオ 3=クンニする 4=パイズリ
;   5=素股 6=貝あわせ 7=足扱き 8=正常位させる 9=後背位させる 10=対面座位させる
;   11=背面座位させる 12=騎乗位する 13=顔面騎乗クンニ 14=指挿入れ強制 15=顔面騎乗アナル
;   16=胸を揉ませる 17=フェラさせる 18=正常位する 19=後背位する 20=騎乗位させる
;   21=自慰見せつけ 22=自慰強制。ARG（PREVCOM）は直前にプレイヤーが実行したコマンド番号。
; ◆書き方: リバースモードで彼女が受ける側の台詞。通常と立場が入れ替わった状況への戸惑いや昂り。
RETURN 0
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・地の文（個別地の文。台詞ではなく描写文を書く） ---
; ▼ キーは口上版 ACTIVEPHASE と同じ（ARG=彼女の実行コマンド / ARG:1=反応種別 0-8）。
; ◆書き方: 台詞ではなく三人称の描写文。リバースモードで攻める彼女の描写。
RETURN 0
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・地の文（受け側フェーズ） ---
; ▼ ARG:1 は彼女の行動種別 0-22（口上版 PASSIVEPHASE の注釈の一覧を参照）。
; ◆書き方: 台詞ではなく三人称の描写文。リバースモードで受ける彼女の描写。
RETURN 0
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 0"""

    new_part6 = """@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=反応種別） ---
; ▼ ARG:1（プレイヤーのリアクション種別）: 0=キス 1=クンニ 2=フェラする 3=胸愛撫
;   4=消極的にやる 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり。
;   ARG は彼女が実行するコマンド番号（通常口上 _COM と同じ番号体系）。
; ◆書き方: パートナーターンで彼女が攻める側の台詞。通常口上と主客が逆になる点に注意。宣言・誘い・主導の楽しさが軸。
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、どうした弟くん？　お姉ちゃんの指先に身を委ねていればいいのだ♪」
ELSEIF A == 1
PRINTFORMW 「そんなに硬くなるなよ。嫌なら無理はしないから、顔を見せてくれ」
ELSE
PRINTFORMW 「ふふん、遠慮はいらんぞ。ボクのペースでゆっくりほぐしてやろう」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「ほほう、随分といい反応を返すじゃないか。よし、もっと可愛がってやるぞ弟くん☆」
ELSEIF A == 1
PRINTFORMW 「そうそう、素直に応えてくれると張り合いがあるな♪　続けようか」
ELSE
PRINTFORMW 「フハハ、堕天使の手にかかるのを待っていた顔だな！　期待に応えてやるさ」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「お姉ちゃんに任せておけ。嫌なことはしないから、そのまま楽にしろよ弟くん♪」
ELSEIF A == 1
PRINTFORMW 「おまえがどう応えてくれるか、ちゃんと見ているからな。ほら、返事は？」
ELSE
PRINTFORMW 「ククク、主導権はボクにあるのだ。……無理そうならすぐ言えよ、弟くん」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「よし、今回はボクから仕掛ける番だ！　覚悟はできているか、弟くん？」
ELSEIF A == 1
PRINTFORMW 「黙っていたら分からんぞ。おまえの反応を見て次を決めてやるからな」
ELSE
PRINTFORMW 「ふふん、堕天使の気まぐれに付き合ってもらうさ。嫌なら止めてやるから安心しろ」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・PASSIVEPHASE（ARG=PREVCOM / ARG:1=彼女の誘い内容） ---
; ▼ ARG:1 は彼女の「誘い」の内容番号（本体 @PASSIVE_NAME）: 0=何もしない 1=臍を舐める
;   2=背中を舐める 3=首筋を舐める 4=耳を舐める 5=乳首を舐める 6=前から抱きつく
;   7=後ろから抱きつく 8=バードキス 9=ソフトキス 10=ディープキス 11=目元を舐める
;   12=頭を撫でる 13=膝枕をしてもらう 14=膝枕される 15=愛を囁く 16=擽る 17=寄り添う
;   18=指フェラ 19=指フェラさせられる 20=髪に顔を埋める 21=微笑む 22=談笑する 23=視姦
;   24=尻を撫でる 25=太ももを撫でる 29=デート 30=押し倒される 31=玉揉み 32=竿扱き
;   33=玉含み 34=フェラチオ 35=秘裂なぞり 36=陰核擦り 37=秘裂舐め 38=秘裂舌挿入
;   39=パイズリ 40=性器擦り合い 41=顔面騎乗クンニ 42=顔面騎乗アナル 43=手で愛撫させる
;   44=胸を揉ませる 45=胸を舌で愛撫させる 46=ぱふぱふ 47=騎乗位（26-28 は欠番）。
;   ※旧注釈の「ARG:1=反応種別」は誤り。反応種別は ACTIVEPHASE 側の ARG:1 のこと。
;   ARG（PREVCOM）は、直前にプレイヤーが実行したコマンド番号。
; ◆書き方: パートナーターンで彼女が受ける側の台詞。主人公の行為への反応。ARG:1 は受け方の書き分けに使う。
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4
A = RAND:3
IF A == 0
PRINTFORMW 「ひゃっ……くすぐったいぞ、弟くん。こっちから誘ったのに調子が狂うじゃないか」
ELSEIF A == 1
PRINTFORMW 「んっ……まあ、おまえが優しく触れるなら、このまま預けてやってもいいぞ」
ELSE
PRINTFORMW 「そんなにじっと見ながら触るな……。ほら、続きはどうするんだ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「あ……そういう誘い方、ずるいぞおまえ。お姉ちゃんの心拍が読まれるだろう」
ELSEIF A == 1
PRINTFORMW 「んんっ……いいぞ、そのまま続けてくれ。おまえの好きにしていいからな♪」
ELSE
PRINTFORMW 「くそ、ボクから仕掛けるつもりだったのに……弟くんのペースに呑まれそうだな」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「えへへ、こうして弟くんに構ってもらえるの、実はずっと待ってたんだぞ♪」
ELSEIF A == 1
PRINTFORMW 「おまえがそう来るなら、ボクだって逃げないさ。ほら、もっと近くへ来い」
ELSE
PRINTFORMW 「ん……安心するな。弟くんの手は、いつもあったかいからな」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おっ……そう来るか、弟くん。ならボクも応えてやらんとな」
ELSEIF A == 1
PRINTFORMW 「焦らず進めろよ。嫌な時はちゃんと止めるからな」
ELSE
PRINTFORMW 「ふふん、意外と積極的だな。まあ、悪くない気分さ」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・地の文（個別地の文。台詞ではなく描写文を書く） ---
; ▼ キーは口上版 ACTIVEPHASE と同じ（ARG=彼女の実行コマンド / ARG:1=反応種別 0-8）。
; ◆書き方: 台詞ではなく三人称の描写文。攻める彼女の仕草・表情を彼女らしく書く。
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは得意げに片目を細め、%CALLNAME:PLAYER%の反応を確かめながら距離を詰めていく。
\tELSEIF A == 1
\t\tPRINTFORMW すずは姉ぶった余裕を見せつつ、%CALLNAME:PLAYER%が応じるのを待ってから指先を動かす。
\tELSE
\t\tPRINTFORMW すずは不敵に笑いながら顔を覗き込み、%CALLNAME:PLAYER%の様子に合わせてペースを計る。
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは%CALLNAME:PLAYER%の返事に小さく頷くと、いたずらっぽく笑って次の動きへ移る。
\tELSEIF A == 1
\t\tPRINTFORMW すずは堂々と振る舞いながらも、%CALLNAME:PLAYER%の顔色を窺うように慎重に場を進める。
\tELSE
\t\tPRINTFORMW すずは口元を緩めたまま%CALLNAME:PLAYER%に向き直り、返事を待ってから続きを促す。
\tENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- パートナーターン・地の文（受け側フェーズ） ---
; ▼ ARG:1 は彼女の誘い内容番号（口上版 PASSIVEPHASE の注釈の一覧を参照）。
; ◆書き方: 台詞ではなく三人称の描写文。受ける彼女の反応の描写。
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは一瞬だけ肩をすくめた後、%CALLNAME:PLAYER%の顔を見て小さく息を吐き力を抜く。
\tELSEIF A == 1
\t\tPRINTFORMW すずは頬を赤らめて視線を逸らしつつ、%CALLNAME:PLAYER%の誘いに応えて身を寄せる。
\tELSE
\t\tPRINTFORMW すずは強がった笑みを崩さぬまま、%CALLNAME:PLAYER%の手を確かめるように受け止める。
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは落ち着かないように髪を指先でいじりながら、%CALLNAME:PLAYER%に体を預ける。
\tELSEIF A == 1
\t\tPRINTFORMW すずは目を細めて%CALLNAME:PLAYER%を見つめ、安堵した様子でその場の空気を受け入れる。
\tELSE
\t\tPRINTFORMW すずはわずかに照れた表情のまま頷き、%CALLNAME:PLAYER%のペースに身を委ねる。
\tENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・ACTIVEPHASE（ARG=SELECTCOM / ARG:1=反応種別） ---
; ▼ ARG:1（プレイヤーのリアクション種別）: 0=キス 1=クンニ 2=フェラする 3=胸愛撫
;   4=消極的にやる 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり。
;   ARG は彼女が実行するコマンド番号（通常口上 _COM と同じ番号体系）。
; ◆書き方: リバースモードで彼女が攻める側の台詞。反応コマンドへの応答として、主導権を握る側の余裕や昂りを。
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4\t; 反応種別 0-4 側（0=キス 1=クンニ 2=フェラする 3=胸愛撫 4=消極的にやる）。ELSE 側は 5=積極的にやる 6=快感に耐える 7=快感を受け入れる 8=おねだり
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、立場逆転だな弟くん。今はボクがおまえを導く番だ、大人しくしていろ」
ELSEIF A == 1
PRINTFORMW 「まだ様子見か？　焦るな、おまえの息に合わせてゆっくり進めてやるさ」
ELSE
PRINTFORMW 「ふふん、照れて固くなっているのか？　大丈夫、お姉ちゃんがちゃんと見てやるぞ」
ENDIF
ELSE\t; 反応: 積極寄り
A = RAND:3
IF A == 0
PRINTFORMW 「ほほう、いい反応じゃないか！　その調子でボクに身を任せるといい♪」
ELSEIF A == 1
PRINTFORMW 「目が何かを欲しがっているな弟くん。望みがあるなら素直に言ってみろよ」
ELSE
PRINTFORMW 「フハハ！　そんなに積極的なら、今日はボクが最後まで主導してやるさ☆」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「今の声、しっかり聞き届けたぞ。弟くんが無理をしていないか、お姉ちゃんは分かるからな」
ELSEIF A == 1
PRINTFORMW 「主導権はボクのものだが、おまえの気持ちもちゃんと聞くさ。ほら、次はどうしたい？」
ELSE
PRINTFORMW 「ククク、おまえをこうしてリードできるのは悪くないな♪　続けようか、弟くん」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「この流れはボクが仕切らせてもらうぞ。おまえは返事だけ返していればいい」
ELSEIF A == 1
PRINTFORMW 「無理に強がるなよ。嫌なことがあれば止めてやるから、正直に言うんだ」
ELSE
PRINTFORMW 「フハハ、闇の支配者はボクなのだ！　……っと、おまえの調子も見ながら進むさ」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・PASSIVEPHASE（ARG=PREVCOM / ARG:1=彼女の行動種別） ---
; ▼ ARG:1 は彼女の行動種別（0-22）: 0=キス 1=手淫 2=フェラチオ 3=クンニする 4=パイズリ
;   5=素股 6=貝あわせ 7=足扱き 8=正常位させる 9=後背位させる 10=対面座位させる
;   11=背面座位させる 12=騎乗位する 13=顔面騎乗クンニ 14=指挿入れ強制 15=顔面騎乗アナル
;   16=胸を揉ませる 17=フェラさせる 18=正常位する 19=後背位する 20=騎乗位させる
;   21=自慰見せつけ 22=自慰強制。ARG（PREVCOM）は直前にプレイヤーが実行したコマンド番号。
; ◆書き方: リバースモードで彼女が受ける側の台詞。通常と立場が入れ替わった状況への戸惑いや昂り。
SELECTCASE ARG
CASE 0
; 愛撫
IF ARG:1 <= 4
A = RAND:3
IF A == 0
PRINTFORMW 「むぅ……おまえのペースに乗せられるのは何だか落ち着かないな。だが嫌な時は止めるぞ」
ELSEIF A == 1
PRINTFORMW 「ゆ、ゆっくり行けよ弟くん。ボクの顔色を見ながら進めるんだぞ」
ELSE
PRINTFORMW 「主導を握られてやるのも悪くはないが……あまり調子に乗るなよ？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「おっ……今日は随分と思い切りがいいな。ならボクも素直に応えてやろう♪」
ELSEIF A == 1
PRINTFORMW 「そんなに力まなくていい。ボクはここにいるんだ、落ち着いて来いよ弟くん」
ELSE
PRINTFORMW 「フハハ、その気迫は悪くない☆　ただし無茶はするなよ」
ENDIF
ENDIF
CASEELSE
; その他コマンド全般
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「弟くんに委ねるのは、ちょっと照れるけど悪くない気分だな……。ほら、続けていいぞ」
ELSEIF A == 1
PRINTFORMW 「そんな真剣な顔でこちらの様子を窺うなよ。……大丈夫だ、安心して進めろ」
ELSE
PRINTFORMW 「立場が変わると新鮮だな。嫌なら合図するから、おまえの思うようにやってみろ♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「受け身に回るのは柄じゃないんだがな……。まあ、今だけはおまえに任せてやろう」
ELSEIF A == 1
PRINTFORMW 「おまえが仕掛ける番か。……変なことはするなよ、見ているからな」
ELSE
PRINTFORMW 「ククク、お手並み拝見といくか。無理そうならすぐ替わるからな」
ENDIF
ENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・地の文（個別地の文。台詞ではなく描写文を書く） ---
; ▼ キーは口上版 ACTIVEPHASE と同じ（ARG=彼女の実行コマンド / ARG:1=反応種別 0-8）。
; ◆書き方: 台詞ではなく三人称の描写文。リバースモードで攻める彼女の描写。
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは主導権を握った得意げな笑みを浮かべ、%CALLNAME:PLAYER%の反応に合わせて動きを変える。
\tELSEIF A == 1
\t\tPRINTFORMW すずは眼帯の奥の瞳でじっと%CALLNAME:PLAYER%を見つめ、余裕のある手つきで次を促す。
\tELSE
\t\tPRINTFORMW すずは%CALLNAME:PLAYER%が返事をするのを待ってから、楽しげに距離を詰めていく。
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは勝ち気に唇の端を上げ、%CALLNAME:PLAYER%の様子を見ながら自分の調子を保つ。
\tELSEIF A == 1
\t\tPRINTFORMW すずは%CALLNAME:PLAYER%の表情を丁寧に確かめ、息を乱さぬよう気を配りながら続ける。
\tELSE
\t\tPRINTFORMW すずはからかうように目を細め、%CALLNAME:PLAYER%が応じると満足そうに小さく頷く。
\tENDIF
ENDSELECT
RETURN 0

@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K62, ARG, ARG:1
;--- リバースモード・地の文（受け側フェーズ） ---
; ▼ ARG:1 は彼女の行動種別 0-22（口上版 PASSIVEPHASE の注釈の一覧を参照）。
; ◆書き方: 台詞ではなく三人称の描写文。リバースモードで受ける彼女の描写。
SELECTCASE ARG
CASE 0
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは主客が入れ替わった状況に少し戸惑い、%CALLNAME:PLAYER%の顔色を窺いながら身を任せる。
\tELSEIF A == 1
\t\tPRINTFORMW すずは照れ隠しに尊大な言葉を口にしながらも、%CALLNAME:PLAYER%の手が急がないのを確かめている。
\tELSE
\t\tPRINTFORMW すずは小さく息を呑んで姿勢を正し、いつでも合図を出せるよう%CALLNAME:PLAYER%を見つめる。
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは%CALLNAME:PLAYER%の動きに目を瞬かせるが、気遣う様子を見て少しずつ肩の力を抜く。
\tELSEIF A == 1
\t\tPRINTFORMW すずは強がりを崩さぬまま、%CALLNAME:PLAYER%が様子を窺うのに応えて小さく息を吐く。
\tELSE
\t\tPRINTFORMW すずは%CALLNAME:PLAYER%の手をそっと受け止め、まっすぐ目を合わせて自分の気持ちを伝える。
\tENDIF
ENDSELECT
RETURN 0"""

    text = replace_exact(text, old_part6, new_part6, "Part6 PASSIVEMODE/REVMODE")

    # =========================================================
    # Part 7: @KOJO_TAIKI_K62 through @COSTUME_PLAY_SHOW_K62
    # =========================================================
    old_part7 = """@KOJO_TAIKI_K62
; ◆書き方: 待機中の何気ない一言。その子の日常の素が出る場所。疲労側は静かに、無理のない範囲で。
TFLAG:120 = 1\t; 【候補入り申告（SYSTEM の待機チェック用）: 執筆時も冒頭に残すこと】
IF BASE:0 * 4 <= MAXBASE:0\t; 【体力が尽きかけている時】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
; 【通常時（体力が十分な時）】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 押し倒し: COMMON の2箇所から TRYCCALLFORM（個別がなければ共通地の文）
; 関数名に K は付かない: KOJO_PUSH_OVER_{NO}
; TFLAG:48 == 1 は酔い（よっぱウフフ）側の分岐
@KOJO_PUSH_OVER_62
; ※【視点】押し倒すのはキャラ→主人公。主人公が押し倒され、キャラが主人公の服を脱がしていく場面（COMMON @PUSH_OVER の地の文どおり）。キャラが押し倒される側の台詞は誤り。
; ◆書き方: 別れ際に押し倒す積極的な場面。恋慕の発露として書く。酔い（TFLAG:48）側は普段より大胆に。
IF TFLAG:48 == 1\t; 【[よっぱウフフ]】
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ELSE
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF
RETURN 1




;---------------------------------------------------------
; コマンド処理の最後: EVENT_K @KOJO_EVENT_COM（口上OFFでも実行される）
; SELECTCOM で分ける。実質 _COM 口上の補完用。
@KOJO_EVENT_COM_62
; ◆書き方: コマンド後の一言。本口上と重複しない余韻・補足だけを書く。
SELECTCASE SELECTCOM
CASE 0
; ※コマンド0（愛撫）実行後の一言。他のコマンドは CASE を追加して分ける。
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
CASEELSE
; 必要なコマンドだけ CASE を追加する
ENDSELECT
RETURN 1

;---------------------------------------------------------
; コミュニケーション地の文の差し替え: EVENT_K @KOJO_TRAIN_MESSAGE
; 個別がない場合は TFLAG:99 = 0 で共通地の文にフォールバックする設計。
@KOJO_TRAIN_MESSAGE_K62
TFLAG:99 = 0
; ◆書き方: コミュニケーション場面の地の文差し替え。台詞ではなく、彼女らしい仕草・様子の描写文を書く。
; ※冒頭の TFLAG:99 = 0 は未執筆時の保険（共通地の文を出す）。執筆時は、地の文を表示した分岐で
;   TFLAG:99 = 1 にすること（共通地の文との二重表示を防ぐ作法）。
RETURN 0
SELECTCASE SELECTCOM
CASE 300
; ※会話（COM300）など、コミュニケーション系コマンドの地の文差し替え。
\tA = RAND:3
\tIF A == 0
\t\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
TFLAG:99 = 1\t; 個別地の文を出力した
CASEELSE
ENDSELECT
RETURN 0

;---------------------------------------------------------
; カウンター（相手の割り込み行動）時: EVENT_K @COUNTER_KOJO
@COUNTER_KOJO_K62
; ▼状況: 彼女が主導権を握った調教で、主人公が彼女の与える快感に耐えきれず耐力0になった時、
;  逆調教イベントとして呼ばれる（発動条件: 彼女のサドっ気Lv5以上、かつ主人公を射精させた
;  回数1000回以上、または主人公を力尽きさせた回数100回以上）。この直後、主人公に【虜】が付く。
; ◆書き方: 主人公を自分のモノにした瞬間の、主導する側の彼女の台詞。余裕と支配の昂りで書く。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 撮影ビデオを一緒に鑑賞: EVENT_K @LOOK_VIDEO（P:12=鑑賞する撮影回）
@LOOK_VIDEO_KOJO_K62
; ◆書き方: 自分の撮影映像を一緒に見る場面。羞恥が軸。関係性が深いほど開き直りや甘えが混ざる。
; ▼具体: P:12 に、今回一緒に見る撮影回（第1～10回、FLAG:31～40 に対応）が入っている。
;  回ごとに書き分けたい場合は P:12 で分岐できるが、通常は汎用の羞恥反応でよい。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 昼食系の休眠側パス: EVENT_K に受け口（@KOJO_LUNCH）だけがあり、現行コードに呼び出し元はない。
; 実働の昼食口上は CHAR_LUNCH_{n} 系。将来の組み込みに備えた予備として置いてある。
@KOJO_LUNCH_K62
; ◆書き方: 昼食中の何気ない会話。食べ物の好みなど、その子の日常が出る。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 1


@KOJO_LUNCH_EXERCISE_K62
; ◆書き方: 食後の運動での彼女らしい反応。部活口上と差別化し、食後ならではの軽い運動の空気で。
; ▼具体: 食後の運動イベント（LUNCH_EXERCISE_0 / _1 の両方）から呼ばれる実働の口上。
;  SELF_KOJO_ADD の ID 1/2/215/216 とは別系統（あちらは SELF 経由、こちらは運動イベント直通）。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 1


;---------------------------------------------------------
; デート先の存在判定: EVENT_K @DATE_DATE（口上ではなく対応宣言に近い）
; 対応するデート先がある場合に RESULT/RETURN で返す作法。詳細は COMF323 側の判定に合わせる。
@DATE_DATE_K62
; デート出発口上
IF TALENT:85
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; コスチューム表示: EVENT_K @COSTUME_SHOW / @COSTUME_PLAY_SHOW
; 戻り値で排他制御する設計（RESULT == 1 で『表示した』扱い）。
@COSTUME_SHOW_K62
; ◆書き方: 衣装を見せる場面の決め台詞と照れ。衣装の種類は地の文側にある前提で、着た本人の気持ちを。
PRINTFORMW 「」
RETURN 1

@COSTUME_PLAY_SHOW_K62
; ◆書き方: ウフフ時のコスプレ表示。衣装を着たままの色気と照れ。
; ※表示したら RETURN 1 を返すこと（戻り値で共通表示と排他制御される）。
PRINTFORMW 「」
RETURN 1"""

    new_part7 = """@KOJO_TAIKI_K62
; ◆書き方: 待機中の何気ない一言。その子の日常の素が出る場所。疲労側は静かに、無理のない範囲で。
TFLAG:120 = 1\t; 【候補入り申告（SYSTEM の待機チェック用）: 執筆時も冒頭に残すこと】
IF BASE:0 * 4 <= MAXBASE:0\t; 【体力が尽きかけている時】
A = RAND:3
IF A == 0
PRINTFORMW 「ふぅ……ちょっと魔力が枯渇気味だ。今は静かに休ませてもらうよ……」
ELSEIF A == 1
PRINTFORMW 「すまん弟くん、少し座らせてくれ。低血圧のせいか、立っているのも重くてな……」
ELSE
PRINTFORMW 「ん……眠くなってきた。しばらく目を閉じてるから、用がなければ放っておいてくれ」
ENDIF
ELSE
; 【通常時（体力が十分な時）】
A = RAND:3
IF A == 0
PRINTFORMW 「暇だな、弟くん。新しいベースラインでも考えてやろうか？　ほら、隣が空いているぞ」
ELSEIF A == 1
PRINTFORMW 「ククク、魂が退屈に飢えているぞ……。どこか面白い場所へでも連れて行けよ」
ELSE
PRINTFORMW 「今のボクは絶好調なのだ☆　お姉ちゃんに構ってほしいなら、いつでも相手をしてやるさ♪」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 押し倒し: COMMON の2箇所から TRYCCALLFORM（個別がなければ共通地の文）
; 関数名に K は付かない: KOJO_PUSH_OVER_{NO}
; TFLAG:48 == 1 は酔い（よっぱウフフ）側の分岐
@KOJO_PUSH_OVER_62
; ※【視点】押し倒すのはキャラ→主人公。主人公が押し倒され、キャラが主人公の服を脱がしていく場面（COMMON @PUSH_OVER の地の文どおり）。キャラが押し倒される側の台詞は誤り。
; ◆書き方: 別れ際に押し倒す積極的な場面。恋慕の発露として書く。酔い（TFLAG:48）側は普段より大胆に。
IF TFLAG:48 == 1\t; 【[よっぱウフフ]】
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「待てよ、弟くん……もう帰るつもりか？　酔いのせいなんかじゃない、お姉ちゃんはまだ足りないんだよ」
ELSEIF A == 1
PRINTFORMW 「ククク、逃がすと思うなよ。今夜はボクから抱きすくめてやる……。嫌なら断ってもいいけどな」
ELSE
PRINTFORMW 「ほら、じっとしていろ……。おまえのシャツくらい、ボクが脱がせてやるからさ♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「まっ、て……行かないでくれよ。ちょっと酔ったせいか、ひとりにされたくないんだ」
ELSEIF A == 1
PRINTFORMW 「おまえを帰したくない気分なのだ……。ほら、断らないならこっちへ来い」
ELSE
PRINTFORMW 「むぅ……顔が熱いな。お姉ちゃんのわがままに、もう少しだけ付き合っていけよ」
ENDIF
ENDIF
ELSE
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「帰る前に少しだけ付き合え、弟くん。……おまえをそのまま帰したくなくなったのだ」
ELSEIF A == 1
PRINTFORMW 「ククク、今日はボクが主導してやるさ。服は邪魔だから、ボクが脱がせてやるよ♪」
ELSE
PRINTFORMW 「別れ際くらい、素直に甘えさせろよな。ほら、嫌でなければこのまま付き合え」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ちょっと待て。まだ用が済んでいないのだ……。おまえの返事次第だが、引き留めるぞ」
ELSEIF A == 1
PRINTFORMW 「どうした、そんなに驚くことはないだろう？　嫌なら離れてやるから、落ち着け」
ELSE
PRINTFORMW 「フハハ、闇の契約はまだ終わらんぞ！　……もう少しだけ、ボクの相手をしていけよ」
ENDIF
ENDIF
ENDIF
RETURN 1




;---------------------------------------------------------
; コマンド処理の最後: EVENT_K @KOJO_EVENT_COM（口上OFFでも実行される）
; SELECTCOM で分ける。実質 _COM 口上の補完用。
@KOJO_EVENT_COM_62
; ◆書き方: コマンド後の一言。本口上と重複しない余韻・補足だけを書く。
SELECTCASE SELECTCOM
CASE 0
; ※コマンド0（愛撫）実行後の一言。他のコマンドは CASE を追加して分ける。
A = RAND:3
IF A == 0
PRINTFORMW 「……ふぅ。そんなにじっくり触られると、落ち着くまで少し時間がかかるぞ」
ELSEIF A == 1
PRINTFORMW 「な、何を見ているんだよ。……ボクは平気だから、そんな顔をするな」
ELSE
PRINTFORMW 「くそ、まだ指先の熱が残ってる気がする……。次はどうするつもりだ」
ENDIF
CASEELSE
; 必要なコマンドだけ CASE を追加する
ENDSELECT
RETURN 1

;---------------------------------------------------------
; コミュニケーション地の文の差し替え: EVENT_K @KOJO_TRAIN_MESSAGE
; 個別がない場合は TFLAG:99 = 0 で共通地の文にフォールバックする設計。
@KOJO_TRAIN_MESSAGE_K62
TFLAG:99 = 0
; ◆書き方: コミュニケーション場面の地の文差し替え。台詞ではなく、彼女らしい仕草・様子の描写文を書く。
; ※冒頭の TFLAG:99 = 0 は未執筆時の保険（共通地の文を出す）。執筆時は、地の文を表示した分岐で
;   TFLAG:99 = 1 にすること（共通地の文との二重表示を防ぐ作法）。
SELECTCASE SELECTCOM
CASE 300
; ※会話（COM300）など、コミュニケーション系コマンドの地の文差し替え。
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW すずは眼帯に触れる仕草を見せながら、尊大な言い回しで%CALLNAME:PLAYER%の話に相槌を打っている。
\tELSEIF A == 1
\t\tPRINTFORMW すずは中二病めいた軽口を挟みつつも、%CALLNAME:PLAYER%の言葉に真剣に耳を傾けている。
\tELSE
\t\tPRINTFORMW すずは腕を組んでお姉ちゃんぶってみせるが、時折口元が緩んで楽しそうだ。
\tENDIF
TFLAG:99 = 1\t; 個別地の文を出力した
CASEELSE
ENDSELECT
RETURN 0

;---------------------------------------------------------
; カウンター（相手の割り込み行動）時: EVENT_K @COUNTER_KOJO
@COUNTER_KOJO_K62
; ▼状況: 彼女が主導権を握った調教で、主人公が彼女の与える快感に耐えきれず耐力0になった時、
;  逆調教イベントとして呼ばれる（発動条件: 彼女のサドっ気Lv5以上、かつ主人公を射精させた
;  回数1000回以上、または主人公を力尽きさせた回数100回以上）。この直後、主人公に【虜】が付く。
; ◆書き方: 主人公を自分のモノにした瞬間の、主導する側の彼女の台詞。余裕と支配の昂りで書く。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「ククク……もう限界か、弟くん。おまえの心も体も、今日からはこの堕天使のモノだ♪」
ELSEIF A == 1
PRINTFORMW 「ほら、息を整えろ。……お姉ちゃんに完全に堕ちたな？　逃がしてはやらないぞ☆」
ELSE
PRINTFORMW 「勝負あり、だな。でも頑張った褒美に、今はゆっくり休ませてやるよ弟くん」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ！　見ろ、とうとう膝を折ったな！　今日から貴様はボクの忠実な下僕だ」
ELSEIF A == 1
PRINTFORMW 「どうだ、これが闇の支配者の力だ！　……ほら、水を飲んでまずは呼吸を戻せ」
ELSE
PRINTFORMW 「ククク、呆気ない幕切れだったな。回復したらまた相手をしてやるから覚悟しろよ」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 撮影ビデオを一緒に鑑賞: EVENT_K @LOOK_VIDEO（P:12=鑑賞する撮影回）
@LOOK_VIDEO_KOJO_K62
; ◆書き方: 自分の撮影映像を一緒に見る場面。羞恥が軸。関係性が深いほど開き直りや甘えが混ざる。
; ▼具体: P:12 に、今回一緒に見る撮影回（第1～10回、FLAG:31～40 に対応）が入っている。
;  回ごとに書き分けたい場合は P:12 で分岐できるが、通常は汎用の羞恥反応でよい。
IF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「うわっ、やめろぉ……っ！　そんなの自分で見てたら、顔から火が出るだろうが！」
ELSEIF A == 1
PRINTFORMW 「恥ずかしいから早送りしろ……否、待ってくれ。おまえが隣でニヤニヤするなよ」
ELSE
PRINTFORMW 「くそ、映像だと声まで丸聞こえだな……。でも、おまえだけの秘密にしてくれよ♪」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ひっ……な、何だこれ！？　映っているのはボクじゃない、魔界の幻影だ！」
ELSEIF A == 1
PRINTFORMW 「頼む、今すぐ止めてくれ！　こんな恥ずかしい映像を一緒に観賞する趣味はないぞ！」
ELSE
PRINTFORMW 「笑うなあっ！　撮られた時は勢いだったのに、見返すのは別問題だろうが！」
ENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; 昼食系の休眠側パス: EVENT_K に受け口（@KOJO_LUNCH）だけがあり、現行コードに呼び出し元はない。
; 実働の昼食口上は CHAR_LUNCH_{n} 系。将来の組み込みに備えた予備として置いてある。
@KOJO_LUNCH_K62
; ◆書き方: 昼食中の何気ない会話。食べ物の好みなど、その子の日常が出る。
IF CFLAG:2 <= -100
A = RAND:3
IF A == 0
PRINTFORMW 「ひとりにしてくれ。おまえと向かい合って飯を食う気分じゃないんだ」
ELSEIF A == 1
PRINTFORMW 「話しかけるな。今は飯の味がしなくなるからな」
ELSE
PRINTFORMW 「勝手に食ってろよ。ボクは別の場所で食べる」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【[恋人] / [恋慕]】
A = RAND:3
IF A == 0
PRINTFORMW 「えへへ、弟くんと食べる昼飯はいちばん美味いな♪　ほら、ゆっくり食べろよ」
ELSEIF A == 1
PRINTFORMW 「ちゃんと野菜も食べてるか？　好き嫌いは許さないぞ、お姉ちゃんが監視しているからな」
ELSE
PRINTFORMW 「食後は少し休憩しようぜ。昼休みはまだ時間があるからな」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、午後の演奏に備えて魔力を補給しておくか。……おまえもちゃんと食えよ」
ELSEIF A == 1
PRINTFORMW 「どうだ、美味いか？　腹が減っては戦もライブもできんからな」
ELSE
PRINTFORMW 「食べ終わったら戻るとするか。午後の授業で居眠りするなよ、弟くん」
ENDIF
ENDIF
RETURN 1


@KOJO_LUNCH_EXERCISE_K62
; ◆書き方: 食後の運動での彼女らしい反応。部活口上と差別化し、食後ならではの軽い運動の空気で。
; ▼具体: 食後の運動イベント（LUNCH_EXERCISE_0 / _1 の両方）から呼ばれる実働の口上。
;  SELF_KOJO_ADD の ID 1/2/215/216 とは別系統（あちらは SELF 経由、こちらは運動イベント直通）。
IF TFLAG:13 == 2
IF TALENT:153 || TALENT:85
A = RAND:3
IF A == 0
PRINTFORMW 「……弟くんは帰っちまったか。なのに、ボクの胸がまだこんなに熱いんだ……」
ELSEIF A == 1
PRINTFORMW 「くそ、おまえのことを思い出すと指が止まらない……。午後には切り替えないとな」
ELSE
PRINTFORMW 「はぁ……ひとりで落ち着かせないと。おまえのせいだぞ、弟くん……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「誰もいなくなったと思ったら、妙に熱が引かないな……。深呼吸しないとな」
ELSEIF A == 1
PRINTFORMW 「なんだよこれ……疲れているはずなのに、気持ちがざわついて仕方がない」
ELSE
PRINTFORMW 「よし、頭を冷やそう。午後の前にはいつもの堕天使に戻らないとな……」
ENDIF
ENDIF
ELSEIF TFLAG:13 == 216
IF TALENT:153 || TALENT:85
A = RAND:3
IF A == 0
PRINTFORMW 「ちょっと待て、このまま帰すと思ったか？　お姉ちゃんはまだ満たされていないのだ♪」
ELSEIF A == 1
PRINTFORMW 「ククク、逃がさないぞ弟くん。ほら、もう少しだけボクに付き合っていけよ」
ELSE
PRINTFORMW 「ボクから呼び止めるの、そんなに意外か？　おまえとまだ離れたくなかっただけさ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「待てよ。……なんだ、帰る前に少しだけ付き合っていけ。まだ落ち着かないんだ」
ELSEIF A == 1
PRINTFORMW 「お姉ちゃんの引き留めに逆らえると思うなよ？　ほんの少しでいいから、こっちへ来い」
ELSE
PRINTFORMW 「くそ……自分でも柄じゃないと思うが、今はひとりになりたくないんだ」
ENDIF
ENDIF
ELSEIF CFLAG:2 <= -100
A = RAND:3
IF A == 0
PRINTFORMW 「……終わったならさっさと消えろ。おまえの顔など、これ以上見たくない」
ELSEIF A == 1
PRINTFORMW 「こんなことをされて、平気な顔で午後に戻れると思うなよ……っ」
ELSE
PRINTFORMW 「勝手な真似ばかりしやがって……。触れられた場所が気持ち悪い」
ENDIF
ELSEIF TALENT:152
IF TALENT:153 || TALENT:85
A = RAND:3
IF A == 0
PRINTFORMW 「ふぅ……昼休みからこんなに動いたら、午後が眠くなりそうだな。おまえはどうだ、弟くん？」
ELSEIF A == 1
PRINTFORMW 「あはは、つい張り切りすぎたかもな。でもおまえとだから、いい汗をかいた気分だ♪」
ELSE
PRINTFORMW 「もう少しだけ休んでから教室へ戻ろうぜ。お姉ちゃんに寄り添っていてくれ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「はぁ、食後にここまで動くとさすがに息が切れるな。少し水を飲もう」
ELSEIF A == 1
PRINTFORMW 「これだけ発散すれば午後も戦えるな……たぶん、な。休むぞ」
ELSE
PRINTFORMW 「よし、一息ついたな。着崩れを直したら戻るとするか」
ENDIF
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「もう終わりか……？　急に始めるから、まだ頭が追いついていないんだが」
ELSEIF A == 1
PRINTFORMW 「おまえな……こういうことはちゃんと先に声をかけろよ。びっくりしただろうが」
ELSE
PRINTFORMW 「はぁ……なんだか気が晴れないな。午後まで引きずりそうだ」
ENDIF
ENDIF
RETURN 1


;---------------------------------------------------------
; デート先の存在判定: EVENT_K @DATE_DATE（口上ではなく対応宣言に近い）
; 対応するデート先がある場合に RESULT/RETURN で返す作法。詳細は COMF323 側の判定に合わせる。
@DATE_DATE_K62
; デート出発口上
IF TALENT:85
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「待ったか、弟くん？　ふふん、今日のお姉ちゃんは万全だぞ。ほら、一緒に行くぞ♪」
\tELSEIF A == 1
\t\tPRINTFORMW 「ククク、闇のデート日和だな☆　おまえが隣にいるなら、どこへ行っても楽しいさ」
\tELSE
\t\tPRINTFORMW 「忘れ物はないな？　よし、なら手をつないで出発しようぜ、弟くん♪」
\tENDIF
ELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「準備はできたぞ。さあ、ボクを退屈させない場所へ案内してもらおうか」
\tELSEIF A == 1
\t\tPRINTFORMW 「お出かけの護衛に堕天使を呼ぶとは見所があるな。ほら、遅れるなよ弟くん」
\tELSE
\t\tPRINTFORMW 「天気も悪くない。さっさと出発して、面白いものでも探しに行こうぜ」
\tENDIF
ENDIF
RETURN 1

;---------------------------------------------------------
; コスチューム表示: EVENT_K @COSTUME_SHOW / @COSTUME_PLAY_SHOW
; 戻り値で排他制御する設計（RESULT == 1 で『表示した』扱い）。
@COSTUME_SHOW_K62
; ◆書き方: 衣装を見せる場面の決め台詞と照れ。衣装の種類は地の文側にある前提で、着た本人の気持ちを。
PRINTFORMW 「ククク、どうだこの姿！　……な、なんだよそんなにじっと見るな、照れるだろ」
RETURN 1

@COSTUME_PLAY_SHOW_K62
; ◆書き方: ウフフ時のコスプレ表示。衣装を着たままの色気と照れ。
; ※表示したら RETURN 1 を返すこと（戻り値で共通表示と排他制御される）。
PRINTFORMW 「ほら、望みどおり着てやったぞ……。そんなに熱心に眺められると、ボクまで変な気分になるだろうが」
RETURN 1"""

    text = replace_exact(text, old_part7, new_part7, "Part7 Dormant Dispatches")

    # =========================================================
    # Part 8: @KOJO_DECK_BATTLE_K62, ARG (57 slots)
    # =========================================================
    old_part8 = """@KOJO_DECK_BATTLE_K62, ARG
; ◆書き方（共通）: パーティ全員に順番に表示される前提。一人称の意気込み・感想に絞り、他メンバーへの言及は避ける（誰が選ばれるか不定なため）。
SELECTCASE ARG

CASE 0
;--- 試合前（意気込み） ---
; ▼ 状況: パーティが発表され、対戦スコアが出る直前。メンバーとしての一言。
; ◆書き方: パーティメンバーとしての意気込み。勝ちへの自信か緊張かはキャラの性格で。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 1
;--- 圧勝 ---
; ▼ 状況: 圧倒的勝利。単発戦・月次・学期末で共通。好感度が大きく上がる結果。
; ◆書き方: 大勝の喜び。好感度が大きく上がる結果に相応しい高揚感。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 2
;--- 勝利 ---
; ▼ 状況: 通常の勝利。単発戦・月次・学期末で共通。
; ◆書き方: 素直な喜びと、パーティを組んだ主人公への信頼。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 3
;--- 惜敗 ---
; ▼ 状況: あと少しで敗れた結果。単発戦・月次・学期末で共通。
; ◆書き方: あと少しだった悔しさ。次への意欲に転化させる。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASE 4
;--- 敗北 ---
; ▼ 状況: 敗北。単発戦・月次・学期末で共通。参加賞のみ。
; ◆書き方: 落胆。主人公を責めるかどうかで関係性の深さが出る。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

CASEELSE
;--- 祝勝会（ARG=5） ---
; ▼ 状況: 勝利後の密室祝勝会。参加は親愛・淫乱系のメンバーが中心。
;   本体の汎用描写の前に入る、本人の誘い・甘えの一言。
; ◆書き方: 勝利の褒美として甘える場面。参加条件が親愛・淫乱系なので大胆でよい。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:76\t; 【淫乱】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF

ENDSELECT"""

    new_part8 = """@KOJO_DECK_BATTLE_K62, ARG
; ◆書き方（共通）: パーティ全員に順番に表示される前提。一人称の意気込み・感想に絞り、他メンバーへの言及は避ける（誰が選ばれるか不定なため）。
SELECTCASE ARG

CASE 0
;--- 試合前（意気込み） ---
; ▼ 状況: パーティが発表され、対戦スコアが出る直前。メンバーとしての一言。
; ◆書き方: パーティメンバーとしての意気込み。勝ちへの自信か緊張かはキャラの性格で。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「弟くんに選ばれた以上、この堕天使が負けるわけにはいかないな♪　行ってくるぞ！」
ELSEIF A == 1
PRINTFORMW 「ボクたちの絆の前に敵はない。おまえが見ていてくれるなら、なおさらだ☆」
ELSE
PRINTFORMW 「心配するな、お姉ちゃんに任せておけ。勝利をおまえに捧げてやるさ」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「よし、出番だな弟くん。このボクを信じて背中を任せてくれ！」
ELSEIF A == 1
PRINTFORMW 「ククク、気合は十分だぞ♪　終わったらちゃんとお姉ちゃんを褒めろよ」
ELSE
PRINTFORMW 「少しだけ緊張もするが……おまえが組んでくれたんだ、全力で行くさ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ！　この翼の折れた堕天使が出陣するからには、勝利は約束されたも同然だ！」
ELSEIF A == 1
PRINTFORMW 「ボクの真価を見せる時が来たようだな。足を引っ張りはしないぞ」
ELSE
PRINTFORMW 「定期戦か。悪くない舞台だ、ボクの力を見せてやるとしよう」
ENDIF
ENDIF

CASE 1
;--- 圧勝 ---
; ▼ 状況: 圧倒的勝利。単発戦・月次・学期末で共通。好感度が大きく上がる結果。
; ◆書き方: 大勝の喜び。好感度が大きく上がる結果に相応しい高揚感。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ、完膚なきまでの圧勝だ！　弟くん、ボクたちの力は本物だったな♪」
ELSEIF A == 1
PRINTFORMW 「最高に気持ちいい勝ち方だ☆　おまえとだからここまで振り切れたんだろうな」
ELSE
PRINTFORMW 「見たか弟くん！　お姉ちゃんの誇りにかけて、一番の勝利を持ち帰ったぞ♪」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「大勝利だぞ弟くん！　おまえの采配も冴えていたな、さすがボクの見込んだ男だ☆」
ELSEIF A == 1
PRINTFORMW 「ククク、圧倒的すぎて笑いが止まらん！　ご褒美を期待してもいいだろう♪」
ELSE
PRINTFORMW 「やったな！　こんなにスカッとする勝利、ひとりじゃ味わえなかったよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハハハ！　見たか、これが漆黒の堕天使の実力だ！　ひれ伏すがいい！」
ELSEIF A == 1
PRINTFORMW 「文句なしの圧勝だな。弟くん、おまえもなかなかやるじゃないか」
ELSE
PRINTFORMW 「楽勝すぎて物足りないくらいだ☆　ボクを呼んだのは正解だったな」
ENDIF
ENDIF

CASE 2
;--- 勝利 ---
; ▼ 状況: 通常の勝利。単発戦・月次・学期末で共通。
; ◆書き方: 素直な喜びと、パーティを組んだ主人公への信頼。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「よし、勝ったぞ弟くん！　おまえが信じてくれたおかげだ、ありがとうな♪」
ELSEIF A == 1
PRINTFORMW 「ふぅ、無事に勝ちきれたな。やっぱりおまえと組むと頼もしいよ」
ELSE
PRINTFORMW 「ククク、勝利の旋律は甘いものだ☆　帰りはお姉ちゃんにおごらせるか？」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「やった、勝ったぞ！　弟くん、ボクもちゃんと役に立てたよな♪」
ELSEIF A == 1
PRINTFORMW 「いい手応えだったさ。おまえの指示があったから迷わずに済んだよ」
ELSE
PRINTFORMW 「勝利だ！　次はもっと派手に決めて見せるから、期待していろよな」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ふふん、まずは勝利だな。当然の結果だが、悪くない気分だ」
ELSEIF A == 1
PRINTFORMW 「なんとか勝ちを拾えたな。おまえもよくやったじゃないか、弟くん」
ELSE
PRINTFORMW 「フハハ、闇の勝利をもぎ取ったぞ！　この調子で次も行くさ」
ENDIF
ENDIF

CASE 3
;--- 惜敗 ---
; ▼ 状況: あと少しで敗れた結果。単発戦・月次・学期末で共通。
; ◆書き方: あと少しだった悔しさ。次への意欲に転化させる。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「くそっ、あと一歩だったのに……悔しいな。次は絶対におまえの前で勝つぞ！」
ELSEIF A == 1
PRINTFORMW 「ごめん弟くん、あと少し届かなかった……。この雪辱はボクが必ず果たすからな」
ELSE
PRINTFORMW 「惜しかった分だけ腹が立つな。でもおまえとだったからここまで戦えたんだ」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「あーっ、くそ！　あと少しだったのに！　弟くん、次はもっと鍛えてリベンジだ！」
ELSEIF A == 1
PRINTFORMW 「悔しいな……お姉ちゃんとしたことが、勝ちきれなかったよ。次は負けない」
ELSE
PRINTFORMW 「紙一重の差か……。おまえの顔を立てられなくて申し訳ないな」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ちっ、ほんのわずかな差で取りこぼしたか……。次は絶対にひっくり返してやる！」
ELSEIF A == 1
PRINTFORMW 「くそ、惜敗とは一番悔やまれる結果だな。この借りは必ず返すぞ」
ELSE
PRINTFORMW 「悔しいが力は出し切った。次こそは勝敗をひっくり返してみせるさ」
ENDIF
ENDIF

CASE 4
;--- 敗北 ---
; ▼ 状況: 敗北。単発戦・月次・学期末で共通。参加賞のみ。
; ◆書き方: 落胆。主人公を責めるかどうかで関係性の深さが出る。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「負けちまったな……。でも顔を上げろ弟くん、次があるさ。お姉ちゃんがそばにいる」
ELSEIF A == 1
PRINTFORMW 「ふぅ、力及ばずか。おまえのせいじゃない、ボクの力が足りなかっただけだ」
ELSE
PRINTFORMW 「悔しいけど落ち込んでばかりもいられないな。次は一緒にやり返そうぜ」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「くそ、完敗だな……。弟くんまで落ち込むなよ、次はボクが取り返してやるから」
ELSEIF A == 1
PRINTFORMW 「情けないところを見せちまったな。ごめん、次はもっと役に立ってみせるよ」
ELSE
PRINTFORMW 「負けは負けだ。……せめておまえが気落ちしないよう、今はお姉ちゃんが慰めてやろうか？」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……くそっ、堕天使が地に堕ちるとはな。情けなくて顔も上げられん」
ELSEIF A == 1
PRINTFORMW 「負けてしまったものは仕方ないが……腹立たしいな。次はこんな醜態は晒さん」
ELSE
PRINTFORMW 「力が及ばなかったか。おまえの策にも無理があったんじゃないのか？」
ENDIF
ENDIF

CASEELSE
;--- 祝勝会（ARG=5） ---
; ▼ 状況: 勝利後の密室祝勝会。参加は親愛・淫乱系のメンバーが中心。
;   本体の汎用描写の前に入る、本人の誘い・甘えの一言。
; ◆書き方: 勝利の褒美として甘える場面。参加条件が親愛・淫乱系なので大胆でよい。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「勝った褒美に、今夜はボクだけをたっぷり甘やかしてくれよ、弟くん♪」
ELSEIF A == 1
PRINTFORMW 「えへへ、祝勝会だぞ☆　戦いの後の熱い体を、おまえに預けてもいいかな……」
ELSE
PRINTFORMW 「よく頑張ったお姉ちゃんに、特別なご褒美が欲しいところだな。……いいだろう？」
ENDIF
ELSEIF TALENT:76\t; 【淫乱】
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、勝利の熱がまだ体から抜けないのだ……。おまえ、お姉ちゃんの相手をできるよな♪」
ELSEIF A == 1
PRINTFORMW 「祝勝会なら、もっと気持ちいいことしようぜ。ボクの体はもう疼いているんだ☆」
ELSE
PRINTFORMW 「勝った昂りをこのまま冷ますなんて惜しいだろう？　ほら、こっちへ来いよ」
ENDIF
ELSEIF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「勝った後の密室って、なんだかいやに意識しちまうな……。少しだけ甘えてもいいか、弟くん」
ELSEIF A == 1
PRINTFORMW 「お姉ちゃんを褒めてくれるんだろう？　ほら、近くに来てくれよ♪」
ELSE
PRINTFORMW 「照れるけど、おまえとこうしていられる時間が一番のご褒美だよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、勝利の宴といこうか。ボクへのねぎらい、忘れるなよ」
ELSEIF A == 1
PRINTFORMW 「勝ったからには少し羽を伸ばしてもいいだろう。ほら、隣が空いているぞ」
ELSE
PRINTFORMW 「悪くない祝勝会だな。……ま、今夜くらいは付き合ってやってもいいさ」
ENDIF
ENDIF

ENDSELECT"""

    text = replace_exact(text, old_part8, new_part8, "KOJO_DECK_BATTLE_K62")

    # =========================================================
    # Part 9: @CHAR_UNAWARE_VIRGIN_62 & @TRAIN_MESSAGE_UNAWARE_VIRGIN_62 (remove RETURN 0 guard)
    # =========================================================
    old_part9 = """@CHAR_UNAWARE_VIRGIN_62
;--- 発覚した本人の台詞 ---
; ▼ 状況: 愛する相手に初めてを捧げるつもりだった等、文脈で書き分ける。
; ◆書き方: 「初めてはあなたに捧げたかった」子の絶望が核（汎用 prose もこの方向）。恋慕なしは混乱と拒絶。
; 泣き崩れる寸前の、短く震える台詞が合う。説明的な長台詞にはしない。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSEIF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
RETURN 0

@TRAIN_MESSAGE_UNAWARE_VIRGIN_62
;--- 発覚の地の文（台詞ではなく描写文） ---
; ◆書き方: 本人の様子を三人称で。瞳の揺れ、体の震え、言葉を失う過程を描写する。
RETURN 0
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORML 
ELSEIF A == 1
PRINTFORML 
ELSE
PRINTFORML 
ENDIF
ELSEIF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORML 
ELSEIF A == 1
PRINTFORML 
ELSE
PRINTFORML 
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORML 
ELSEIF A == 1
PRINTFORML 
ELSE
PRINTFORML 
ENDIF
ENDIF
RETURN 0"""

    new_part9 = """@CHAR_UNAWARE_VIRGIN_62
;--- 発覚した本人の台詞 ---
; ▼ 状況: 愛する相手に初めてを捧げるつもりだった等、文脈で書き分ける。
; ◆書き方: 「初めてはあなたに捧げたかった」子の絶望が核（汎用 prose もこの方向）。恋慕なしは混乱と拒絶。
; 泣き崩れる寸前の、短く震える台詞が合う。説明的な長台詞にはしない。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORMW 「……え？　うそだ……おまえにあげるはずだったのに、どうして……」
ELSEIF A == 1
PRINTFORMW 「いやだ……ボクの初めては、弟くんのものだったはずなのに……っ」
ELSE
PRINTFORMW 「……な、なんでだよ。ボクの知らない間に、誰が……っ」
ENDIF
ELSEIF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「……っ！　これ……初めてじゃない……？　うそだろ……」
ELSEIF A == 1
PRINTFORMW 「こんなの信じたくない……弟くんに渡すつもりだったのに……」
ELSE
PRINTFORMW 「なにが起きてるんだよ……ボク、なにも覚えてないのに……」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「……うそだろ。ボクの知らないところで、一体何が……っ」
ELSEIF A == 1
PRINTFORMW 「やだ……信じない、こんなの嘘だ……っ！」
ELSE
PRINTFORMW 「離せ……！　わけが分からない、ボクに触るな……！」
ENDIF
ENDIF
RETURN 0

@TRAIN_MESSAGE_UNAWARE_VIRGIN_62
;--- 発覚の地の文（台詞ではなく描写文） ---
; ◆書き方: 本人の様子を三人称で。瞳の揺れ、体の震え、言葉を失う過程を描写する。
IF TALENT:88 || TALENT:89\t; 【親愛/相愛】
A = RAND:3
IF A == 0
PRINTFORML %CALLNAME:TARGET%は信じられないというように息を呑み、震える手で自分の体を押さえた。一番大切な人に捧げるはずだった純潔が失われていた現実に、言葉が継げずにいる…
ELSEIF A == 1
PRINTFORMW 初めてのはずだった、という思いだけが胸を突き上げ、%CALLNAME:TARGET%は唇を噛みしめたまま涙をこらえている…
ELSE
PRINTFORML %CALLNAME:TARGET%は血の気の引いた顔で目を見開き、肩を小さく震わせた。望んでいた未来を奪われた現実に、心が追いつかない…
ENDIF
ELSEIF TALENT:85\t; 【恋慕】
A = RAND:3
IF A == 0
PRINTFORML %CALLNAME:TARGET%は青ざめ、困惑に瞳を揺らした。初めてだったはずなのに、という疑問だけが頭の中を巡っている…
ELSEIF A == 1
PRINTFORMW %CALLNAME:TARGET%の声が喉で途切れ、小刻みな震えが止まらない。自分の知らない間に何が起きたのか、まったく見当がつかない…
ELSE
PRINTFORML %CALLNAME:TARGET%は強がろうと口元を引き結んだが、視線は落ちたまま動けないでいる…
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORML %CALLNAME:TARGET%は拒絶するように身を引き、青ざめた顔で目を見開いた。何が起きたのか理解できず、硬直している…
ELSEIF A == 1
PRINTFORMW 初めてのはずだと身構えていた%CALLNAME:TARGET%は、違うという事実に気づき、激しい動揺に息を詰まらせている…
ELSE
PRINTFORML %CALLNAME:TARGET%は首を横に振り、言葉を探すように唇を震わせた。記憶にない喪失を受け止めきれずにいる…
ENDIF
ENDIF
RETURN 0"""

    text = replace_exact(text, old_part9, new_part9, "Part9 UNAWARE_VIRGIN")

    # =========================================================
    # Part 10: @COM310_K62 (12 slots, remove RETURN 0 guard)
    # =========================================================
    old_part10 = """@COM310_K62
;--- 調合成功 ---
; ◆書き方: 上手くできた喜び。調合知識のあるキャラは得意げに、ないキャラは驚きと達成感で書き分ける。
; ◆書き方（共通）: 成功/失敗の二分岐のみ（ユーザー指定）。できた物の内訳には触れず、成否への感情に絞ると全結果に使い回せる。
RETURN 0
IF TFLAG:18 >= 0\t; 【成功（失敗作でない）】
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
;--- 調合失敗（失敗作） ---
; ◆書き方: 失敗作への落胆・謝罪・照れ隠し。危ない物ができた場合は慌てを混ぜる。
ELSE\t; TFLAG:18 == -1
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
ENDIF
ENDIF"""

    new_part10 = """@COM310_K62
;--- 調合成功 ---
; ◆書き方: 上手くできた喜び。調合知識のあるキャラは得意げに、ないキャラは驚きと達成感で書き分ける。
; ◆書き方（共通）: 成功/失敗の二分岐のみ（ユーザー指定）。できた物の内訳には触れず、成否への感情に絞ると全結果に使い回せる。
IF TFLAG:18 >= 0\t; 【成功（失敗作でない）】
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「ククク、見ろ弟くん！　闇の錬成は完璧だ☆　お姉ちゃんの腕を褒めてもいいぞ♪」
ELSEIF A == 1
PRINTFORMW 「おお、本当に狙い通りに仕上がったな！　おまえと作業すると調子がいいみたいだ♪」
ELSE
PRINTFORMW 「ふふん、どうだ！　……実は少しドキドキしていたが、上手くまとまってよかったよ」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「フハハ！　これが堕天使の秘術が生んだ結晶だ！　ありがたく受け取るがいい」
ELSEIF A == 1
PRINTFORMW 「よし、ばっちり成功だな。思ったより綺麗に分量が決まったぞ」
ELSE
PRINTFORMW 「ククク、才能とは恐ろしいものだな。さあ、試してみるがいい弟くん☆」
ENDIF
ENDIF
;--- 調合失敗（失敗作） ---
; ◆書き方: 失敗作への落胆・謝罪・照れ隠し。危ない物ができた場合は慌てを混ぜる。
ELSE\t; TFLAG:18 == -1
IF TALENT:153 || TALENT:85\t; 【恋人/恋慕】
A = RAND:3
IF A == 0
PRINTFORMW 「うわっ、煙が変な色だぞ弟くん……！　ごめん、最後の手順を間違えたみたいだ」
ELSEIF A == 1
PRINTFORMW 「むぅ……失敗作か。お姉ちゃんとしたことが情けないな、すぐ作り直させてくれ」
ELSE
PRINTFORMW 「あっ……これ、触らない方がいいやつだ！　ちょっと窓を開けてくるぞ！」
ENDIF
ELSE
A = RAND:3
IF A == 0
PRINTFORMW 「げほっ、くそ……！　今のは闇の波動が暴走しただけだ、失敗ではない！　……たぶん」
ELSEIF A == 1
PRINTFORMW 「ちっ、目分量が甘かったか……。見るなよ、これはただの試作品だ！」
ELSE
PRINTFORMW 「あっ……なんだか妙な匂いがしてきたな。念のため、すぐに離れろ！」
ENDIF
ENDIF
ENDIF"""

    text = replace_exact(text, old_part10, new_part10, "COM310_K62")

    write_cp932_crlf(TARGET, text)

    # Verification
    lines = text.splitlines()
    # Count empty slots in lines before @KOJO_HATED_COM_K62
    hated_idx = next(i for i, l in enumerate(lines) if l.startswith("@KOJO_HATED_COM_K62"))
    rem_before_hated = [
        (i + 1, l)
        for i, l in enumerate(lines[:hated_idx])
        if ('PRINTFORMW 「」' in l or l.strip() in ("PRINTFORML", "PRINTFORML "))
        and not l.lstrip().startswith(";")
    ]
    print(f"Batch 1 complete. Empty slots before Part 11: {len(rem_before_hated)}")
    if rem_before_hated:
        for ln, l in rem_before_hated:
            print("  EMPTY:", ln, l)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
