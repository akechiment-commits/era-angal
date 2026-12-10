# -*- coding: utf-8 -*-
"""Fill Part 11 (Hated), Noconsent (+COM20_MID), Cmdfail, and Memory Erase in CHAR_62_黒森すず_新設.ERB."""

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
    # 1. @KOJO_HATED_COM_K62 .. @KOJO_HATED_END_K62
    # =========================================================
    old_hated_top = """@KOJO_HATED_COM_K62
;嫌悪時コマンド口上（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
;============================================================
; 嫌悪状態（好感度-100以下）の個別コマンド口上
; ※ランダム分岐は最低3つ（A = RAND:3）用意してください
; ※愛撫・接触系はIS_HATED_FEELING_PLEASUREによる快感/不本意な身体反応分岐を用意
; ※フェラ・手淫（4, 191）はプレイヤーがふたなりターゲットの男根に奉仕する行為です
;============================================================
SELECTCASE SELECTCOM
\tCASE 0\t;愛撫
\t\t; ※触られる側
\t\tIF IS_HATED_FEELING_PLEASURE(0)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASE 301\t;会話
\t\t; ※日常系。言葉への拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tCASE 303\t;スキンシップ
\t\t; ※日常系。接触への拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tCASE 311\t;甘い言葉
\t\t; ※日常系。甘い言葉への不信と拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tCASE 1\t;クンニ
\t\t; ※舐められる側
\t\tIF IS_HATED_FEELING_PLEASURE(1)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASE 5\t;胸愛撫
\t\t; ※揉まれる側
\t\tIF IS_HATED_FEELING_PLEASURE(5)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASE 8\t;指挿入れ
\t\t; ※指を入れられる側
\t\tIF IS_HATED_FEELING_PLEASURE(8)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASE 4\t;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）
\t\t; ※【受け】プレイヤーがふたなりキャラの男根に奉仕する逆フェラ。キャラが奉仕する側で書くな
\t\tIF IS_HATED_FEELING_PLEASURE(4)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASE 191\t;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）
\t\t; ※【受け】プレイヤーがふたなりキャラの男根を手淫する。キャラが奉仕する側で書くな
\t\tIF IS_HATED_FEELING_PLEASURE(191)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tCASEELSE\t;その他のコマンド全般
\t\t; ※反応コマンド（500-509）への咄嗟の反応
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_PARTNER_K62\t;パートナーに選んだ時
;嫌悪時：パートナーに選んだ時（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪している相手のパートナーに選ばれた時の一言。拒絶と諦めを。
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
RETURN 1

@KOJO_HATED_START_K62\t;開始時
;嫌悪時：開始時（遭遇・一緒に過ごす開始）（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪状態で調教が始まる瞬間の一言。これから始まることへの恐怖と拒絶を。
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
RETURN 1

@KOJO_HATED_END_K62\t;終了時
;嫌悪時：終了時（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪状態で調教が終わった直後の一言。解放感より先に、疲弊と憎悪を。
A = RAND:3
IF A == 0
PRINTFORMW 「」
ELSEIF A == 1
PRINTFORMW 「」
ELSE
PRINTFORMW 「」
ENDIF
RETURN 1"""

    new_hated_top = """@KOJO_HATED_COM_K62
;嫌悪時コマンド口上（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
;============================================================
; 嫌悪状態（好感度-100以下）の個別コマンド口上
; ※ランダム分岐は最低3つ（A = RAND:3）用意してください
; ※愛撫・接触系はIS_HATED_FEELING_PLEASUREによる快感/不本意な身体反応分岐を用意
; ※フェラ・手淫（4, 191）はプレイヤーがふたなりターゲットの男根に奉仕する行為です
;============================================================
SELECTCASE SELECTCOM
\tCASE 0\t;愛撫
\t\t; ※触られる側
\t\tIF IS_HATED_FEELING_PLEASURE(0)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……勝手な熱なんか持つなよ、ボクの体……！　おまえに触られて嬉しいわけがないだろうが」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ……離れろ、貴様！　体が反応したところで、おまえを許した覚えはないぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだ……こんな手で声を出させられるなんて、胸糞が悪い……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「触るな、貴様！　信じていた頃と同じ気で買えると思うなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「気持ち悪い……今すぐ手を離せ！　ボクに触れる資格なんかないんだ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やめろと言っているだろうが……！　人の嫌がることを楽しむとは最低だな」
\t\t\tENDIF
\t\tENDIF
\tCASE 301\t;会話
\t\t; ※日常系。言葉への拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「おまえの口から出る言葉など、もう一つも信じる気になれん」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「どの面下げて話しかけてくるんだ。今は声も聞きたくない」
\t\tELSE
\t\t\tPRINTFORMW 「……話すことなどない。用がないなら視界から消えろ」
\t\tENDIF
\tCASE 303\t;スキンシップ
\t\t; ※日常系。接触への拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「気安く寄ってくるな！　おまえに肩を組まれる筋合いはない」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「触るなと言っただろう。今の距離ですら不快なんだ」
\t\tELSE
\t\t\tPRINTFORMW 「昔みたいに接してくるなよ……見損なったんだ、おまえのことは」
\t\tENDIF
\tCASE 311\t;甘い言葉
\t\t; ※日常系。甘い言葉への不信と拒絶
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「よくもそんな白々しい台詞が吐けるな。吐き気がするぞ」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「上辺だけの綺麗事で騙せると思うな。ボクを馬鹿にするのもいい加減にしろ」
\t\tELSE
\t\t\tPRINTFORMW 「……笑わせるな。今さら優しさの真似事など要らん」
\t\tENDIF
\tCASE 1\t;クンニ
\t\t; ※舐められる側
\t\tIF IS_HATED_FEELING_PLEASURE(1)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……やめろっ！　体が勝手に揺れたって、おまえのことなんか大嫌いだ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「んっ、くそ……！　こんな辱めを受けて声が漏れる自分が腹立たしい……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「離れろ、貴様……っ！　勝ったような顔をするな、許してなどいないぞ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「やだ……っ、気持ち悪いからやめろ！　今すぐ顔をどけろよ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふざけるな、おまえなどにそこを晒したくない……！　離れろ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「触れるなと言ってるだろうが！　本当にどこまでも卑劣だな」
\t\t\tENDIF
\t\tENDIF
\tCASE 5\t;胸愛撫
\t\t; ※揉まれる側
\t\tIF IS_HATED_FEELING_PLEASURE(5)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……！　胸が震えたって嬉しくなんかない……おまえの手が汚らわしいだけだ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてくれ……っ。どうして嫌いな奴に触られて、体だけが言うことを聞かないんだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「得意気になるな、貴様……！　これはただの反射だ、ボクの心は動かん」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「勝手に触るな！　おまえにボクの体を弄ぶ権利などないぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「手を離せと言っているんだ。嫌がる相手を押さえつけて楽しいのか」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「気色悪い目で見るなっ！　ボクから離れろ」
\t\t\tENDIF
\t\tENDIF
\tCASE 8\t;指挿入れ
\t\t; ※指を入れられる側
\t\tIF IS_HATED_FEELING_PLEASURE(8)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……やだ、奥が反応するな……！　おまえなんかに乱されるわけにはいかないのに」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くっ……こんなことで声を漏らすなんて屈辱だ……早く抜け、貴様！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やめろ、見ないでくれ……！　体が震えても、心まで屈したりしないぞ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「いやだ……っ！　勝手に入れるな、今すぐ指を抜いてくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ふざけるなよ、貴様……！　拒んでいるのが分からないのか！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「気持ち悪い、触るなっ……！　二度と近づいてくるな」
\t\t\tENDIF
\t\tENDIF
\tCASE 4\t;フェラする（プレイヤーがふたなりターゲットの男根に奉仕）
\t\t; ※【受け】プレイヤーがふたなりキャラの男根に奉仕する逆フェラ。キャラが奉仕する側で書くな
\t\tIF IS_HATED_FEELING_PLEASURE(4)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「くっ……そんな風に咥えられたって、認めないぞ……っ。離せ、貴様！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ……体ばかり熱くなるな……！　おまえを許したわけじゃないのに」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……勝手に反応したからって調子に乗るな。ボクはおまえを軽蔑しているんだ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「口を離せ……っ！　おまえなんかに触れられたくないんだよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめろと言ってるだろうが！　そんな真似で媚びを売るな、気色悪い」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「今すぐどけ、貴様！　おまえの顔が近いだけで虫酸が走る」
\t\t\tENDIF
\t\tENDIF
\tCASE 191\t;手淫する（プレイヤーがふたなりターゲットの男根に奉仕）
\t\t; ※【受け】プレイヤーがふたなりキャラの男根を手淫する。キャラが奉仕する側で書くな
\t\tIF IS_HATED_FEELING_PLEASURE(191)
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……握るな、離せ……！　体が勝手に揺れるのが腹立たしい」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「こんな反応、おまえに喜ばせるためじゃない……っ！　手をどけろ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くそ……おまえの手なんかで……！　認められるものか」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「手を離せ！　おまえに触られていい気分になるはずがないだろう」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「気安く握ってくるな、貴様。今すぐそこから離れろ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やめてくれ……本当に気持ち悪いんだ。触るなよ」
\t\t\tENDIF
\t\tENDIF
\tCASEELSE\t;その他のコマンド全般
\t\t; ※反応コマンド（500-509）への咄嗟の反応
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「……何を仕掛けてこようと、ボクが屈すると思うなよ」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「おまえの都合になど合わせる気はない。さっさと終わらせろ」
\t\tELSE
\t\t\tPRINTFORMW 「こっちを見るな。おまえの視線すら不快でたまらないんだ」
\t\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_PARTNER_K62\t;パートナーに選んだ時
;嫌悪時：パートナーに選んだ時（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪している相手のパートナーに選ばれた時の一言。拒絶と諦めを。
A = RAND:3
IF A == 0
PRINTFORMW 「……よりによってボクを選ぶとは、いい度胸だな。断る権利すらないのかよ」
ELSEIF A == 1
PRINTFORMW 「おまえの相手をする義理など、もうとっくに消えたはずだ。……ちっ」
ELSE
PRINTFORMW 「昔みたいに笑って隣に立てると思うな。最低限のことしか付き合わんぞ」
ENDIF
RETURN 1

@KOJO_HATED_START_K62\t;開始時
;嫌悪時：開始時（遭遇・一緒に過ごす開始）（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪状態で調教が始まる瞬間の一言。これから始まることへの恐怖と拒絶を。
A = RAND:3
IF A == 0
PRINTFORMW 「……またその顔か。気が済むならさっさと終わらせて、二度と近づくな」
ELSEIF A == 1
PRINTFORMW 「弟だと思って信じてやったボクが愚かだったよ……。近づくな、貴様」
ELSE
PRINTFORMW 「嫌だと言っても聞く耳を持たないんだろう？　……本当に最低な奴だ」
ENDIF
RETURN 1

@KOJO_HATED_END_K62\t;終了時
;嫌悪時：終了時（好感度 CFLAG:2 <= -100 のとき通常口上より優先）
; ◆書き方: 嫌悪状態で調教が終わった直後の一言。解放感より先に、疲弊と憎悪を。
A = RAND:3
IF A == 0
PRINTFORMW 「……終わったなら早く出て行け。息苦しくて仕方がない」
ELSEIF A == 1
PRINTFORMW 「おまえのしたことは、死んでも忘れないからな……。覚えておけ」
ELSE
PRINTFORMW 「はぁ……っ。疲れ果てたよ……もう、二度と顔も見たくない」
ENDIF
RETURN 1"""

    text = replace_exact(text, old_hated_top, new_hated_top, "KOJO_HATED_COM..END")

    # =========================================================
    # 2. @KOJO_HATED_REFUSAL_K62 .. @KOJO_HATED_UNDRESS_K62
    # =========================================================
    old_hated_rest = """@KOJO_HATED_REFUSAL_K62
; ▼状況: 注文系コマンドの実行を拒んだ瞬間（拒絶が成立した時）。
; ◆書き方: コマンドを拒んだ時の一言。SELECTCOM で分ける。CASEELSE は全コマンド共通の拒絶。
; ▼具体: 注文系コマンド（実行可否を注文で判定されるコマンド）を嫌悪で拒んだ時だけ呼ばれる。
;  拒絶が成立するとコマンド自体は実行されない。SELECTCOM でコマンドごとに分ける。
; 拒絶時
SELECTCASE SELECTCOM
CASE 6\t; キス
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 20, 21, 22, 23, 24, 25, 26, 27, 28, 29\t; 挿入系
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 30, 31, 32, 191, 192\t; 奉仕系
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 2\t; アナル
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 11, 13, 19\t; 拘束・道具
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_ORGASM_K62
; ▼状況: 嫌悪状態のまま絶頂させられた瞬間。
; ◆書き方: 絶頂した瞬間の一言。短く、乱れた声で。
; NOWEX:1=V、2=A、0/3/6=その他。強度は>=9/ >=2/通常。
; FLAG:16000>=2は連続絶頂、未満は単発。未記入枠は PRINTFORMW 「」。
; 身体反応は同意・受容と分ける。痛みは状況に根拠がある場合だけ。

IF FLAG:16000 >= 2
\t;連続絶頂
\tIF NOWEX:1 > 0
\t\tIF NOWEX:1 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:1 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tELSEIF NOWEX:2 > 0
\t\tIF NOWEX:2 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:2 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tELSE
\t\tIF NOWEX:0 >= 9 || NOWEX:3 >= 9 || NOWEX:6 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:0 >= 2 || NOWEX:3 >= 2 || NOWEX:6 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tENDIF
ELSE
\t;単発の絶頂
\tIF NOWEX:1 > 0
\t\tIF NOWEX:1 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:1 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tELSEIF NOWEX:2 > 0
\t\tIF NOWEX:2 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:2 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tELSE
\t\tIF NOWEX:0 >= 9 || NOWEX:3 >= 9 || NOWEX:6 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSEIF NOWEX:0 >= 2 || NOWEX:3 >= 2 || NOWEX:6 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「」
\t\t\tENDIF
\t\tENDIF
\tENDIF
ENDIF
RETURN 1


@KOJO_HATED_SHOOT_K62
; ▼状況: 射精の瞬間（相手の射精・自分の射精の両方）。
; ◆書き方: 射精への反応。相手の射精は TFLAG:703（1,2=中出し 4=口内 他=体外）、自分の射精は TFLAG:10 で分ける。
; ▼具体: 相手（主人公・助手）の射精への反応と、彼女自身の射精（ふたなり時）への反応の両用。
; 射精時
IF TFLAG:10
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ELSEIF TFLAG:703 == 4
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


@KOJO_HATED_MILK_K62
; ▼状況: 噴乳した瞬間。
; ◆書き方: 噴乳した瞬間の一言。
; 搾乳時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_LEAVE_K62
; ▼状況: パートナーを外された（交代させられた）時。
; ◆書き方: パートナーを外された時の一言。
; ▼具体: 交代や終了でパートナーを外された瞬間。一日の終わりの @KOJO_HATED_END とは別場面。
; パートナー解除時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_APPOINT_K62
; ▼状況: パートナーに選ばれた（指名された）時。
; ◆書き方: パートナーに選ばれた時の一言（昼・夜共通での指名）。
; ▼具体: 昼の開始で、パートナーに指名された瞬間。通常口上でのパートナー指名より優先。
; パートナー指名時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_MORNING_K62
; ▼状況: 朝、パートナーとしての一日開始の場面。
; ◆書き方: 朝、パートナーとしての一日開始の一言。
; ▼具体: 朝の開始時に、パートナーとして主人公に挨拶する場面。通常口上の朝挨拶より優先。
; 朝の嫌悪時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_REST_K62
; ▼状況: 休憩（休み）させられた時。
; ◆書き方: 休憩（休み）させられた時の一言。
; ▼具体: 休憩（休み）で、その場を離れる直前の一言。
; 休憩時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_TAIKI_K62
; ▼状況: 待機時のつぶやき。
; ◆書き方: 待機時の気のない一言。
; ▼具体: 待機に選ばれた時の一言。通常 TAIKI と違い、申告 TFLAG:120 表示は不要（専用ディスパッチ）。
; 待機時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_EVENTCOM_K62
; ▼状況: コマンド終了時の一言。
; ◆書き方: コマンド終了時の一言。SELECTCOM で分ける。
; ▼具体: 各コマンドの終了時。SELECTCOM で分ける。通常 @KOJO_EVENT_COM と同じ位置で呼ばれる。
; イベント終了時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_COUNTER_K62
; ▼状況: カウンター行動の瞬間。
; ◆書き方: カウンター行動への咄嗟の一言。短く。
; ▼具体: 通常版 @COUNTER_KOJO と同じ逆調教イベントの瞬間。嫌悪側が先に試され、RETURN 1 すると通常版は呼ばれない。
; カウンター時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_FAINT_K62, ARG
; ▼状況: 気絶の前後（発覚・療養・復帰を含む）。
; ◆書き方: 気絶まわりの一言。ARG で分ける（0,5=気絶時 6=療養から復帰 1=純潔喪失の発覚 2=中出しの発覚 3=行為の発覚 4=妊娠中の気絶）。
; 気絶・消耗時
SELECTCASE ARG
CASE 0, 5
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 1
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 2
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 3
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 4
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 6
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_NINSIN_K62
; 意: 妊娠まわりの各場面。
; 意: 妊娠系の場面。TFLAG:13 で分岐（20,94=妊娠発覚 98=他者の妊娠発覚 25=臨月 21=出産 23=育児 22=産褥）。
SELECTCASE TFLAG:13
CASE 20, 94\t; 妊娠発覚
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 98\t; 他者の妊娠発覚
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 25\t; 臨月
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 21\t; 出産
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 23\t; 育児
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASE 22\t; 産褥
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
CASEELSE
\tRETURN 1
ENDSELECT
RETURN 1


@KOJO_HATED_SELF_K62
; ▼状況: SELF系イベント（ふたなり発生等）の最中。
; ◆書き方: イベント場面（SELF_KOJO_ADD と同じ TFLAG:13 で分ける）。対象の場面だけ書く。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（服を脱がされた時）
; CFLAG:1299==0 が人生初回。表示後に呼び出し側で 1 になる。
; SELF時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


@KOJO_HATED_UNDRESS_K62
; ▼状況: 嫌悪状態で服を脱がされた時。
; ◆書き方: 服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（服を脱がされた時）
; CFLAG:1299==0 が人生初回。表示後に呼び出し側で 1 になる。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ELSE
\t; 2回目以降
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ENDIF
RETURN 1"""

    new_hated_rest = """@KOJO_HATED_REFUSAL_K62
; ▼状況: 注文系コマンドの実行を拒んだ瞬間（拒絶が成立した時）。
; ◆書き方: コマンドを拒んだ時の一言。SELECTCOM で分ける。CASEELSE は全コマンド共通の拒絶。
; ▼具体: 注文系コマンド（実行可否を注文で判定されるコマンド）を嫌悪で拒んだ時だけ呼ばれる。
;  拒絶が成立するとコマンド自体は実行されない。SELECTCOM でコマンドごとに分ける。
; 拒絶時
SELECTCASE SELECTCOM
CASE 6\t; キス
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「顔を近づけるな！　おまえになど触られたくないんだよ」
\tELSEIF A == 1
\t\tPRINTFORMW 「気色悪い……今すぐ下がれ、貴様！」
\tELSE
\t\tPRINTFORMW 「冗談でも嫌だ。おまえの相手をする義理などない」
\tENDIF
CASE 20, 21, 22, 23, 24, 25, 26, 27, 28, 29\t; 挿入系
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「ふざけるな！　おまえの思い通りになると思うなよ」
\tELSEIF A == 1
\t\tPRINTFORMW 「絶対に嫌だ！　指一本触れさせるものか」
\tELSE
\t\tPRINTFORMW 「調子に乗るなよ、貴様！　さっさと離れろ！」
\tENDIF
CASE 30, 31, 32, 191, 192\t; 奉仕系
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「誰がおまえなんかに尽くしてやるものか。自分でどうにかしろ」
\tELSEIF A == 1
\t\tPRINTFORMW 「断る！　堕天使がそんな醜悪な命令に屈するかよ」
\tELSE
\t\tPRINTFORMW 「触るのも見るのも御免だ。頼む先を間違えているぞ」
\tENDIF
CASE 2\t; アナル
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「やめろ、気持ち悪い！　そこへ手を伸ばすなっ！」
\tELSEIF A == 1
\t\tPRINTFORMW 「ふざけるなよ！　そんなところまで汚されてたまるか」
\tELSE
\t\tPRINTFORMW 「絶対に許さん……！　今すぐあっちへ行け！」
\tENDIF
CASE 11, 13, 19\t; 拘束・道具
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「そんなものを持ち出してくるな！　ボクを何だと思っているんだ」
\tELSEIF A == 1
\t\tPRINTFORMW 「ふざけるな！　誰がおまえの玩具になんかなるか」
\tELSE
\t\tPRINTFORMW 「嫌だと言ったら嫌だ！　さっさと片付けろ！」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「断る。おまえの指示など聞くつもりはない」
\tELSEIF A == 1
\t\tPRINTFORMW 「勝手なことを抜かすな。ボクには従う義務などないぞ」
\tELSE
\t\tPRINTFORMW 「無理に決まっているだろう。諦めて引っ込め」
\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_ORGASM_K62
; ▼状況: 嫌悪状態のまま絶頂させられた瞬間。
; ◆書き方: 絶頂した瞬間の一言。短く、乱れた声で。
; NOWEX:1=V、2=A、0/3/6=その他。強度は>=9/ >=2/通常。
; FLAG:16000>=2は連続絶頂、未満は単発。
; 身体反応は同意・受容と分ける。痛みは状況に根拠がある場合だけ。

IF FLAG:16000 >= 2
\t;連続絶頂
\tIF NOWEX:1 > 0
\t\tIF NOWEX:1 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「やめ、て……っ！　さっき息をついたばかりなのに……頭が真っ白になるっ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「いやっ、見ないでよぉ……っ！　こんな声、おまえに聞かせたくなかったのに……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ひゃあぁっ……！　また来るなんて……っ、離れろ、ボクを壊す気か……！」
\t\t\tENDIF
\t\tELSEIF NOWEX:1 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「また……っ！　おまえなんかのせいで、何度も乱されてたまるか……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くっ……まだ震えが止まらないのに……っ、早く手を離せ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やだぁ……っ、声が勝手に漏れる……！　おまえなんか大嫌いだ……！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……またかよ……。これでもボクは納得なんかしていないぞ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「勝手に体が反応するたびに、おまえへの軽蔑が増えるだけだ……」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「何度も続いて気持ち悪い……！　さっさと終わらせろ」
\t\t\tENDIF
\t\tENDIF
\tELSEIF NOWEX:2 > 0
\t\tIF NOWEX:2 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「うそだ、また……っ！？　体ばかり跳ねて……っ、嫌だ、やめてくれぇ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひゃっ……声まで勝手に飛び出して……っ、こっちを見るな、貴様……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やぁっ……こんな形で何度も……っ、頭がおかしくなる、離れろ……！」
\t\t\tENDIF
\t\tELSEIF NOWEX:2 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「また来たのか……っ！　嫌がっているのが分からないのかよ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「くっ……体がまだ落ち着いていないのに……っ、止まれ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「体が揺れたって、心が屈したわけじゃない……！　勝った気になるな！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……また勝手に跳ねたな……。触らないでくれ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「こんな反応で嬉しがるなよ。気色が悪い」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「何度続いても、おまえを許すことなどあり得ないからな……」
\t\t\tENDIF
\t\tENDIF
\tELSE
\t\tIF NOWEX:0 >= 9 || NOWEX:3 >= 9 || NOWEX:6 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「またっ……！？　待ってくれ、もう考える余裕もない……っ、やだぁ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「ひっ、いやっ……体が勝手に跳ねて……っ、見ないでよぉ……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くそっ……どうして止められないんだ……！　離せ、貴様……！」
\t\t\tENDIF
\t\tELSEIF NOWEX:0 >= 2 || NOWEX:3 >= 2 || NOWEX:6 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……またなんて……！　ボクが嫌だと言っているのが聞こえないのか！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてくれ……っ、息を整える暇もないじゃないか……！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「体の反射と気持ちを一緒にするな……！　ボクは許さないぞ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「……またか。ボクの意思は無視したままだな」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「体が反応しただけで得意になるな。見苦しいぞ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……もうたくさんだ。早く手を引っ込めろ」
\t\t\tENDIF
\t\tENDIF
\tENDIF
ELSE
\t;単発の絶頂
\tIF NOWEX:1 > 0
\t\tIF NOWEX:1 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃあぁっ……！？　やだ、こんなの……っ、おまえの前で崩れるわけには……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うそ、勝手に……っ！　見るなあっ、ボクの顔を見るんじゃないっ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「いやぁっ……頭が弾けそうだ……！　おまえなんかの手で、こんな……っ」
\t\t\tENDIF
\t\tELSEIF NOWEX:1 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「あっ……くそっ、勝手に震えやがって……！　勘違いするなよ、貴様！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「いやだ……っ、今の声は違う……！　おまえなんかに乱されたくない！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「んっ……離れろ！　体の反応など、ボクの誇りには傷一つつかん」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……不覚だな。だが、心まではおまえに渡さん」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「勝手に震えただけだ……。得意気な顔をするな」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ちっ……気分の悪い反応させやがって」
\t\t\tENDIF
\t\tENDIF
\tELSEIF NOWEX:2 > 0
\t\tIF NOWEX:2 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひっ……やだ、こんな感覚……っ！　止めろ、ボクを笑いものにする気か……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やめてよぉ……っ！　体が勝手に仰け反って……っ、本当に気持ち悪い！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「ああっ……くそ、こんなのボクじゃない……！　近づくな、貴様！」
\t\t\tENDIF
\t\tELSEIF NOWEX:2 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……嘘だろ、こんなので……っ！　見ないでくれ！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ……っ、体が震えたって納得なんかしないからな！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くっ……おまえの思う壺にはならんぞ。早く終わらせろ」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「っ……なんだよこれ。気味が悪いだけだ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「今のを喜んだとでも思うなよ。最低だ」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……さっさと離れてくれ。胸糞が悪い」
\t\t\tENDIF
\t\tENDIF
\tELSE
\t\tIF NOWEX:0 >= 9 || NOWEX:3 >= 9 || NOWEX:6 >= 9
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「ひゃんっ……！？　やだっ、こんな声……っ、聞かないでくれ……！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「うそ……頭がまっしろで……っ！　おまえなんか大嫌いなのに、なんでっ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「やめてよぉ……っ、勝手に震えて止まらないじゃないか……！」
\t\t\tENDIF
\t\tELSEIF NOWEX:0 >= 2 || NOWEX:3 >= 2 || NOWEX:6 >= 2
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「んっ……くそ、体が勝手に……っ！　笑うな、貴様！」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「やだ……！　今の声は聞かなかったことにしろ！」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「くっ……こんなことで喜ぶと思ったか、馬鹿にするな！」
\t\t\tENDIF
\t\tELSE
\t\t\tA = RAND:3
\t\t\tIF A == 0
\t\t\t\tPRINTFORMW 「……ちっ。体の一瞬の反応で気取るなよ」
\t\t\tELSEIF A == 1
\t\t\t\tPRINTFORMW 「こんな程度でおまえを認めるものか」
\t\t\tELSE
\t\t\t\tPRINTFORMW 「……不快だな。終わったなら離れろ」
\t\t\tENDIF
\t\tENDIF
\tENDIF
ENDIF
RETURN 1


@KOJO_HATED_SHOOT_K62
; ▼状況: 射精の瞬間（相手の射精・自分の射精の両方）。
; ◆書き方: 射精への反応。相手の射精は TFLAG:703（1,2=中出し 4=口内 他=体外）、自分の射精は TFLAG:10 で分ける。
; ▼具体: 相手（主人公・助手）の射精への反応と、彼女自身の射精（ふたなり時）への反応の両用。
; 射精時
IF TFLAG:10
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「くっ……おまえなんかの前で出させられるなんて、屈辱の極みだ……！」
\tELSEIF A == 1
\t\tPRINTFORMW 「見るなっ……！　体が反応しただけだ、勘違いするなよ！」
\tELSE
\t\tPRINTFORMW 「ちっ……気分の悪い終わり方だ。さっさと手を離せ」
\tENDIF
ELSEIF TFLAG:703 == 1 || TFLAG:703 == 2
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「っ……中に出したのか、貴様……っ！　どこまでボクを愚弄する気だ！」
\tELSEIF A == 1
\t\tPRINTFORMW 「気持ち悪い……今すぐ抜け！　おまえの精液なんか受け入れたくない！」
\tELSE
\t\tPRINTFORMW 「やだ……っ、最悪だ……。どうしてこんな目に遭わなきゃならないんだ……」
\tENDIF
ELSEIF TFLAG:703 == 4
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「げほっ、うえ……っ！　口の中に出すな、気色悪い……！」
\tELSEIF A == 1
\t\tPRINTFORMW 「んぶっ……ふざけるな、飲めるわけないだろうが！　最低だ！」
\tELSE
\t\tPRINTFORMW 「うぅ……吐き気がする……。今すぐ視界から消えろ」
\tENDIF
ELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「うわっ……汚らしいな、こっちにかけるな！」
\tELSEIF A == 1
\t\tPRINTFORMW 「気色悪い……おまえのものに触れるだけで反吐が出る」
\tELSE
\t\tPRINTFORMW 「さっさと拭いて出て行け。見ているだけで腹が立つ」
\tENDIF
ENDIF
RETURN 1


@KOJO_HATED_MILK_K62
; ▼状況: 噴乳した瞬間。
; ◆書き方: 噴乳した瞬間の一言。
; 搾乳時
A = RAND:3
IF A == 0
\tPRINTFORMW 「あっ……見るなっ！　おまえの前でこんなものまで滲むなんて、悔しい……！」
ELSEIF A == 1
\tPRINTFORMW 「やだ……体まで勝手に反応して……！　近寄るな、貴様！」
ELSE
\tPRINTFORMW 「くっ……恥ずかしくて消えてしまいたいよ……。目を逸らせ！」
ENDIF
RETURN 1


@KOJO_HATED_LEAVE_K62
; ▼状況: パートナーを外された（交代させられた）時。
; ◆書き方: パートナーを外された時の一言。
; ▼具体: 交代や終了でパートナーを外された瞬間。一日の終わりの @KOJO_HATED_END とは別場面。
; パートナー解除時
A = RAND:3
IF A == 0
\tPRINTFORMW 「せいせいしたな。二度とボクを指名するなよ」
ELSEIF A == 1
\tPRINTFORMW 「やっと解放されるか。……次は何を企むつもりだ」
ELSE
\tPRINTFORMW 「おまえのそばにいる時間ほど無駄なものはなかった。じゃあな」
ENDIF
RETURN 1


@KOJO_HATED_APPOINT_K62
; ▼状況: パートナーに選ばれた（指名された）時。
; ◆書き方: パートナーに選ばれた時の一言（昼・夜共通での指名）。
; ▼具体: 昼の開始で、パートナーに指名された瞬間。通常口上でのパートナー指名より優先。
; パートナー指名時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……またボクか。嫌がらせのつもりならいい趣味だな」
ELSEIF A == 1
\tPRINTFORMW 「気が進まないが、どうせ断れないんだろう？　用があるなら手短に済ませろ」
ELSE
\tPRINTFORMW 「おまえと並んでも楽しくなんかない。さっさと用件だけ言え」
ENDIF
RETURN 1


@KOJO_HATED_MORNING_K62
; ▼状況: 朝、パートナーとしての一日開始の場面。
; ◆書き方: 朝、パートナーとしての一日開始の一言。
; ▼具体: 朝の開始時に、パートナーとして主人公に挨拶する場面。通常口上の朝挨拶より優先。
; 朝の嫌悪時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……朝から顔を見せるなよ。一日の始まりから気分が悪い」
ELSEIF A == 1
\tPRINTFORMW 「挨拶を返してほしいのか？　無理だな、最低限の距離を保ってくれ」
ELSE
\tPRINTFORMW 「またおまえと同じ朝か……はぁ、気が重い」
ENDIF
RETURN 1


@KOJO_HATED_REST_K62
; ▼状況: 休憩（休み）させられた時。
; ◆書き方: 休憩（休み）させられた時の一言。
; ▼具体: 休憩（休み）で、その場を離れる直前の一言。
; 休憩時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……休めるならありがたいな。部屋には入ってくるなよ」
ELSEIF A == 1
\tPRINTFORMW 「優しさのつもりか？　今さら点数稼ぎをしても遅いぞ」
ELSE
\tPRINTFORMW 「放っておいてくれ。ひとりになる時間くらい必要だ」
ENDIF
RETURN 1


@KOJO_HATED_TAIKI_K62
; ▼状況: 待機時のつぶやき。
; ◆書き方: 待機時の気のない一言。
; ▼具体: 待機に選ばれた時の一言。通常 TAIKI と違い、申告 TFLAG:120 表示は不要（専用ディスパッチ）。
; 待機時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……話しかけないでくれ。おまえと交わす言葉はない」
ELSEIF A == 1
\tPRINTFORMW 「早く時間が過ぎればいいのに……。視界に入らないでくれ」
ELSE
\tPRINTFORMW 「信じていた相手ほど、裏切られた後は目障りだな……」
ENDIF
RETURN 1


@KOJO_HATED_EVENTCOM_K62
; ▼状況: コマンド終了時の一言。
; ◆書き方: コマンド終了時の一言。SELECTCOM で分ける。
; ▼具体: 各コマンドの終了時。SELECTCOM で分ける。通常 @KOJO_EVENT_COM と同じ位置で呼ばれる。
; イベント終了時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……終わったなら離れろ。それ以上近くにいるな」
ELSEIF A == 1
\tPRINTFORMW 「気が済んだか？　ならさっさとあっちへ行け」
ELSE
\tPRINTFORMW 「おまえの自己満足に付き合わされる身にもなってみろ……」
ENDIF
RETURN 1


@KOJO_HATED_COUNTER_K62
; ▼状況: カウンター行動の瞬間。
; ◆書き方: カウンター行動への咄嗟の一言。短く。
; ▼具体: 通常版 @COUNTER_KOJO と同じ逆調教イベントの瞬間。嫌悪側が先に試され、RETURN 1 すると通常版は呼ばれない。
; カウンター時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……これで思い知ったか、貴様。ボクを甘く見るなよ」
ELSEIF A == 1
\tPRINTFORMW 「少しは自分の無様さを味わうがいい。ざまあみろ」
ELSE
\tPRINTFORMW 「嫌悪の相手だろうが、堕ちる時は同じように惨めだな」
ENDIF
RETURN 1


@KOJO_HATED_FAINT_K62, ARG
; ▼状況: 気絶の前後（発覚・療養・復帰を含む）。
; ◆書き方: 気絶まわりの一言。ARG で分ける（0,5=気絶時 6=療養から復帰 1=純潔喪失の発覚 2=中出しの発覚 3=行為の発覚 4=妊娠中の気絶）。
; 気絶・消耗時
SELECTCASE ARG
CASE 0, 5
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「くそ……こんな奴の前で倒れるなんて……っ」
\tELSEIF A == 1
\t\tPRINTFORMW 「視界が……っ、おまえなんかに助けられるくらいなら……」
\tELSE
\t\tPRINTFORMW 「だめだ……意識が、おち……」
\tENDIF
CASE 1
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……っ！　よくもボクの意識がない間に……貴様、人の心がないのか！」
\tELSEIF A == 1
\t\tPRINTFORMW 「最低だ、どこまでも腐っている……！　絶対に許さないからな！」
\tELSE
\t\tPRINTFORMW 「気持ち悪い……近づくな！　おまえの存在ごと呪ってやる……！」
\tENDIF
CASE 2
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……っ、信じられない。気絶している間に中まで汚すとはな……」
\tELSEIF A == 1
\t\tPRINTFORMW 「吐き気がするぞ、貴様！　よくそんな真似をして平気でいられるな！」
\tELSE
\t\tPRINTFORMW 「二度と顔を見せるな！　おまえのやったこと、一生恨んでやる」
\tENDIF
CASE 3
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……ボクが動けない隙に好き勝手したのか。とんだ卑怯者だな」
\tELSEIF A == 1
\t\tPRINTFORMW 「触れられた跡を見るだけで虫酸が走る。消えろ」
\tELSE
\t\tPRINTFORMW 「本当にどこまでも見損なったよ。……離れろ」
\tENDIF
CASE 4
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……こんな体でまで意識を失うなんて、本当に最悪だ……」
\tELSEIF A == 1
\t\tPRINTFORMW 「おまえのせいでどこまでボロボロにされれば気が済むんだ……」
\tELSE
\t\tPRINTFORMW 「腹の子が可哀想になるな……。今すぐ距離を取れ」
\tENDIF
CASE 6
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……戻ってやったぞ。喜ぶな、おまえのために回復したわけじゃない」
\tELSEIF A == 1
\t\tPRINTFORMW 「少し休んだところで、おまえへの憎しみが消えると思ったか」
\tELSE
\t\tPRINTFORMW 「まだ体が重いが……またおまえの相手をさせられるのか、うんざりだ」
\tENDIF
CASEELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……触るな。ひとりにしておけ」
\tELSEIF A == 1
\t\tPRINTFORMW 「おまえの顔を見るだけで疲れるんだ。出て行け」
\tELSE
\t\tPRINTFORMW 「……何をされても心までは渡さん」
\tENDIF
ENDSELECT
RETURN 1


@KOJO_HATED_NINSIN_K62
; 意: 妊娠まわりの各場面。
; 意: 妊娠系の場面。TFLAG:13 で分岐（20,94=妊娠発覚 98=他者の妊娠発覚 25=臨月 21=出産 23=育児 22=産褥）。
SELECTCASE TFLAG:13
CASE 20, 94\t; 妊娠発覚
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……うそだろ。おまえの子を、ボクが……？　冗談じゃない、信じたくない……」
\tELSEIF A == 1
\t\tPRINTFORMW 「最悪だ……。どうしてこんな奴の血を腹に宿さなきゃならないんだ……」
\tELSE
\t\tPRINTFORMW 「祝福してほしいのか？　無理に決まっているだろう。近づくな！」
\tENDIF
CASE 98\t; 他者の妊娠発覚
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「他の子にまでこんな真似をしたのか……。本当に見境なしだな、貴様」
\tELSEIF A == 1
\t\tPRINTFORMW 「ボクだけじゃなくあの子まで……。おまえには呆れて物も言えん」
\tELSE
\t\tPRINTFORMW 「都合のいい顔をしてみせるな。腹の底が見え透いているぞ」
\tENDIF
CASE 25\t; 臨月
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……お腹が重くて苦しい。おまえに気遣われる筋合いなどないがな」
\tELSEIF A == 1
\t\tPRINTFORMW 「この子のためだけに耐えているんだ。おまえを許したわけじゃないからな」
\tELSE
\t\tPRINTFORMW 「視界に入るだけで息が詰まる。生まれるまでおとなしく離れていろ」
\tENDIF
CASE 21\t; 出産
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「はぁ、はぁ……っ。……この子に罪はない。だから、おまえの手になど渡さん……」
\tELSEIF A == 1
\t\tPRINTFORMW 「生まれたか……。おまえに似た顔なんか、見たくもないが……この子はボクが守る」
\tELSE
\t\tPRINTFORMW 「くっ……終わったぞ。さっさと部屋から出て行ってくれ」
\tENDIF
CASE 23\t; 育児
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「この子のそばに気安く寄るな。ボクひとりで十分に育てられる」
\tELSEIF A == 1
\t\tPRINTFORMW 「……おまえに抱かせる気などない。離れたところから見ていろ」
\tELSE
\t\tPRINTFORMW 「どんな経緯だろうと、この子はボクの子だ。おまえの好きにはさせん」
\tENDIF
CASE 22\t; 産褥
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「……体が落ち着くまでそっとしておけ。おまえの顔を見ると気が滅入る」
\tELSEIF A == 1
\t\tPRINTFORMW 「ひとりにしてくれ。この子と離れて、余計な不安を抱えたくないんだ」
\tELSE
\t\tPRINTFORMW 「見舞いのつもりか？　それなら出て行ってくれるのが一番の薬だ」
\tENDIF
CASEELSE
\tRETURN 1
ENDSELECT
RETURN 1


@KOJO_HATED_SELF_K62
; ▼状況: SELF系イベント（ふたなり発生等）の最中。
; ◆書き方: 個別の嫌悪フックがないSELF場面に共通する一言。信頼が壊れた後の距離と拒絶を出し、原因や出来事を推測しない。
; SELF時
A = RAND:3
IF A == 0
\tPRINTFORMW 「おまえを弟だと思って接していた自分が恥ずかしいよ……。もう近づくな」
ELSEIF A == 1
\tPRINTFORMW 「何を言われても、壊れた信頼は戻らない。今は必要なことだけにしてくれ」
ELSE
\tPRINTFORMW 「おまえのしてきたことを忘れた振りなどできるものか。ひとりにしておけ」
ENDIF
RETURN 1


@KOJO_HATED_UNDRESS_K62
; ▼状況: 嫌悪状態で服を脱がされた時。
; ◆書き方: 服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 嫌悪時の脱衣（服を脱がされた時）
; CFLAG:1299==0 が人生初回。表示後に呼び出し側で 1 になる。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「なっ、服に手をかけるな！　ボクが嫌だと言っているのが聞こえないのか！」
\tELSEIF A == 1
\t\tPRINTFORMW 「ふざけるなよ、貴様！　やって良いことと悪いことがあるだろう！　離せ！」
\tELSE
\t\tPRINTFORMW 「見ないでくれ……っ！　おまえなんかの前で脱がされるなんて我慢できるものか！」
\tENDIF
ELSE
\t; 2回目以降
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「また勝手に服を剥ぐ気か……！　何度やってもボクの答えは変わらんぞ！」
\tELSEIF A == 1
\t\tPRINTFORMW 「いい加減にしろよ！　嫌がる相手の服を引き剥がして楽しいのか！」
\tELSE
\t\tPRINTFORMW 「本当に最低だな……っ。抵抗する気力まで奪うつもりか、離せ！」
\tENDIF
ENDIF
RETURN 1"""

    text = replace_exact(text, old_hated_rest, new_hated_rest, "KOJO_HATED_REFUSAL..UNDRESS")

    # =========================================================
    # 3. @KOJO_NOCONSENT_* (plus @KOJO_NOCONSENT_COM20_MID_K62), @KOJO_HATED_CMDFAIL_K62, @KOJO_MEMORY_ERASE_K62
    # =========================================================
    old_noconsent_end = """@KOJO_NOCONSENT_COM20_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のまま正常位を実行した時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意の正常位（実行値不足のまま正常位を実行した時）
; 通常の正常位口上より先に呼ばれる。CFLAG:1297==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1297 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1297 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM2_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のまま尻を触られた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナル愛撫（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1293==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1293 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1293 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM6_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままキスをされた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のキス（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1294==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1294 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1294 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM11_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままバイブを挿入された時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のバイブ（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1295==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1295 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1295 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM13_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままアナルバイブを挿入された時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナルバイブ（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1296==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1296 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1296 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM22_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままアナルセックスをされた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナルセックス（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1298==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1298 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1298 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「」
\t\tELSE
\t\t\tPRINTFORMW 「」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_UNDRESS_K62
; ▼状況: 通常状態で、合意を得ずに服を脱がされた時。
; ◆書き方: 合意を得ずに服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 合意なしの脱衣（[850]で合意値に届かず脱がせた時）
; 通常の脱衣口上より先に呼ばれる。CFLAG:1299==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「」
\tELSEIF A == 1
\t\tPRINTFORMW 「」
\tELSE
\t\tPRINTFORMW 「」
\tENDIF
ELSE
\t; 2回目以降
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


@KOJO_HATED_CMDFAIL_K62
; ▼状況: コマンドが条件不足で実行できなかった時。
; ◆書き方: 条件不足でコマンドが実行できなかった時に言う一言。冷たい拒絶で。
;=========================================================
; コマンドが実行条件を満たせず失敗した時に呼ばれる（嫌悪時は拒絶口上の次に試される）。
; コマンド失敗時
A = RAND:3
IF A == 0
\tPRINTFORMW 「」
ELSEIF A == 1
\tPRINTFORMW 「」
ELSE
\tPRINTFORMW 「」
ENDIF
RETURN 1


;=========================================================
; 記憶消去用 @KOJO_MEMORY_ERASE_K
; アイテム98 使用時に呼ばれる。呼び出し時点では消去前の素質
; 呼び出し時点で消去前に獲得した素質は保持されている。判定は消去前の好感度（-100以下）で判定する。
; ▼状況: 記憶消去薬で主人公との記憶を消された直後。薬が効き始める間。
; ◆書き方: 記憶を消す恐怖と共に、直前の関係性の「名残」で分ける。
;   本人は理屈で理解できない（消去台詞で言及するのは方法論ではない）。
; 出力する場合は RETURN 1、未執筆の場合は RETURN 0。
;=========================================================
@KOJO_MEMORY_ERASE_K62
; 【執筆テンプレート】
;
;--- 親愛・相愛 ---
IF TALENT:TARGET:88 || TALENT:TARGET:89
\tPRINTFORMW 「」
\tRETURN 1
;--- 恋慕・恋人 ---
ELSEIF TALENT:TARGET:85 || TALENT:TARGET:153
\tPRINTFORMW 「」
\tRETURN 1
;--- 淫乱 ---
ELSEIF TALENT:TARGET:76
\tPRINTFORMW 「」
\tRETURN 1
;--- 嫌悪（好感度-100以下） ---
ELSEIF CFLAG:TARGET:2 <= -100
\tPRINTFORMW 「」
\tRETURN 1
;--- その他・通常 ---
ELSE
\tPRINTFORMW 「」
\tRETURN 1
ENDIF"""

    new_noconsent_end = """@KOJO_NOCONSENT_COM20_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のまま正常位を実行した時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意の正常位（実行値不足のまま正常位を実行した時）
; 通常の正常位口上より先に呼ばれる。CFLAG:1297==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1297 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「ふざけるな、貴様！　ボクが嫌だと言っているのに、力ずくで押し切るつもりか！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめろ！　やって良いことと悪いことがあるだろう！　今すぐ離れろ！」
\t\tELSE
\t\t\tPRINTFORMW 「おまえなど弟でも何でもない……！　そんな真似をしたら一生許さんぞ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また聞き分けのない真似をする気か……！　何度言わせれば止まるんだ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「嫌だと言っているのに押さえつけるとは、本当に救いようのない卑劣漢だな……！」
\t\tELSE
\t\t\tPRINTFORMW 「くそっ……力を抜いたら負けだと思え……でも、おまえを許す日は絶対に来ない！」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1297 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「な、なんだよ弟くん……っ！　ボクはまだいいなんて言っていないぞ、待ってくれ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「冗談なら笑えないぞ！　お姉ちゃんの気持ちを無視して、何をする気だ！」
\t\tELSE
\t\t\tPRINTFORMW 「やだっ、急に押さえつけるな……！　おまえなら話を聞いてくれると思ってたのに！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また強引に押し切るつもりか……！　返事も待てないのかよ、弟くん！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめろって言ってるだろうが……っ！　いい加減にしてくれ！」
\t\tELSE
\t\t\tPRINTFORMW 「何度目だろうと嫌なものは嫌だ！　これ以上は本当に見損なうぞ！」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM20_MID_K62
; 正常位の強制実行中、EVENT_Mの描写直後に表示する本人の台詞。
IF CFLAG:2 <= -100
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「どけっ、離れろ……っ！　ボクの声など聞こえない振りか、貴様！」
\tELSEIF A == 1
\t\tPRINTFORMW 「くそっ……やって良いことと悪いことがあるだろう……！　今すぐ止めろ！」
\tELSE
\t\tPRINTFORMW 「力ずくで押さえつけて勝った気になるなよ……っ！　絶対に許さん！」
\tENDIF
ELSE
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「待ってくれ……っ、弟くん、本当に嫌なんだってば！　止めろよぉ……！」
\tELSEIF A == 1
\t\tPRINTFORMW 「やだぁっ……！　なんで話を聞いてくれないんだよ……今すぐ離れてくれ！」
\tELSE
\t\tPRINTFORMW 「うそだろ……っ！　おまえにこんなことされたくない、やめてくれ……！」
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM2_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のまま尻を触られた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナル愛撫（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1293==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1293 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「うひっ……どこに触ってるんだ、貴様！　今すぐ手をどけろ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「気色悪い真似をするな！　そんなところまで勝手に触らせるか！」
\t\tELSE
\t\t\tPRINTFORMW 「ふざけるなよ……！　人の尊厳を踏みにじることしかできないのか！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またそこかよ……っ！　いい加減にしろ、気持ち悪い！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「何度嫌だと言っても学ぶ気がないようだな。手を離せ！」
\t\tELSE
\t\t\tPRINTFORMW 「触られるたびに吐き気がする。さっさと止めろ」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1293 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「ひゃっ……どこ触ってるんだよ、弟くん！　そこは駄目だ、離せ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「ちょ、待って……そんなところ急に乱暴に触るなよ！」
\t\tELSE
\t\t\tPRINTFORMW 「やだぁっ！　びっくりするだろうが、ふざけるのも大概にしろ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またそこを狙うのかよ……！　嫌だって言ってるのにやめてくれ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「うぅっ……慣れるわけないだろう、離せよ弟くん！」
\t\tELSE
\t\t\tPRINTFORMW 「人の話を聞かずに触ってくるな！　本気で怒るぞ！」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM6_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままキスをされた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のキス（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1294==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1294 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「んぶっ……離れろ、貴様！　おまえに唇まで汚される覚えはない！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「気持ち悪い……っ！　よくも無理やり口を塞いでくれたな！」
\t\tELSE
\t\t\tPRINTFORMW 「ふざけるな！　親愛の真似事をするくらいなら消えろ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また無理やりかよ……！　おまえに触れられた口を洗いたい気分だ」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめろ、顔を近づけるな！　何度奪っても心は動かんぞ！」
\t\tELSE
\t\t\tPRINTFORMW 「っ……不快極まりない。さっさとその顔をどけろ」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1294 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「んむっ……ちょ、いきなり何をするんだ弟くん！？　心の準備もなしに！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「わっ、待って……！　こういうのはちゃんと順序があるだろうが！」
\t\tELSE
\t\t\tPRINTFORMW 「びっくりしたな……！　無理やり奪うなんて、らしくないぞ」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またいきなりかよ！　ちゃんと言葉で伝えてからにしろと前に言っただろう！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「んっ……勝手に口を塞ぐな！　お姉ちゃんだって恥ずかしいんだからな！」
\t\tELSE
\t\t\tPRINTFORMW 「もう、強引すぎるぞ……今はまだ受け止めきれないってば」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM11_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままバイブを挿入された時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のバイブ（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1295==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1295 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「いやっ……そんなものを押し込むな！　おまえは鬼畜か、貴様！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめろ、近づけるなっ！　どこまでボクを玩具扱いする気だ！」
\t\tELSE
\t\t\tPRINTFORMW 「くそっ……離せ！　こんな辱め、絶対に許さないぞ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またこれか……！　人を痛めつけて楽しいのかよ、最低だな！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「抜いてくれっ……嫌だと言っているのが聞こえないのか！」
\t\tELSE
\t\t\tPRINTFORMW 「何度されても慣れるものか……おまえの手つきも顔も全部嫌いだ！」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1295 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「まっ、待ってくれ弟くん！　そんなものを急に使わないでくれ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「ひゃっ……嫌だ、怖いよ……！　まだそんな心の準備できてない！」
\t\tELSE
\t\t\tPRINTFORMW 「無理やりは駄目だぞ……っ！　お願いだから今は仕舞ってくれ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また出すのかよ……！　ボクが嫌がっているの、知っているはずだろう！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やだぁ……っ、乱暴に押し込まないでくれ！　止まって！」
\t\tELSE
\t\t\tPRINTFORMW 「これだけは本当に苦手なんだってば……話を聞いてくれよ！」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM13_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままアナルバイブを挿入された時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナルバイブ（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1296==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1296 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「や、やめろ……っ！　そんな場所へ押し込むな、正気か貴様！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「いやだぁっ！　絶対に嫌だ、今すぐ離れろ！」
\t\tELSE
\t\t\tPRINTFORMW 「ボクを人間扱いする気すらないのか！　恥を知れ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またこれか……！　おまえにだけは絶対に屈しないからな！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめろって言ってるだろうが……っ！　さっさと抜き取れ！」
\t\tELSE
\t\t\tPRINTFORMW 「気色が悪い……本当に救いようのない奴だな、おまえは」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1296 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「うそだろ、弟くん……！？　そこは無理だ、お願いだから止めてくれ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「ひっ……待って、そんなの入れる場所じゃないだろう！　怖いよぉ……！」
\t\tELSE
\t\t\tPRINTFORMW 「嫌だ、それだけは勘弁してくれ！　話せば分かるはずだろう！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「またそこへ使う気か……っ！　ボクの拒絶が見えないのかよ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やだぁ……っ、何度目でも慣れないし無理だ！　離れてくれ！」
\t\tELSE
\t\t\tPRINTFORMW 「冗談じゃ済まないんだぞ……今すぐやめてくれ！」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_COM22_K62
; ▼状況: 実行判定で合意を得られなかったが、非合意のままアナルセックスをされた時。
; ◆書き方: 非合意でされた時の一言。嫌悪時（好感度-100以下）とそれ以外、初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 非合意のアナルセックス（実行値不足のまま実行した時）
; 通常の口上より先に呼ばれる。CFLAG:1298==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:2 <= -100\t; 【[好感度]<=-100】
\tIF CFLAG:1298 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「やめろ、貴様！　後ろからだなんて……どこまでボクを踏みにじる気だ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「いやだぁっ！　今すぐ離れろ、絶対に許さないからな！」
\t\tELSE
\t\t\tPRINTFORMW 「こんな屈辱を受けて黙っていると思うなよ……！　手を引き下がれ！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また無理やりか……！　何度繰り返してもおまえを軽蔑するだけだ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「嫌だと言っているのに止めないなんて……本当に最低だな！」
\t\tELSE
\t\t\tPRINTFORMW 「くそっ……さっさと終わらせて消えろ。吐き気がする」
\t\tENDIF
\tENDIF
ELSE
\tIF CFLAG:1298 == 0
\t\t; 初回
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「待て、弟くん……っ！　そっちは駄目だ、ボクはまだ怖いんだよ……！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やだぁ……急に押さえつけないでくれ！　ちゃんと話し合おう！」
\t\tELSE
\t\t\tPRINTFORMW 「お願いだ、止まってくれ……おまえならこんな無理はしないと思ってたのに！」
\t\tENDIF
\tELSE
\t\t; 2回目以降
\t\tA = RAND:3
\t\tIF A == 0
\t\t\tPRINTFORMW 「また強引にするのかよ……っ！　いい加減にしてくれ！」
\t\tELSEIF A == 1
\t\t\tPRINTFORMW 「やめてくれってば……そっちばかり狙わないでくれよぉ！」
\t\tELSE
\t\t\tPRINTFORMW 「ボクの気持ちを聞かずに進めるな……本当に怒るぞ！」
\t\tENDIF
\tENDIF
ENDIF
RETURN 1

@KOJO_NOCONSENT_UNDRESS_K62
; ▼状況: 通常状態で、合意を得ずに服を脱がされた時。
; ◆書き方: 合意を得ずに服を脱がされた時の一言。初回と2回目以降で分ける。
;---------------------------------------------------------
; Part 13追加: 合意なしの脱衣（[850]で合意値に届かず脱がせた時）
; 通常の脱衣口上より先に呼ばれる。CFLAG:1299==0 が人生初回。
;---------------------------------------------------------
IF CFLAG:1299 == 0
\t; 初回
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「ちょ、待ってくれ弟くん！　急に服に手をかけるな、恥ずかしいだろうが！」
\tELSEIF A == 1
\t\tPRINTFORMW 「うひゃっ……やめてくれ、まだ心の準備ができてないんだよ！」
\tELSE
\t\tPRINTFORMW 「だめだ！　お姉ちゃんの許しもなしに勝手に脱がすのは反則だぞ！」
\tENDIF
ELSE
\t; 2回目以降
\tA = RAND:3
\tIF A == 0
\t\tPRINTFORMW 「また勝手に脱がすのかよ！　ちゃんと返事を待てとあれほど言っただろう！」
\tELSEIF A == 1
\t\tPRINTFORMW 「やだぁっ、せめて自分で脱がせてくれよ……強引すぎるぞ！」
\tELSE
\t\tPRINTFORMW 「もう、聞く耳を持ってくれないのか……！　手を引きなさい！」
\tENDIF
ENDIF
RETURN 1


@KOJO_HATED_CMDFAIL_K62
; ▼状況: コマンドが条件不足で実行できなかった時。
; ◆書き方: 条件不足でコマンドが実行できなかった時に言う一言。冷たい拒絶で。
;=========================================================
; コマンドが実行条件を満たせず失敗した時に呼ばれる（嫌悪時は拒絶口上の次に試される）。
; コマンド失敗時
A = RAND:3
IF A == 0
\tPRINTFORMW 「……無様だな。おまえの思い通りになどなるものか」
ELSEIF A == 1
\tPRINTFORMW 「条件すら満たせないのか？　無駄な足掻きはやめて引っ込め」
ELSE
\tPRINTFORMW 「できないことを無理に押し通そうとするな。目障りだ」
ENDIF
RETURN 1


;=========================================================
; 記憶消去用 @KOJO_MEMORY_ERASE_K
; アイテム98 使用時に呼ばれる。呼び出し時点では消去前の素質
; 呼び出し時点で消去前に獲得した素質は保持されている。判定は消去前の好感度（-100以下）で判定する。
; ▼状況: 記憶消去薬で主人公との記憶を消された直後。薬が効き始める間。
; ◆書き方: 記憶を消す恐怖と共に、直前の関係性の「名残」で分ける。
;   本人は理屈で理解できない（消去台詞で言及するのは方法論ではない）。
; 出力する場合は RETURN 1、未執筆の場合は RETURN 0。
;=========================================================
@KOJO_MEMORY_ERASE_K62
; 【執筆テンプレート】
;
;--- 親愛・相愛 ---
IF TALENT:TARGET:88 || TALENT:TARGET:89
\tPRINTFORMW 「……あれ、誰だ……？　胸の奥がこんなにも痛むのに、名前が思い出せないんだ……弟くん……？」
\tRETURN 1
;--- 恋慕・恋人 ---
ELSEIF TALENT:TARGET:85 || TALENT:TARGET:153
\tPRINTFORMW 「……頭がぼんやりするな。大切な何かを忘れたような気がして、妙に心細いぞ……」
\tRETURN 1
;--- 淫乱 ---
ELSEIF TALENT:TARGET:76
\tPRINTFORMW 「ん……なんだ、この体が覚えている熱は……。頭では誰なのか追いつかないのに……」
\tRETURN 1
;--- 嫌悪（好感度-100以下） ---
ELSEIF CFLAG:TARGET:2 <= -100
\tPRINTFORMW 「……っ、なんだおまえは。名前も顔も霞んで見えるのに、背中が冷たく拒絶している……」
\tRETURN 1
;--- その他・通常 ---
ELSE
\tPRINTFORMW 「……むぅ、少し意識が飛んでいたか？　ま、気にするほどのことでもないさ」
\tRETURN 1
ENDIF"""

    text = replace_exact(text, old_noconsent_end, new_noconsent_end, "KOJO_NOCONSENT..MEMORY_ERASE")

    write_cp932_crlf(TARGET, text)

    # Verification
    lines = text.splitlines()
    # Count empty slots outside @KOJO_ASSI_COM_K62
    assi_start = next(i for i, l in enumerate(lines) if l.startswith("@KOJO_ASSI_COM_K62"))
    assi_end = next(i for i, l in enumerate(lines) if l.startswith("@KOJO_HATED_REFUSAL_K62"))
    rem_non_assi = [
        (i + 1, l)
        for i, l in enumerate(lines)
        if not (assi_start <= i < assi_end)
        and ('PRINTFORMW 「」' in l or l.strip() in ("PRINTFORML", "PRINTFORML "))
        and not l.lstrip().startswith(";")
    ]
    rem_assi = [
        (i + 1, l)
        for i in range(assi_start, assi_end)
        if ('PRINTFORMW 「」' in lines[i] or lines[i].strip() in ("PRINTFORML", "PRINTFORML "))
        and not lines[i].lstrip().startswith(";")
    ]
    print(f"Batch 2 complete. Non-ASSI empty slots: {len(rem_non_assi)}, ASSI empty slots: {len(rem_assi)}")
    if rem_non_assi:
        for ln, l in rem_non_assi:
            print("  EMPTY:", ln, l)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
