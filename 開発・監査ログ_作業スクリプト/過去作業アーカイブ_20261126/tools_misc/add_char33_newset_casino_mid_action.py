from pathlib import Path
import hashlib
import re
import shutil
import collections


CHAR_FILE = Path("ERB/CHAR/CHAR_33_柊るな_新設.ERB")
CASINO_FILE = Path("ERB/CASINO_UNDERGROUND_裏カジノ.ERB")
CHAR_BACKUP = Path("tools/backups/CHAR33_NEWSET_before_mid_action_20261116")
CASINO_BACKUP = Path("tools/backups/CASINO_UNDERGROUND_before_char33_mid_20261116")
MID_LABEL = "@KOJO_CASINO_SACRIFICE_MID_K33, ARG"


def rand3(lines):
    assert len(lines) == 3
    return [
        "MID_A = RAND:3",
        "IF MID_A == 0",
        f'PRINTFORMW 「{lines[0]}」',
        "ELSEIF MID_A == 1",
        f'PRINTFORMW 「{lines[1]}」',
        "ELSE",
        f'PRINTFORMW 「{lines[2]}」',
        "ENDIF",
    ]


def relation_case(number, lust_condition, love, lover, lust, ordinary, faint):
    out = [
        f"CASE {number}",
        "IF BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "; ▼発生条件: 行為中に意識消失または完全損壊",
    ]
    out += rand3(faint)
    out += ["ELSEIF TALENT:89 || TALENT:88\t; 【相愛/親愛】"]
    out += rand3(love)
    out += ["ELSEIF TALENT:85\t; 【恋慕】"]
    out += rand3(lover)
    out += [f"ELSEIF {lust_condition}\t; 【CAN_LUST等】"]
    out += rand3(lust)
    out += ["ELSE"]
    out += rand3(ordinary)
    out += ["ENDIF", ""]
    return out


def build_function():
    from char33_newset_casino_mid_violated_lines import REVISED_BY_CASE

    out = [
        ";=========================================================",
        "; 第1部 カジノ生贄：行為が始まった後の口上",
        "; CASINO_UNDERGROUND の各演出パターン内から呼ばれる。ARG1～4は各段階、ARG5は初回Phase5またはPhase5+。",
        "; 呼出しは演出の途中。身体感覚とその場の声を返し、台詞で行為名や道具名を説明しない。",
        ";=========================================================",
        MID_LABEL,
        "#DIM MID_A",
        "SELECTCASE ARG",
    ]
    out += relation_case(
        1,
        "TALENT:76 || ((TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3) && ABL:7 >= 3)",
        [
            "いたっ、もう無理や……こんな顔、見られたないのに、自分だけは目ぇそらさんといて！",
            "うひゃ、笑ってごまかしたいのに声が震えてまう……助けてなんて、親分が言う言葉ちゃうやろ！",
            "息が詰まる……あんた、ウチのこと知っとるやろ？　こんなに追い詰められたら、ウチかて怖いねん！",
        ],
        [
            "やめて……あんたに見られるん、いちばん嫌や！　何でそこで黙っとるん、ウチのこと好きやったんちゃうの！",
            "転校生、笑わんといて……自分にだけは、こんな顔見せたないって思っとったのに！",
            "ウチ、あんたに助けてって言いたい……でも信じてええんか分からへん、こっち見て！",
        ],
        [
            "ひゃっ、そこ……あかん、近いって！　怖いのに身体がびくってして、ウチの言うこと聞いてくれへん！",
            "なんやねん、この声……ウチの声ちゃうみたいや！　そんな目で見られるほど、頭が熱うなってまうやん！",
            "や、やめ……っ！　笑い声なんか聞きたないのに、身体がぞくぞくして止まらへん……嫌や！",
        ],
        [
            "痛い、やめぇや！　まだウチは怒鳴れるんやからな、黙ってやられると思うたら大間違いやで！",
            "見んといてや！　ウチがどんな顔してるか分かっとるんやろ、あんたまで見物人みたいに立っとくな！",
            "ウチを助ける気ないんか！　あぁん？　何か言えや！　このまま全部飲み込めると思うなよ！",
        ],
        ["……っ、いや……", "う……声、出えへん……", "たすけ……て……"],
    )
    out += relation_case(
        2,
        "TALENT:76 || TALENT:79 || ((TALENT:70 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3) && ABL:8 >= 2)",
        [
            "うっ、痛い……やめてって言うたら聞いてくれるん？　自分の手だけは、ウチを置いていかんといて！",
            "はっ、はぁ……あんた、ウチの名前呼んでや！　身体が引きつって、何言うてんのか自分でも分からへん！",
            "もうよう喋られへん……せやけど、ひとりにせんといて。手ぇ、ここにあるって教えて……！",
        ],
        [
            "やめて、ほんまに痛い……転校生、こっち見てや！　あんたにだけは、こんな声聞かれたないのに！",
            "あんたが好きやったのに……何でウチがこんな声出さなあかんの。聞かんといて、でも離れんといて！",
            "いやや、息が……近くに来んといて、でも助けて！　言うことがめちゃくちゃでも、今は止められへんねん！",
        ],
        [
            "いたっ……熱っ……どっちやねん、もう！　身体が震えるたび頭まで揺れて、何も考えられへん！",
            "ひゃぁっ、痛いっ……あかん、でも……っ。ウチ、何で身体が勝手に反応してるんや！",
            "やぁ、止めて……笑わんといて……怖いのに変な声が止まらへん、ウチちゃうみたい……！",
        ],
        [
            "放せや、誰が許したんや！　こんなことでウチの気持ちまで折れる思うなよ！",
            "痛い、痛いって言うとるやろ！　あんたに聞こえへんのか、ウチの声が……！",
            "もう黙っとれん……ウチのことを笑うやつ、全員あとで覚えときや！　絶対に忘れへん！",
        ],
        ["う……痛……", "や……め……", "あ……っ、あ……"],
    )
    out += relation_case(
        3,
        "TALENT:76",
        [
            "あっ……何やこれ、息がうまく吸えへん！　自分の声も遠いのに、笑い声だけ耳に残る……！",
            "ウチ、ちゃんとここにおるんやろ……？　あんたの声が聞こえへんかったら、頭が真っ白になってまう！",
            "もう立つ力もあらへん……せやけど、ウチのことひとりにしたらあかん。そこにおってや……！",
        ],
        [
            "転校生、助けて……っ！　あんたを信じたかったのに、今は声聞くだけで胸が痛いんや！",
            "やめて……こんな声、あんたに聞かせたない……でも呼ばずにおれへん、こっち見て！",
            "ウチ、あんたのこと好きやった……せやから何でって聞きたいのに、言葉が出えへん……！",
        ],
        [
            "あっ、声……あかん、息が……っ！　怖いのに身体だけ熱うなるん、何でやねん！",
            "やめ……うひゃ、ちゃう、笑い事ちゃう！　頭がぐらぐらして、身体の感覚が全部混ざってまう……！",
            "こわい……気持ち悪い……でも身体が震えて止まらへん、どっちが本当なんか分からん……！",
        ],
        [
            "誰か止めぇ！　ウチの声が聞こえてるんやろ、笑ってないで、誰か止めてや！",
            "あんた、何で黙っとんねん……！　これ以上何も聞きたない、もう目ぇも開けたない……！",
            "ウチを誰やと思っとるんや……っ。強いふりも、悪党ぶるんも、もうできへん……！",
        ],
        ["いや……や……", "う……息……", "たすけ……"],
    )
    out += relation_case(
        4,
        "TALENT:76",
        [
            "や、やめ……身体が痛い、息が……あんた、ここにおるって言うて！　ウチをひとりにせんといて！",
            "自分の顔も見えへん……あんたの声だけ聞こえるんや。返事して、ウチここで消えたない……！",
            "こんな姿になっても、あんたのこと考えてまう……嫌いや、何でこんなときまで……！",
        ],
        [
            "転校生、ウチを見て……お願いやから笑わんといて。あんたにだけは嫌われたないのに……！",
            "何で止めてくれへんかったん……あんたを好きやったウチが、いちばんアホやったんやな……！",
            "あんた、ウチの名前呼んで……声が聞こえたら、まだここにおるって思えるから……！",
        ],
        [
            "ひっ、あ……！　熱い、痛い、怖い……どれがどれか分からへん、ウチもう頭が……！",
            "やぁ、もう無理……っ！　身体が勝手に跳ねて、息も声も止められへん、やめてぇ……！",
            "怖いのに笑い声が聞こえる……ウチまで変になる、お願いやから誰も笑わんといて……！",
        ],
        [
            "もうやめろや！　ウチは物やない、あんたらの好き勝手にしてええもんちゃう！",
            "転校生、聞いとるんやろ……？　このまま黙って見とくんか。ウチの顔見て答えや！",
            "あかん……声が出えへん、手も動かへん！　誰か、ウチのことここから連れてって……！",
        ],
        ["ん……痛……", "や……やめ……", "もう……"],
    )
    out += [
        "CASE 5",
        "IF CFLAG:TARGET:786 > 5 || BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "; ▼発生条件: Phase5+の反復、または初回Phase5中に意識消失・完全損壊",
    ]
    out += rand3(["……ん……", "あ……っ", "う……"])
    out += ["ELSEIF TALENT:89 || TALENT:88\t; 【相愛/親愛】"]
    out += rand3([
        "いたっ……あんたの声どこ……ウチ、まだ自分の名前分かるんやろか……",
        "自分……ウチのこと見とるん？　手ぇが動かへん、せやけどまだあんたのことだけは……",
        "もういやや……でも、あんたのこと忘れたない……ウチはウチのままでおりたい……！",
    ])
    out += ["ELSEIF TALENT:76 || TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3\t; 【CAN_LUST】"]
    out += rand3([
        "身体が熱い、怖い、止まらへん……ウチ、今なに言うてんの？　自分の声が分からん！",
        "やぁ……痛い、いやや……なのに声が止まらへん。頭ん中ぐちゃぐちゃで、もう何も考えられへん……！",
        "あかん、笑い声が近い……ウチまで笑いそうになるん、嫌や！　ほんまに嫌やのに……！",
    ])
    out += ["ELSE"]
    out += rand3([
        "あんた、助けて……いや、今は見んといて……自分でも何を言うとるんか分からへん……！",
        "何でこんなことすんねん……ウチはあんたのこと信じてたのに、もう何もわからへん！",
        "いやや、ウチは……人間や、笑いもんちゃう……あかん、名前も出てこん……！",
    ])
    out += ["ENDIF", "CASEELSE", "; 行為中口上はARG1～5のみ。", "ENDSELECT", "RETURN 1"]
    case = None
    quote_index = {}
    revised_count = 0
    for i, line in enumerate(out):
        match = re.fullmatch(r"CASE (\d+)", line)
        if match:
            case = int(match.group(1))
            quote_index[case] = 0
            continue
        match = re.fullmatch(r'PRINTFORMW 「(.*)」', line)
        if match and case in REVISED_BY_CASE:
            index = quote_index[case]
            quote_index[case] += 1
            if index >= 3:
                active_index = index - 3
                assert active_index < len(REVISED_BY_CASE[case])
                out[i] = f'PRINTFORMW 「{REVISED_BY_CASE[case][active_index]}」'
                revised_count += 1
    assert revised_count == sum(len(values) for values in REVISED_BY_CASE.values()) == 57
    return "\r\n".join(out) + "\r\n"


def _all_calls():
    return [
        f"TRYCALLFORM KOJO_CASINO_SACRIFICE_MID_K{{NO:TARGET}}, {arg}"
        for _, arg in _call_anchors()
    ]


def main():
    char_raw = CHAR_FILE.read_bytes()
    casino_raw = CASINO_FILE.read_bytes()
    char_text = char_raw.decode("cp932")
    casino_text = casino_raw.decode("cp932")
    assert char_raw.count(b"\r\n") == char_raw.count(b"\n"), "character file is not CRLF-only"
    assert casino_raw.count(b"\r\n") == casino_raw.count(b"\n"), "casino file is not CRLF-only"

    function_text = build_function()
    function_lines = function_text.splitlines()
    spoken = [
        m.group(1) for line in function_lines
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    assert len(spoken) == 72, f"expected 72 mid-action lines, got {len(spoken)}"
    assert len(set(spoken)) == len(spoken), "mid-action lines contain duplicates"
    assert all("~" not in line and "—" not in line and "♥" not in line for line in spoken)

    if MID_LABEL in char_text:
        assert char_text.count(MID_LABEL) == 1
        expected_calls = collections.Counter(_all_calls())
        actual_calls = collections.Counter(
            line.strip() for line in casino_text.splitlines()
            if "TRYCALLFORM KOJO_CASINO_SACRIFICE_MID_K{NO:TARGET}" in line
        )
        assert actual_calls == expected_calls
        char_lines = char_text.splitlines()
        start = next(i for i, line in enumerate(char_lines) if line == MID_LABEL)
        end = next(i for i in range(start + 1, len(char_lines)) if char_lines[i] == "@SELF_KOJO_ADD_K33")
        existing = char_lines[start:end]
        existing_spoken = [
            m.group(1) for line in existing
            if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
        ]
        expected_spoken = [
            m.group(1) for line in build_function().splitlines()
            if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
        ]
        assert existing_spoken == expected_spoken
        assert len(existing_spoken) == 72 and len(set(existing_spoken)) == 72
        assert sum(bool(re.match(r"^\s*IF(?:\s|$)", line)) for line in existing) == sum(
            bool(re.match(r"^\s*ENDIF\s*$", line)) for line in existing
        )
        print("Mid-action function and all call sites already exist; no changes made.")
        return

    assert "TRYCALLFORM KOJO_CASINO_SACRIFICE_MID_K{NO:TARGET}" not in casino_text
    char_lines = char_text.splitlines()
    insert_at = next(i for i, line in enumerate(char_lines) if line == "@SELF_KOJO_ADD_K33")
    char_lines[insert_at:insert_at] = ["", *function_lines, ""]
    new_char_text = "\r\n".join(char_lines) + "\r\n"
    new_char_data = new_char_text.encode("cp932")

    casino_lines = casino_text.splitlines()
    call_anchors = _call_anchors()
    for anchor, arg in call_anchors:
        matches = [i for i, line in enumerate(casino_lines) if line.strip() == f"PRINTFORML {anchor}"]
        assert len(matches) == 1, f"call anchor count is not one: {anchor}"
    for anchor, arg in reversed(call_anchors):
        index = next(i for i, line in enumerate(casino_lines) if line.strip() == f"PRINTFORML {anchor}")
        indent = casino_lines[index][:len(casino_lines[index]) - len(casino_lines[index].lstrip())]
        call = f"{indent}TRYCALLFORM KOJO_CASINO_SACRIFICE_MID_K{{NO:TARGET}}, {arg}"
        casino_lines.insert(index + 1, call)
    new_casino_text = "\r\n".join(casino_lines) + "\r\n"
    new_casino_data = new_casino_text.encode("cp932")
    assert new_char_data.count(b"\r\n") == new_char_data.count(b"\n")
    assert new_casino_data.count(b"\r\n") == new_casino_data.count(b"\n")
    assert new_casino_text.count("TRYCALLFORM KOJO_CASINO_SACRIFICE_MID_K{NO:TARGET}") == 21

    CHAR_BACKUP.mkdir(parents=True, exist_ok=False)
    shutil.copy2(CHAR_FILE, CHAR_BACKUP / CHAR_FILE.name)
    CASINO_BACKUP.mkdir(parents=True, exist_ok=False)
    shutil.copy2(CASINO_FILE, CASINO_BACKUP / CASINO_FILE.name)
    CHAR_FILE.write_bytes(new_char_data)
    CASINO_FILE.write_bytes(new_casino_data)
    print(f"Added {len(spoken)} mid-action lines and {len(call_anchors)} in-scene hooks.")
    print(f"Character backup: {CHAR_BACKUP / CHAR_FILE.name}")
    print(f"Casino backup: {CASINO_BACKUP / CASINO_FILE.name}")
    print(f"CHAR SHA256: {hashlib.sha256(new_char_data).hexdigest()}")
    print(f"CASINO SHA256: {hashlib.sha256(new_casino_data).hexdigest()}")


def _call_anchors():
    return [
        # Phase 1: after clothes have begun to be removed or torn away.
        ("司会者の下卑たアナウンスと共に着ていた衣服を一枚ずつ乱暴に剥ぎ取られ、下着姿を無数の観客たちの前に晒される！", 1),
        ("群がる黒服たちに衣服の布地をハサミで切り刻まれ、悲鳴をあげる間もなく無惨に引き裂かれて下着姿を白日の下に晒される！", 1),
        ("逃げ場のない視線の中、一枚一枚衣服を剥ぎ取られ、最後の下着までも冷酷に奪い去られそうになり必死で身悶えする！", 1),
        # Phase 2: after restraints and the first touch/electric shock have started.
        ("黒服の手袋が容赦なく肌を這い、敏感な箇所を執拗に弄ばれるたび、屈辱に唇を噛みながらも身体がびくびくと跳ねた…", 2),
        ("張り詰めた肌に縄が容赦なく食い込み、無防備に晒された柔肌を、群がるVIP客たちが代わる代わる冷笑を浮かべながら指先で弄ぶ！", 2),
        ("敏感な突起や肌に電極端子を取り付けられ、司会者の合図と共に微弱な電流が全身を容赦なく駆け巡る！", 2),
        # Phase 3: once the public demand and forced stimulation have started.
        ("観客席から札束が投げ込まれ、狂気の歓声が響く中、%CALLNAME:TARGET%は震える指先を秘唇へと伸ばした…", 3),
        ("「ほら、もっと指を奥まで突っ込んで声を出せ！」と野次が飛び、屈辱に震えながら自ら蜜孔を掻き回す姿を見せつけさせられる…！", 3),
        ("客たちの入札額が吊り上がるたびに振動の出力が引き上げられ、逃げ場のない強制快楽に全身がビクビクと激しく痙攣する！", 3),
        # Phase 4: after the first attack in each version of the VIP finale.
        ("壇上に群がる男たちの手に委ねられ、口も、前も、後ろの窄まりも同時に容赦なく貫かれる！", 4),
        ("四肢を乱暴に押さえつけられ、抵抗する間もなく複数の男たちに一斉に身体の穴へと挿入される！", 4),
        ("前の蜜孔と後ろの窄まりに同時に極太の肉棒が押し込まれ、二穴を同時に引き裂かんばかりの衝撃に絶叫が響き渡る！", 4),
        # First Phase 5: during the ritual, before the final collapse text.
        ("激痛に苛まれながらも強制的に性感帯が激しく脈打ち始め、快楽と苦痛の二重の過負荷に脳を灼かれていく。", 5),
        ("鞭打たれ、焼けた蝋を肌に垂らされる激痛拷問に、%CALLNAME:TARGET%は涙を流して激しく身体を跳ねさせるが、誰も手を緩めない。", 5),
        ("さらに強烈な媚薬を無理やり注ぎ込まれ、激痛と発情の極限過負荷によって狂乱の淵へと突き落とされる。", 5),
        # Phase 5+ repeat: the character is already broken, so the response function uses fragments.
        ("飢えた男たちが我先にと群がり、人間としての尊厳など微塵も残さぬ残虐な掃き溜めとして、身体の穴という穴に同時に極太の器具と肉棒がねじ込まれる！", 5),
        ("涎と涙でまみれた虚ろな顔を靴の先で無慈悲に踏みつけられながら、塞がることのない前後の穴へと荒々しいピストンが休みなく叩き込まれる！", 5),
        ("壁一面から伸びた冷たい機械アームと電動器具が、無抵抗な四肢を拘束し、秘所や胸元へと無慈悲に吸着して高速駆動を始める！", 5),
        ("富豪たちが冷笑を浮かべながら胸元や秘裂へと冷えたシャンパンを注ぎ込み、濡れそぼった柔肌を代わる代わる下品に貪り始める！", 5),
        ("飢えたVIP客や粗暴な労働者たちが次々と長蛇の列を作り、塞がることのない前の蜜孔と後ろの窄まりへ代わる代わる激しく腰を叩きつけていく！", 5),
        ("苦痛と快楽の境界すら失われたその肉体は、男たちに乱暴に貫かれ、弄ばれるたびに、虚ろな笑みすら浮かべて甘く壊れた嬌声を漏らす……！", 5),
    ]


if __name__ == "__main__":
    main()
