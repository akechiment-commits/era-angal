from pathlib import Path
import hashlib
import re
import shutil


CHAR_DIR = Path("ERB/CHAR")
TEMPLATE = Path("ERB/KOUJO/KOUJO_TEMPLATE_新設場面編.ERB")
BACKUP_DIR = Path("tools/backups/ALL_CHAR_NEWSET_MID_SLOTS_before_20261116")


def rand3():
    return [
        "MID_A = RAND:3",
        "IF MID_A == 0",
        'PRINTFORMW 「」',
        "ELSEIF MID_A == 1",
        'PRINTFORMW 「」',
        "ELSE",
        'PRINTFORMW 「」',
        "ENDIF",
    ]


def tier(condition, label):
    out = [f"ELSEIF {condition}\t; 【{label}】"]
    out.extend(rand3())
    return out


def case_block(number):
    out = [
        f"CASE {number}",
        f"; ▼ 行為中: Phase {number} の行為が始まった直後に呼ぶ。行為名を説明せず、その瞬間の反応を書く。",
        "IF BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)\t; ▼意識消失・完全損壊",
    ]
    out.extend(rand3())
    out.extend(tier("TALENT:89 || TALENT:88", "相愛/親愛"))
    out.extend(tier("TALENT:85", "恋慕"))
    if number == 1:
        lust = "TALENT:76 || ((TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3) && ABL:7 >= 3)"
        lust_label = "淫乱系・露出癖"
    elif number == 2:
        lust = "TALENT:76 || TALENT:79 || ((TALENT:70 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3) && ABL:8 >= 2)"
        lust_label = "淫乱系・マゾっ気"
    elif number in (3, 4):
        lust = "TALENT:76"
        lust_label = "淫乱"
    out.extend(tier(lust, lust_label))
    out.append("ELSE")
    out.extend(rand3())
    out.extend(["ENDIF", ""])
    return out


def function_block(no):
    out = [
        ";---------------------------------------------------------",
        "; 【未執筆】行為中のカジノ生贄口上。行為が始まった後にだけ呼ばれる。",
        "; 執筆前はRETURN 0を残し、本文を完成させてから外す。",
        "; ARG: 1～4=Phase 1～4、5=初回Phase 5/Phase 5+反復。各演出パターンの行為中フックから呼ぶ。",
        ";---------------------------------------------------------",
        f"@KOJO_CASINO_SACRIFICE_MID_K{no}, ARG",
        "#DIM MID_A",
        "RETURN 0",
        "SELECTCASE ARG",
    ]
    for phase in range(1, 5):
        out.extend(case_block(phase))

    out.extend([
        "CASE 5",
        "; ▼ 行為中: Phase 5の初回儀式またはPhase 5+反復の執行中。",
        "IF CFLAG:TARGET:786 > 5 || BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)\t; ▼反復・意識消失・完全損壊",
    ])
    out.extend(rand3())
    out.extend(tier("TALENT:89 || TALENT:88", "相愛/親愛"))
    out.extend(tier("TALENT:76 || TALENT:70 || TALENT:79 || TALENT:80 || ABL:1 >= 4 || ABL:8 >= 3", "CAN_LUST"))
    out.append("ELSE")
    out.extend(rand3())
    out.extend(["ENDIF", "CASEELSE", "RETURN 1", "ENDSELECT", "RETURN 1"])
    text = "\r\n".join(out) + "\r\n"
    leaves = sum(line == 'PRINTFORMW 「」' for line in text.splitlines())
    assert leaves == 72, f"K{no} scaffold has {leaves} empty leaves"
    return text


def splice(path, no):
    raw = path.read_bytes()
    text = raw.decode("cp932")
    assert raw.count(b"\r\n") == raw.count(b"\n"), f"{path} is not CRLF-only"
    label = f"@KOJO_CASINO_SACRIFICE_MID_K{no}, ARG"
    if label in text:
        return None
    self_label = f"@SELF_KOJO_ADD_K{no}"
    lines = text.splitlines()
    anchor_positions = [i for i, line in enumerate(lines) if line == self_label]
    assert len(anchor_positions) == 1, f"missing/duplicate insertion anchor in {path}"
    insert_at = anchor_positions[0]
    block = function_block(no).splitlines()
    lines[insert_at:insert_at] = ["", *block, ""]
    new_text = "\r\n".join(lines) + "\r\n"
    new_data = new_text.encode("cp932")
    assert new_data.count(b"\r\n") == new_data.count(b"\n")
    return raw, new_data


def main():
    paths = sorted(CHAR_DIR.glob("CHAR_*_新設.ERB"))
    assert len(paths) == 72, f"expected 72 newset files, got {len(paths)}"
    operations = []
    seen_numbers = set()
    for path in paths:
        match = re.match(r"CHAR_(\d+)_", path.name)
        assert match, f"cannot identify character number: {path.name}"
        number = int(match.group(1))
        assert 1 <= number <= 72 and number not in seen_numbers
        seen_numbers.add(number)
        result = splice(path, number)
        if result is not None:
            old, new = result
            operations.append((path, old, new))
    assert seen_numbers == set(range(1, 73))

    template_result = splice(TEMPLATE, 1)
    if template_result is not None:
        template_old, template_new = template_result
        operations.append((TEMPLATE, template_old, template_new))
    assert len(operations) == 72, f"expected 71 char files plus template, got {len(operations)}"
    assert not BACKUP_DIR.exists()

    BACKUP_DIR.mkdir(parents=True, exist_ok=False)
    for path, old, _ in operations:
        rel = path.relative_to(Path("ERB"))
        destination = BACKUP_DIR / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)

    for path, _, new in operations:
        path.write_bytes(new)

    print(f"Added guarded mid-action slot scaffolds to {len(operations)-1} character files and the template.")
    print(f"Each scaffold has 72 empty leaves behind RETURN 0. CHAR_33 was preserved as already written.")
    print(f"Backup: {BACKUP_DIR}")
    print(f"Template SHA256: {hashlib.sha256(template_result[1] if template_result else TEMPLATE.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
