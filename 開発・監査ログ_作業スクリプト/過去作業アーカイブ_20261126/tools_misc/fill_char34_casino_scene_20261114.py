# -*- coding: utf-8 -*-
"""Fill CHAR34's casino dialogue using the scene's live branches and call timing."""
from pathlib import Path
import re


CHAR_PATH = Path("ERB/CHAR/CHAR_34_桐島かいり_新設.ERB")
CASINO_PATH = Path("ERB/CASINO_UNDERGROUND_裏カジノ.ERB")
CHAR_MARK = "; CHAR34_CASINO_SCENE_20261114"


BRANCHES = {
    0: [
        ("CFLAG:TARGET:2 <= -100", "嫌悪（信頼が崩れた後。原因を推測せず今の拒絶を言う）", [
            "転校生くん、かいりが怖がってるのを知ってますのに……どうして、支配人さんの隣に立ってますの？",
            "かいりが困ったときは、いつも話を聞いてくれたのに……今日は、声が届きませんの？",
            "お願いですの、そんなふうに目をそらさないで。かいり、転校生くんに見捨てられるのがいちばん怖いんですの",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "相愛／親愛", [
            "転校生くん、かいりがここにいるのを見ていてください……それだけで、まだ立てますの",
            "いつもかいりが困ると先に気づいてくれましたのに……今は、どうしてそんなに遠いんですの？",
            "こわいですの……でも、転校生くんがここにいてくれるなら、かいり、まだ頼ってもいいんですの？",
        ]),
        ("TALENT:TARGET:85", "恋慕", [
            "ふぇっ!?　ち、ちょっと待ってください、かいりはそんな話聞いてませんの！",
            "転校生くん、これって何かの間違いですの？　かいり、ここから帰りたいですの！",
            "いやですの、いや……転校生くんのそばを離れたくありませんの！",
        ]),
        ("TALENT:TARGET:76", "淫乱", [
            "こんなに息が詰まるのに……かいりの頬、熱いですの。どうしてですの？",
            "怖いはずなのに、どきどきが止まりませんの……かいり、こんな顔を見せたくないですの",
            "あのひとたちの目が怖いですのに、胸の奥が騒いで……かいり、困ってますの",
        ]),
        (None, "通常・その他", [
            "ちょ、ちょっと！　返済の話なら、かいりにも説明してくださいですの！",
            "支配人さん、かいりに触らないで！　かいりは何も聞いてませんの！",
            "転校生くん、冗談ですのよね？　ねぇ、ちゃんと言ってください！",
        ]),
    ],
    1: [
        ("CFLAG:TARGET:2 <= -100", "嫌悪（羞恥と、かつての信頼への痛み）", [
            "支配人さん、かいりはどこにも行きたくありませんの！　そんな目で見ないでください！",
            "こんな目で見られてるのに、転校生くんは平気な顔なんですの？　かいり、もう信じられません",
            "止めてって言ってますの！　かいりの声を、今度こそ聞いてください",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "相愛／親愛", [
            "転校生くん、かいりの手を握っていてください。見られてるだけで、膝が笑ってしまいますの",
            "こんなに顔が熱いのに……転校生くんがそばにいると思うと、まだ立っていられますの",
            "みんなの目がこわいですの。かいりだけを見ていてください……お願いですの",
        ]),
        ("TALENT:TARGET:85", "恋慕", [
            "ひゃっ！　光がまぶしすぎますの、かいり、どこを見たらいいんですの？",
            "転校生くん、こっちに来て……いえ、そんなこと言えるわけありませんの",
            "かいりの顔、見ないでほしいですの！　でも、ひとりにしないで……",
        ]),
        ("TALENT:TARGET:76 || ((TALENT:TARGET:70 || TALENT:TARGET:79 || TALENT:TARGET:80 || ABL:TARGET:1 >= 4 || ABL:TARGET:8 >= 3) && ABL:TARGET:7 >= 3)", "淫乱系／露出癖Lv3以上かつ欲情可能", [
            "みんなに見られてるだけなのに、体がそわそわして……かいり、どうしたらいいですの？",
            "恥ずかしくて隠れたいのに、熱が消えませんの……こんな自分、見ないでください",
            "転校生くん、かいりの頬が赤いのは怖いからですの……たぶん、そうですの",
        ]),
        (None, "通常・その他", [
            "あっ、腕をつかまないで！　かいり、ちゃんと歩けますの！",
            "見ないでくださいっ、かいりをそんなふうに見ないで！",
            "客席の声が頭の中まで響いて……かいり、帰りたいですの！",
        ]),
    ],
    2: [
        ("CFLAG:TARGET:2 <= -100", "嫌悪（痛みと、助けを求めた相手への拒絶）", [
            "さっきから呼んでも返事がないんですの……かいりの声、聞こえてますでしょう？",
            "かいり、息も整わないのに……転校生くんは、まだ見ているだけなんですのね",
            "……もう、頼る相手を間違えましたのね。かいり、助けなんて待ちません",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "相愛／親愛", [
            "かいりの膝が震えて止まりませんの……転校生くん、名前を呼んでくれます？",
            "息を整えるのも苦しいですの……でも、転校生くんの声が聞こえたら、少し踏ん張れますの",
            "かいりを支えてください……せめて、ひとりじゃないって思わせてほしいですの",
        ]),
        ("TALENT:TARGET:85", "恋慕", [
            "う、ううっ……かいり、手に力が入らなくて……こわいですの",
            "転校生くん、かいりのほうを見ないで……見て。どちらも恥ずかしくて決められませんの",
            "お願いですの、かいりの話を聞いてください……笑い声で、頭がいっぱいですの",
        ]),
        ("TALENT:TARGET:76 || TALENT:TARGET:79 || ((TALENT:TARGET:70 || TALENT:TARGET:80 || ABL:TARGET:1 >= 4 || ABL:TARGET:8 >= 3) && ABL:TARGET:8 >= 2)", "淫乱／マゾ系／マゾっ気Lv2以上かつ欲情可能", [
            "恥ずかしくて身体がぞくっとして……こんな声が出るなんて、かいりいやですの",
            "さっきから身体が熱くて……怖いのか、恥ずかしいのか、もうわからないですの",
            "転校生くん、かいりのこの声は聞かないで……あっ、でも、離れないでください",
        ]),
        (None, "通常・その他", [
            "ひっ、近づかないで……！　もう少しだけ、かいりに息をさせてください！",
            "手足がふるえて立っていられないですの……誰か、お願いですの！",
            "かいり、もう笑えませんの……その人たちを、近づけないで！",
        ]),
    ],
    3: [
        ("CFLAG:TARGET:2 <= -100", "嫌悪（屈辱と、過去の信頼が崩れた痛み）", [
            "客席の笑いが止まらなくて、かいりの心まで小さくなるみたいですの……もう聞きたくありません",
            "転校生くん、あのひとたちを止めてください。かいり、もう息ができませんの",
            "やめて……転校生くんに助けてほしいなんて、もう思いたくないんですの",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "相愛／親愛", [
            "かいり、もう腕を動かすのもつらくて……それでも、転校生くんの名前を呼んでしまいますの",
            "ここから先は見ないでください。転校生くんの目に、こんなかいりを残したくありませんの",
            "転校生くん、かいりの手を握って……最後まで、ここにいてください",
        ]),
        ("TALENT:TARGET:85", "恋慕", [
            "かいり、かいり……まだ帰れるんですの？　誰か、返事をしてください……",
            "転校生くん、かいりを連れて帰って……お願いですの、もういや……",
            "あの笑い声と客の声が重なって……かいり、息ができませんの",
        ]),
        ("TALENT:TARGET:76", "淫乱", [
            "怖いのに、身体が熱くて……そんな自分がいちばん嫌ですの",
            "ぞくぞくするのに涙が出ますの……かいり、何が起きているのかわからないですの",
            "転校生くん、見ないで……でも、ひとりにしないでください",
        ]),
        (None, "通常・その他", [
            "何を聞かれても答えませんの……かいりのことを勝手に値踏みしないで",
            "怖い、いや、もうやめて……かいり、帰りたいですの！",
            "息が……だめ、声が出ない……誰か、助けてください",
        ]),
    ],
    4: [
        ("CFLAG:TARGET:2 <= -100", "嫌悪（限界間近の恐怖と裏切りへの怒り）", [
            "転校生くん、かいりはもう立っていられないですの……どうか、ここで終わりにしてください",
            "客席のざわめきが耳に残って……次の声が聞こえるだけで息がつまりますの",
            "やめて……かいりを、あのひとたちのところへ置いていかないで……",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "相愛／親愛", [
            "転校生くん、かいりの声が聞こえたら……手を握ってください。最後まで離さないで",
            "こわいですの、手も足も震えて……それでも、かいりは転校生くんの名前を呼べますの",
            "かいりのこと、見失わないで……どんなになっても、転校生くんのところへ帰りたいですの",
        ]),
        ("TALENT:TARGET:85", "恋慕", [
            "あ、あのひとたち……こっちへ来るんですの？　転校生くん、ひとりにしないで",
            "足が動きませんの……もう、こわいって言う力も……",
            "かいり、おうちに帰りたいですの……毛布にくるまって、何も見ずにいたいですの",
        ]),
        ("TALENT:TARGET:76", "淫乱", [
            "みんなの声にあおられて、身体が熱い……かいり、どうして涙が出ますの？",
            "ぞくぞくして、痛くて……もう、何が嫌なのかもわからなくなりそうですの",
            "転校生くん、かいりを見ないで……笑わないで……でも、ひとりにはしないで",
        ]),
        (None, "通常・その他", [
            "近づかないで！　かいり、もう立ってるだけで精いっぱいですの！",
            "かいりの声が震えて……やめて、やめてください！",
            "お願いですの、あのひとたちのところへ置いていかないで！",
        ]),
    ],
    5: [
        ("CFLAG:TARGET:786 > 5 && CFLAG:TARGET:2 <= -100", "Phase 5+反復・嫌悪（意識の残りに出る断片）", [
            "……転校生くん……かいりが、呼んでるのに……",
            "……どうして、また……いや……",
            "……ゆる、さ……な……",
        ]),
        ("CFLAG:TARGET:786 > 5", "Phase 5+反復（崩壊後の呻き・断片）", [
            "……う、ぁ……",
            "……かい、り……ここ……？",
            "……マルちゃん……おうち……",
        ]),
        ("CFLAG:TARGET:2 <= -100", "Phase 5初回・嫌悪（最後の抵抗と信頼の断絶）", [
            "転校生くん……その声だけは、まだ覚えてますの……どうして、こんな……",
            "そんな顔をしないで……なんて、もう言える立場でもありませんのね……",
            "かいりの言葉を聞いてください……そんなこと、望んでませんの！",
        ]),
        ("(TALENT:TARGET:89 || TALENT:TARGET:88) && CFLAG:TARGET:2 >= 8000 && ABL:TARGET:0 >= 5 && (ABL:TARGET:1 >= 5 || ABL:TARGET:6 >= 5)", "Phase 5初回・完璧な愛（本体と同じ到達条件）", [
            "かいり、転校生くんと笑ってた時間を忘れたくない……どんな声になっても、名前を呼びたいですの",
            "こわいですの、体がふるえて……でも、かいりの心から転校生くんを消したくありませんの",
            "かいりのこと、見失わないで……いつか、転校生くんのところへ帰りたいですの",
        ]),
        ("TALENT:TARGET:76 || TALENT:TARGET:70 || TALENT:TARGET:79 || TALENT:TARGET:80 || ABL:TARGET:1 >= 4 || ABL:TARGET:8 >= 3", "Phase 5初回・欲情可能（恐怖と混乱を保つ）", [
            "痛いのに熱くて……かいり、どんな声を出してるのかもうわかりませんの",
            "やめて……やめてください……あっ、いや……かいりの言葉を聞いて……",
            "あのひとたちの声がするのに、身体がぞくぞくして……かいり、こわいですの",
        ]),
        (None, "Phase 5初回・通常（最後の抵抗と絶望）", [
            "転校生くん、止めて……かいり、もう声が出なくなる前に……",
            "いやですの、ここから連れて帰って……かいり、もう立っていられませんの",
            "息が入らない……かいり、もう……忘れないでください……",
        ]),
    ],
    6: [
        ("CFLAG:TARGET:2 <= -100", "壊れきった状態・嫌悪の残滓（呻き・断片のみ）", [
            "……てん、こうせいくん……どうして……",
            "……ゆる、さな……",
            "……いや……こないで……",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "壊れきった状態・相愛／親愛の残滓（呻き・断片のみ）", [
            "……転校生くん……そこに、いる……？",
            "……かいり、まだ……",
            "……マルちゃん……かいり……かえ……",
        ]),
        (None, "壊れきった状態・その他（呻き・断片のみ）", [
            "……ん、う……",
            "……や……だ……",
            "……かえ、り……たい……",
        ]),
    ],
    7: [
        ("CFLAG:TARGET:2 <= -100", "精算・生贄後・嫌悪（今の恐怖と過去の関係）", [
            "転校生くん、そっとして……その手が、今は怖いんですの",
            "かいりが助けてって言ったのに……まだ、息がうまくできませんの",
            "まだ周りの声が耳から離れませんの……歩くたびに身体がふるえて、うまく息ができません",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "精算・生贄後・相愛／親愛", [
            "かいり、まだ震えてますの……転校生くんの声を、もう少し聞かせてください",
            "おうちに帰ったら、手を握っていて……今は、ひとりにしないでほしいですの",
            "怖かったですの……転校生くんの顔を見たら、やっと泣けてきましたの",
        ]),
        ("TALENT:TARGET:85", "精算・生贄後・恋慕", [
            "ひっ、転校生くん……近くにいてほしいけど、まだ触らないでください",
            "かいりの声、ひどいですの……恥ずかしいけど、笑わないでください",
            "かいり、少しだけ休みたいですの。まだ力が戻りません",
        ]),
        (None, "精算・生贄後・通常", [
            "帰りますの……何も聞かないで。今は歩くのもつらいですの",
            "見ないでください。かいり、今は顔を上げられませんの",
            "さっきの声も顔も忘れてください……お願いしますの",
        ]),
    ],
    8: [
        ("CFLAG:TARGET:2 <= -100", "精算・無事帰還・嫌悪（警戒を保つ）", [
            "借金は返せたんですのね……でも、転校生くんとふたりで帰るのは嫌ですの",
            "先に行かないで。転校生くんの背中を見失うのも怖いのに、近くにいるのもこわいですの",
            "いまは転校生くんの声を聞くのもつらいですの……少し黙って帰らせてください",
        ]),
        ("TALENT:TARGET:89 || TALENT:TARGET:88", "精算・無事帰還・相愛／親愛", [
            "誰も呼びに来なくて、よかったですの……転校生くん、かいりの手、まだ冷たいですの",
            "心配しましたの。あんなに大きなお金が動くところを見て、転校生くんまで遠くに行きそうで……",
            "今日はおうちまで送ってください。道中、転校生くんのお話を聞いていたいですの",
        ]),
        ("TALENT:TARGET:85", "精算・無事帰還・恋慕", [
            "ここを出られて、ほっとしましたの……帰り道は、少し一緒に歩いてもいいですか？",
            "あの声、まだ耳に残ってますの……今日は明るいところで、少し休みたいですの",
            "かいり、こんなに震えてますのに……転校生くんが隣にいると安心しますの",
        ]),
        (None, "精算・無事帰還・通常", [
            "大丈夫って言いたいですけど、まだ手が震えてますの……少し座ってもいいですか",
            "こんなところへ来るなら、次からはかいりに先に言ってください！　心配しましたのよ",
            "もう今日は帰りますの。転校生くん、まっすぐ帰りますよ！",
        ]),
    ],
}


def make_chain(groups):
    out=[]
    for j,(condition,label,texts) in enumerate(groups):
        if len(texts)!=3:
            raise ValueError(f"{label}: expected 3 RAND leaves")
        out.append(f";▼発生条件: {label}")
        out.append(("IF " if j==0 else "ELSEIF ")+condition if condition else "ELSE")
        out += [
            "\tA = RAND:3",
            "\tIF A == 0",
            f"\t\tPRINTFORMW 「{texts[0]}」",
            "\tELSEIF A == 1",
            f"\t\tPRINTFORMW 「{texts[1]}」",
            "\tELSE",
            f"\t\tPRINTFORMW 「{texts[2]}」",
            "\tENDIF",
        ]
    out.append("ENDIF")
    return out


def apply():
    char_bytes=CHAR_PATH.read_bytes()
    char_text=char_bytes.decode("cp932")
    casino_bytes=CASINO_PATH.read_bytes()
    casino_text=casino_bytes.decode("cp932")
    if CHAR_MARK in char_text:
        raise SystemExit("This task patch is already applied; inspect before rerunning.")

    start=char_text.index("@KOJO_CASINO_SACRIFICE_K1, ARG")
    p3=char_text.index("@SELF_KOJO_ADD_K1",start)
    func_end=char_text.rfind(";=========================================================",start,p3)
    if func_end<0:
        raise ValueError("Could not locate the Part 3 section boundary.")
    old_func=char_text[start:func_end]
    lines=old_func.splitlines()
    case_starts=[]
    for i,line in enumerate(lines):
        m=re.match(r"^\s*CASE\s+(\d+)\s*$",line)
        if m: case_starts.append((int(m.group(1)),i))
    if [n for n,_ in case_starts]!=list(range(9)):
        raise ValueError(f"Expected CASE 0..8, got {case_starts}")
    endselect=max(i for i,line in enumerate(lines) if line.strip()=="ENDSELECT")
    header=lines[:case_starts[0][1]]
    select_idx=next(i for i,line in enumerate(header) if line.strip()=="SELECTCASE ARG")
    header=header[:select_idx]+[
        CHAR_MARK,
        "; ▼発生条件: 意識がない場合は発話しない。ARG0で既に壊れきっている場合も発話しない。",
        "IF BASE:TARGET:0 <= 0",
        "\tRETURN 0",
        "ENDIF",
        "IF ARG == 0 && IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "\tRETURN 0",
        "ENDIF",
        "SELECTCASE ARG",
    ]
    new_lines=header
    for idx,(case_no,case_start) in enumerate(case_starts):
        case_end=case_starts[idx+1][1] if idx+1<len(case_starts) else endselect
        first_if=next(i for i in range(case_start+1,case_end) if lines[i].lstrip().startswith("IF "))
        new_lines.extend(lines[case_start:first_if])
        new_lines.extend(make_chain(BRANCHES[case_no]))
        new_lines.append("")
    new_lines.extend(lines[endselect:])
    new_func="\r\n".join(new_lines).rstrip("\r\n")+"\r\n\r\n"
    new_char_text=char_text[:start]+new_func+char_text[func_end:]
    new_char_bytes=new_char_text.encode("cp932")
    dialogue_lines=re.findall(r'(?m)^\s*PRINTFORMW 「([^」]+)」\s*$',new_func)
    expected=sum(len(groups)*3 for groups in BRANCHES.values())
    if len(dialogue_lines)!=expected:
        raise ValueError(f"Expected {expected} dialogue leaves, got {len(dialogue_lines)}")
    if len(set(dialogue_lines))!=expected:
        raise ValueError("Duplicate dialogue inside casino function.")
    if any("~" in line for line in dialogue_lines):
        raise ValueError("Halfwidth tilde found in dialogue.")
    if new_char_bytes.count(b"\n")!=new_char_bytes.count(b"\r\n"):
        raise ValueError("Lone LF found in character ERB.")

    penalty_start=casino_text.index("@UNDERGROUND_STAGE_PENALTY, ARG")
    settlement_start=casino_text.index("@UNDERGROUND_SETTLEMENT, ARG",penalty_start)
    stage_text=casino_text[penalty_start:settlement_start]
    case4_start=stage_text.index("\n\tCASE 4")
    caseelse_start=stage_text.index("\n\tCASEELSE",case4_start)
    phase4_text=stage_text[case4_start:caseelse_start]
    phase5plus_text=stage_text[caseelse_start:]
    dispatch="TRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, ARG"
    phase5plus_dispatch="TRYCALLFORM KOJO_CASINO_SACRIFICE_K{NO:TARGET}, 5"
    if dispatch not in phase4_text:
        raise ValueError("Phase 4 must preserve the live ARG value 4.")
    if phase5plus_dispatch not in phase5plus_text:
        raise ValueError("Phase 5+ must dispatch to character ARG 5.")
    new_casino_bytes=casino_text.encode("cp932")
    if new_casino_bytes.count(b"\n")!=new_casino_bytes.count(b"\r\n"):
        raise ValueError("Lone LF found in casino ERB.")

    # Encode fully before truncating the CP932 character destination.
    with CHAR_PATH.open("wb") as f:
        f.write(new_char_bytes)
    print(f"casino ARG0-8 branches: {sum(len(v) for v in BRANCHES.values())}")
    print(f"RAND:3 dialogue leaves: {expected}")
    print("Verified Phase 4 uses ARG and Phase 5+ uses ARG 5.")


if __name__=="__main__":
    apply()
