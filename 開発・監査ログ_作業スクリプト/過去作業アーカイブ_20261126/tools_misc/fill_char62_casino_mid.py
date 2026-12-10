# -*- coding: utf-8 -*-
import re
from pathlib import Path

ERB_PATH = Path("ERB/CHAR/CHAR_62_黒森すず_新設.ERB")

SLOTS = [
    # CASE 1: Phase 1 行為中 (15)
    # 意識消失・完全損壊
    "……っ、寒、い……",
    "……う、ぁ……",
    "……まぶし、い……",
    # 相愛/親愛
    "腕を離せ……っ、こんな姿、誰にも見せる気はないのに",
    "眩しくて……恥ずかしくて、顔が熱い……っ",
    "笑うなよ……っ、弟くんの前で、こんな……",
    # 恋慕
    "やだ、カメラを向けるな……っ、見ないでよぉ……！",
    "冷たい……っ、腕で隠しても、視線が刺さって……",
    "弟くん……どうして、止めてくれないんだ……っ",
    # 淫乱系・露出癖
    "ひゃっ……っ、そんなに近くで睨むみたいに見て……",
    "視線が肌に絡みついて、ぞくぞくする……っ",
    "だめだ……息が熱くなって、隠す手まで震えてる……",
    # 通常
    "きゃあっ!?　やめてよぉ、そんな乱暴に引っ張るな……っ！",
    "見るな、この変態どもめ……っ！　近寄るな！",
    "くそっ、寒くて……っ、早く手を放せよ……！",

    # CASE 2: Phase 2 行為中 (15)
    # 意識消失・完全損壊
    "……っ、い、た……",
    "……んぅ……",
    "……つめ、たい……",
    # 相愛/親愛
    "くっ……勝手に触るなっ、その汚い手をどけろ……！",
    "縄が食い込んで……っ、それでも、声だけは漏らさないぞ……",
    "びくって、跳ねただけだ……っ、勘違いするなよ……！",
    # 恋慕
    "動けないのに……そんな所まで触るなよぉ……っ！",
    "やだ、痛い……っ、誰か、この手を解いてくれ……",
    "ひぁっ……っ、変な声が出そうになって……嫌だ……",
    # 淫乱系・マゾ
    "あ……っ、逃げられないせいで、指先ばかりが響いて……",
    "締まって、痛いのに……っ、奥まで熱が抜けて……",
    "んっ……、こんなのに、腰が勝手に浮いて……っ",
    # 通常
    "ひゃあんっ!?　やめて、そこ触んないでぇっ……！",
    "痛っ……！　腕が千切れるだろっ、いい加減にしろ……！",
    "うぐっ……、息が詰まる……っ、早く外せよ……！",

    # CASE 3: Phase 3 行為中 (15)
    # 意識消失・完全損壊
    "……あ、ぁ……",
    "……っ、いや……",
    "……も、むり……",
    # 相愛/親愛
    "こんなこと……っ、自分の手でなんて、できるわけないだろ……",
    "見下ろすな……っ、顔が熱くて、息が止まりそうだ……",
    "だめ、力が抜けて……っ、震えが止まらない……",
    # 恋慕
    "やだぁ……っ、こんな姿、誰にも見られたくないのに……",
    "弟くん……ごめん、ボク、もう……っ",
    "ひぐっ……、指が動かないよぉ……やめてくれ……",
    # 淫乱
    "あぁっ……、見られてるのに、指先が止まらなくて……",
    "熱い……っ、声まで聞かれてるって思うと、余計に……",
    "んあぁ……っ、こんなの、頭がどうにかなりそうだ……",
    # 通常
    "いやだ、見ないでよぉ……っ！　もう許してくれ……！",
    "ひゃあっ……っ、震えて、声が出ちゃう……止めてぇっ！",
    "くそっ、涙が止まらない……っ、笑うなよぉ……！",

    # CASE 4: Phase 4 行為中 (15)
    # 意識消失・完全損壊
    "……っ……",
    "……あ、ぅ……",
    "……んっ……",
    # 相愛/親愛
    "やだ……っ、名前だけは……消させない……",
    "息が……できない……っ、弟くん、助けて……",
    "重くて、苦しい……っ、誰か、ボクを……",
    # 恋慕
    "もう、嫌だよぉ……っ、やめて、離れて……",
    "どこ、なの……っ、弟くん、手が届かない……",
    "あっ、痛……っ、壊れちゃうよぉ……",
    # 淫乱
    "あ……っ、だめ、頭が真っ白で……",
    "息が、漏れる……っ、もう何も分からない……",
    "んあっ……、熱すぎて、溶けそうだ……",
    # 通常
    "いやぁっ……！　来ないで、触らないでぇっ……！",
    "うぐっ……、息が……っ、やめてよぉ……！",
    "たすけ、て……っ、もう、限界だ……",

    # CASE 5: Phase 5 行為中 (12)
    # 反復・意識消失・完全損壊
    "……あ……",
    "……ひぅ……",
    "……はぁ……",
    # 相愛/親愛
    "やだ……まだ、終わらないで……っ、弟くん……",
    "息が……切れても、ボクは……っ",
    "光が、遠い……っ、呼び続けてくれ……",
    # CAN_LUST
    "あぁ……っ、もう、何も考えられない……",
    "熱い……っ、声が勝手に漏れて……",
    "だめ……っ、自分が誰だか、遠くなる……",
    # 通常
    "やだぁっ……！　もう許して……帰らせてよぉ……！",
    "息が……っ、痛いよぉ……誰か……っ",
    "いやだ……消えたくない……っ、助けて……！",
]

def main():
    text = ERB_PATH.read_bytes().decode("cp932")
    start_m = re.search(r"^@KOJO_CASINO_SACRIFICE_MID_K62\b", text, re.M)
    end_m = re.search(r"^@SELF_KOJO_ADD_K62\b", text, re.M)
    assert start_m and end_m
    section = text[start_m.start():end_m.start()]

    # Remove RETURN 0 guard and update comment
    section = section.replace(
        "; 【未執筆】行為中のカジノ生贄口上。行為が始まった後にだけ呼ばれる。\r\n; 執筆前はRETURN 0を残し、本文を完成させてから外す。",
        "; 行為中のカジノ生贄口上。行為が始まった後にだけ呼ばれる。"
    )
    section = re.sub(r"(#DIM MID_A\r?\n)RETURN 0\r?\n", r"\1", section, count=1)
    assert "RETURN 0" not in section.splitlines()[:10]

    slots_found = list(re.finditer(r"PRINTFORMW 「」", section))
    assert len(slots_found) == len(SLOTS), f"Expected {len(slots_found)} slots, got {len(SLOTS)}"

    out = []
    pos = 0
    for m, s in zip(slots_found, SLOTS):
        out.append(section[pos:m.start()])
        out.append(f"PRINTFORMW 「{s}」")
        pos = m.end()
    out.append(section[pos:])
    new_section = "".join(out)

    assert "PRINTFORMW 「」" not in new_section
    for s in SLOTS:
        for ng in ["~", "♥", "—", "剝", "私", "わたし", "あたし", "僕", "俺", "あんた", "やがる", "ちまう"]:
            if ng in s:
                raise AssertionError(f"NG token {ng!r} found in slot: {s}")
    assert len(SLOTS) == len(set(SLOTS)), "Duplicate slot text found!"

    new_text = text[:start_m.start()] + new_section + text[end_m.start():]
    new_text = "\r\n".join(line.rstrip("\r") for line in new_text.split("\n"))
    data = new_text.encode("cp932")
    ERB_PATH.write_bytes(data)
    print(f"Filled {len(SLOTS)} slots in @KOJO_CASINO_SACRIFICE_MID_K62 successfully.")

if __name__ == "__main__":
    main()
