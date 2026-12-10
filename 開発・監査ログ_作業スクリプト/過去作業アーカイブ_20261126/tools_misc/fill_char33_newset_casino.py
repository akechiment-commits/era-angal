from pathlib import Path
import hashlib
import re
import shutil


TARGET = Path("ERB/CHAR/CHAR_33_柊るな_新設.ERB")
BACKUP_DIR = Path("tools/backups/CHAR33_NEWSET_before_casino_20261116")
FUNCTION = "@KOJO_CASINO_SACRIFICE_K33, ARG"
NEXT_FUNCTION = "@SELF_KOJO_ADD_K33"


GROUPS = [
    # CASE 0: declaration before the player's choice
    [
        "待ってや、ウチが何とかしたる……自分、そないな顔で黙りこまんといて",
        "逃げ足だけは速いんやで……あかん、足が震えて走られへん。自分、そばおって",
        "ウチのこと頼ってくれたんやろ……ほな、ここでひとりにせんといてや",
        "転校生、ウチの顔見て……助けに来るって、今ここで言うてや",
        "うそやろ……あんたが傍におるのに、ウチだけ連れてかれるん？",
        "いやや……ウチ、あんたのこと好きやのに、こんなとこで離れとうない",
        "こ、こんな目ぇに囲まれて……ウチ、笑えへんのに顔が熱いわ",
        "心臓うるさ……怖いだけや、そうやろ？　変なこと考えたらあかん",
        "うひゃ……何で身体まで熱いねん。喜んどるみたいやん、違うで",
        "何の冗談やねん……そんな目ぇ、ウチに向けるなや！",
        "嫌や、勝手に決めるな！　誰か、そいつら止めぇ！",
        "自分、ぼさっとせんと何とか言えや！　ウチを連れてかせるな！",
    ],
    # CASE 1: the first public stage
    [
        "みんなの目ぇが刺さるわ……自分だけは、ウチを笑わんといて",
        "泣いてへん！　こっち向いたらあかん……顔、ぐちゃぐちゃや",
        "こんなに見られるん、聞いてへん……自分、こっち来て……",
        "あんた、どこにおるん……声だけでも聞かせてぇな",
        "見られたない……でも、ひとりやと思うんはもっと怖い",
        "転校生、そばにおって……ウチ、強がる余裕なくなってきた",
        "うひゃ、笑うなや……見られとると思うと、足がぞくぞくするやん",
        "顔あつ……ウチ、何でこんなに胸がどきどきしてんねん",
        "怖いのに、声が漏れそう……ウチは喜んでへんからな",
        "見るな！　そんな目でウチを値踏みすんな！",
        "その笑い声、ほんま腹立つ……泣くもんか、絶対に",
        "転校生！　どこ見とんねん……いや、こっちも見るな！",
    ],
    # CASE 2: pain and restraint begin to overwhelm her
    [
        "息が荒なっとる……自分、ウチの手ぇ握ってて……もう力入らへん",
        "そんな近くで笑うな……息が詰まる。あんたの声だけ聞かせて",
        "足が震えて動かへん。ウチ、情けない顔してるやろ",
        "やめて……いや、やめんといて……あかん、どっちも言葉にならへん",
        "転校生、ウチを見て……見てへんかったら、ほんまに消えてまいそう",
        "痛い……その声、近すぎる……あんた、ウチを置いていかんといて",
        "ひゃっ……痛いのに熱い。あかん、頭がごちゃごちゃや",
        "ウチ、笑われたない……でも息が……あっ、もう黙っとれん",
        "や、やぁ……身体が震えて、変な声出る……ウチやないみたいや",
        "何する気や……こっち来んな！　ウチに触んな！",
        "息、吸われへん……痛い、誰か止めてや！",
        "何で自分、黙っとるん……ウチを助ける気、もうないんか",
    ],
    # CASE 3: exhausted and close to losing awareness
    [
        "ウチ、もう息も……自分、ここにおるん？　返事して……",
        "声が出えへん……あんたの名前、呼びたいのに……",
        "怖い……ウチのこと、まだ見失わんといて……",
        "あんた……ウチ、ここにおる……ほんまに、おるんやで……",
        "やめて……っ、誰か……転校生……",
        "ウチ、帰りたい……おかんのとこ……でも、あんたも……",
        "熱い、怖い……どっちも消えへん。ウチ、もうわからん",
        "ひ、ひゃ……声が遠い……身体が勝手に震えとる",
        "いや……何で笑い声が……ウチまで、変になりそう",
        "見んといて……もう、泣きたないのに……",
        "おかん……ウチ、帰りたい……たすけて……",
        "転校生……何とか言え……声が、ちゃんと出えへん",
    ],
    # CASE 4: the final stage begins after severe exhaustion
    [
        "痛い……あんたの顔、見つけたいのに……目ぇ開けられへん",
        "自分、まだここにおるん……？　ウチ、もう返事もできへん……",
        "ウチを忘れんといて……好きやったこと、嘘にせんといて……",
        "あんた……何で……ウチ、信じてたのに……",
        "見んといて……いや、置いてかんといて……どっちやねん、もう……",
        "転校生……ごめん……ウチ、もう怖い……",
        "ひ……熱い……もう、考えられへん……",
        "やぁ……笑い声が、ウチの頭に刺さる……",
        "こわいのに……身体が震える……やめて……",
        "やめて……もう、あんたの声も聞きたない……",
        "おかん……ウチ、帰りたい……ここ、嫌や……",
        "あかん……動かれへん……いやや、いやや……",
    ],
    # CASE 5: first Phase 5, before the final ritual; otherwise CAN_LUST/ordinary
    [
        "自分……ウチの名前、呼んで……最後まで忘れんといて……",
        "あんたを信じたかった……ウチの気持ちまで壊さんといて……",
        "これで終わりにして……ウチ、まだあんたのこと……",
        "あつい……怖い……ウチ、何も考えられへん……",
        "やぁ……もう、声も自分のんとちゃうみたいや……",
        "うひ……いやや……笑わんといて……ウチ、笑いたない……",
        "いやや……ウチは物やない、人間や……",
        "もういやや……何で助けてくれへんかったん……",
        "おかん……あんた、ウチを見捨てたんか……",
    ],
    # CASE 6: broken, barely conscious fragments only
    [
        "……あんた……どこ……",
        "おかん……いや、転校生……",
        "ん……まだ、そこに……おって……",
        "う……ぁ……",
        "いや……っ",
        "お……かん……",
    ],
    # CASE 7: after the execution, being carried out
    [
        "自分、帰るんやろ……ウチを、ちゃんと連れて帰って",
        "顔見せぇ……怒るんは後でえぇ。息、してるか確かめさせて",
        "ありがとう、なんて……今は言えん。ウチ、まだ怖いねん",
        "近寄らんといて……でも、声は聞かせて……",
        "信じたかったんや……今は、あんたを見られへん",
        "ウチ、まだ帰りたい……けど、あんたの腕も怖い……",
        "触んな……自分の手かどうかも、よう分からん……",
        "ウチを降ろせ……いや、動かさんといて……",
        "帰るん……？　どこでもえぇ……誰も見んとこにして……",
    ],
    # CASE 8: safe exit, no execution this visit
    [
        "心臓に悪い賭け方すんなや……自分、今日だけで一生ぶん老けたわ",
        "無事に帰れるんはえぇけど……あんたの顔色も真っ青やで",
        "次はウチが隣で見張ったる。自分、調子に乗りすぎやねん",
        "帰り道、ちゃんと歩ける？　ウチが手ぇ貸したる……今だけやで",
        "無事でよかった……って、何でウチがこんな心配してんねん",
        "あんな大金、平気で置くなや。帰ってからも、しばらく落ち着かへん",
        "いくら勝ったんや？　ウチにも分けてみぃ……冗談や、半分はな",
        "あの人ら、笑顔のくせして目ぇ怖かったな……もう関わりたないわ",
        "自分、次は賭ける前にウチに相談せぇ。危なっかしすぎんねん",
    ],
]

from char33_newset_casino_longer_lines import REVISED_LINES

REVISED_BY_INDEX = {(case, index): text for case, index, text in REVISED_LINES}
GROUPS = [
    [REVISED_BY_INDEX.get((case, index), text) for index, text in enumerate(group)]
    for case, group in enumerate(GROUPS)
]


def main():
    texts = [line for group in GROUPS for line in group]
    assert len(texts) == 93, f"expected 93 lines, got {len(texts)}"
    assert len(set(texts)) == len(texts), "duplicate lines in the new function"
    assert all("~" not in line and "—" not in line and "♥" not in line for line in texts)

    raw = TARGET.read_bytes()
    source = raw.decode("cp932")
    assert raw.count(b"\r\n") == raw.count(b"\n"), "target is not CRLF-only"
    lines = source.splitlines()
    start = next(i for i, line in enumerate(lines) if line == FUNCTION)
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == NEXT_FUNCTION)
    slot_indexes = [
        i for i in range(start, end)
        if re.fullmatch(r"\s*PRINTFORMW 「」\s*", lines[i])
    ]

    # Safe rerun: accept only the exact already-written block or a wholly empty block.
    if not slot_indexes:
        existing = [
            m.group(1) for line in lines[start:end]
            if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
        ]
        if existing == texts:
            print("The initial 93 lines already match; run guard_char33_newset_casino_unconscious.py to finish this section.")
            return
        try:
            from guard_char33_newset_casino_unconscious import GUARDS
        except ImportError:
            GUARDS = {}
        expected_final = []
        for case_index, group in enumerate(GROUPS):
            if str(case_index) in GUARDS:
                expected_final.extend(GUARDS[str(case_index)][2])
            expected_final.extend(group)
        if existing == expected_final:
            print("Casino sacrifice lines already match the completed version; no changes made.")
            return
        raise RuntimeError("casino block is neither empty nor the expected completed version")
    assert len(slot_indexes) == 93, f"expected 93 empty slots, got {len(slot_indexes)}"

    for index, text in zip(slot_indexes, texts):
        indent = lines[index][:len(lines[index]) - len(lines[index].lstrip())]
        lines[index] = f'{indent}PRINTFORMW 「{text}」'

    new_text = "\r\n".join(lines) + "\r\n"
    new_data = new_text.encode("cp932")
    assert new_data.count(b"\r\n") == new_data.count(b"\n")
    written = new_text.splitlines()
    new_start = next(i for i, line in enumerate(written) if line == FUNCTION)
    new_end = next(i for i in range(new_start + 1, len(written)) if written[i] == NEXT_FUNCTION)
    assert not any(re.fullmatch(r"\s*PRINTFORMW 「」\s*", line) for line in written[new_start:new_end])

    backup_file = BACKUP_DIR / TARGET.name
    if BACKUP_DIR.exists():
        assert backup_file.exists() and backup_file.read_bytes() == raw, "existing baseline backup does not match"
    else:
        BACKUP_DIR.mkdir(parents=True, exist_ok=False)
        shutil.copy2(TARGET, backup_file)
    TARGET.write_bytes(new_data)
    print(f"Filled {len(texts)} casino sacrifice lines in {TARGET}.")
    print(f"Backup: {BACKUP_DIR / TARGET.name}")
    print(f"SHA256 before: {hashlib.sha256(raw).hexdigest()}")
    print(f"SHA256 after:  {hashlib.sha256(new_data).hexdigest()}")


if __name__ == "__main__":
    main()
