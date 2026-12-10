from pathlib import Path
import hashlib
import re
import shutil


TARGET = Path("ERB/CHAR/CHAR_33_柊るな_新設.ERB")
BACKUP_DIR = Path("tools/backups/CHAR33_NEWSET_before_casino_consciousness_20261116")
FUNCTION = "@KOJO_CASINO_SACRIFICE_K33, ARG"
NEXT_FUNCTION = "@SELF_KOJO_ADD_K33"

GUARDS = {
    "0": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "ARG0で既に意識消失または完全損壊",
        ["……う……", "あ……", "おかん……"],
    ),
    "1": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "第1段階前に意識消失または完全損壊",
        ["ん……っ", "ぉ……っ", "たすけ……"],
    ),
    "2": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "第2段階前に意識消失または完全損壊",
        ["う……っ", "や……っ", "こわ……"],
    ),
    "3": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "第3段階前に意識消失または完全損壊",
        ["あ……ぁ……", "きこえ……へん……", "うぅ……"],
    ),
    "4": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "第4段階前に意識消失または完全損壊",
        ["……いや……", "ん……ん……", "あ……っ"],
    ),
    "5": (
        "CFLAG:TARGET:786 > 5 || BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "Phase5+再執行または初回儀式前に意識消失・完全損壊",
        ["う……ん……", "おかん……っ", "たすけて……"],
    ),
    "7": (
        "BASE:TARGET:0 <= 0 || IS_UNDERGROUND_PARTNER_BROKEN(TARGET)",
        "帰還時に意識消失または完全損壊",
        ["かえ……る……", "ん……お……", "……もう……"],
    ),
}

def branch_lines(condition, note, fragments):
    result = [
        f"IF {condition}\t; ▼発生条件: {note}",
        "A = RAND:3",
        "IF A == 0",
        f'PRINTFORMW 「{fragments[0]}」',
        "ELSEIF A == 1",
        f'PRINTFORMW 「{fragments[1]}」',
        "ELSE",
        f'PRINTFORMW 「{fragments[2]}」',
        "ENDIF",
        "ELSEIF TALENT:89 || TALENT:88\t; 【相愛/親愛】",
    ]
    return result


def main():
    raw = TARGET.read_bytes()
    text = raw.decode("cp932")
    assert raw.count(b"\r\n") == raw.count(b"\n"), "target is not CRLF-only"
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line == FUNCTION)
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == NEXT_FUNCTION)
    block = lines[start:end]

    markers = [f"▼発生条件: {note}" for _, note, _ in GUARDS.values()]
    if all(any(marker in line for line in block) for marker in markers):
        from fill_char33_newset_casino import GROUPS
        expected_final = []
        for case_index, group in enumerate(GROUPS):
            if str(case_index) in GUARDS:
                expected_final.extend(GUARDS[str(case_index)][2])
            expected_final.extend(group)
        existing = [
            m.group(1) for line in block
            if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
        ]
        assert existing == expected_final, "guarded casino lines differ from the authored version"
        print("Consciousness guards already match the authored version; no changes made.")
        return

    # Require the authored 93-line version with the final voice pass already applied.
    assert not any("▼発生条件:" in line for line in block), "unexpected condition guard in casino block"
    nonempty = [
        m.group(1) for line in block
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    from fill_char33_newset_casino import GROUPS
    expected_base = [line for group in GROUPS for line in group]
    assert len(nonempty) == 93 and nonempty == expected_base, "casino base lines differ from the authored version"
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line == FUNCTION)
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == NEXT_FUNCTION)

    case_starts = {}
    for case in GUARDS:
        pattern = f"CASE {case}"
        case_starts[case] = next(i for i in range(start, end) if lines[i].strip() == pattern)

    # Insert an unconscious-state branch before each relationship branch. The existing final
    # ENDIF closes this guard, so only the first relation IF changes to ELSEIF.
    for case, (condition, note, fragments) in reversed(list(GUARDS.items())):
        case_end = min(
            [i for i in range(case_starts[case] + 1, end)
             if lines[i].strip().startswith("CASE ") or lines[i].strip() == "ENDSELECT"]
            or [end]
        )
        relation = next(
            i for i in range(case_starts[case] + 1, case_end)
            if lines[i].startswith("IF TALENT:89 || TALENT:88")
        )
        replacement = branch_lines(condition, note, fragments)
        lines[relation:relation + 1] = replacement
        delta = len(replacement) - 1
        end += delta
        for later in case_starts:
            if case_starts[later] > relation:
                case_starts[later] += delta

    new_text = "\r\n".join(lines) + "\r\n"
    new_data = new_text.encode("cp932")
    assert new_data.count(b"\r\n") == new_data.count(b"\n")

    new_lines = new_text.splitlines()
    new_start = next(i for i, line in enumerate(new_lines) if line == FUNCTION)
    new_end = next(i for i in range(new_start + 1, len(new_lines)) if new_lines[i] == NEXT_FUNCTION)
    new_block = new_lines[new_start:new_end]
    assert all(any(marker in line for line in new_block) for marker in markers)
    spoken = [
        m.group(1) for line in new_block
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    assert len(spoken) == 114, f"expected 114 dialogue leaves after guards, got {len(spoken)}"
    assert len(set(spoken)) == len(spoken), "duplicate dialogue in casino function"
    assert not any(re.fullmatch(r"\s*PRINTFORMW 「」\s*", line) for line in new_block)

    # Confirm the edited function still has balanced IF/ENDIF structure before writing.
    count_if = sum(bool(re.match(r"^\s*IF(?:\s|$)", line)) for line in new_block)
    count_endif = sum(bool(re.match(r"^\s*ENDIF\s*$", line)) for line in new_block)
    assert count_if == count_endif, f"IF/ENDIF mismatch: {count_if}/{count_endif}"

    backup_file = BACKUP_DIR / TARGET.name
    if BACKUP_DIR.exists():
        assert backup_file.exists() and backup_file.read_bytes() == raw, "existing pre-guard backup does not match"
    else:
        BACKUP_DIR.mkdir(parents=True, exist_ok=False)
        shutil.copy2(TARGET, backup_file)
    TARGET.write_bytes(new_data)
    print(f"Added 21 consciousness-safe leaves and corrected stage timing in {TARGET}.")
    print(f"Backup: {BACKUP_DIR / TARGET.name}")
    print(f"IF/ENDIF in casino function: {count_if}/{count_endif}")
    print(f"SHA256 before: {hashlib.sha256(raw).hexdigest()}")
    print(f"SHA256 after:  {hashlib.sha256(new_data).hexdigest()}")


if __name__ == "__main__":
    main()
