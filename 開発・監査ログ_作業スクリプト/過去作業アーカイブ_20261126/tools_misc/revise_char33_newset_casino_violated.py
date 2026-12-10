from pathlib import Path
import hashlib
import re
import shutil

from char33_newset_casino_mid_violated_lines import REVISED_BY_CASE
from add_char33_newset_casino_mid_action import build_function
from guard_char33_newset_casino_unconscious import GUARDS


TARGET = Path("ERB/CHAR/CHAR_33_柊るな_新設.ERB")
BACKUP_DIR = Path("tools/backups/CHAR33_NEWSET_before_violated_voice_20261116")
FUNCTION = "@KOJO_CASINO_SACRIFICE_MID_K33, ARG"
NEXT_FUNCTION = "@SELF_KOJO_ADD_K33"


def main():
    raw = TARGET.read_bytes()
    source = raw.decode("cp932")
    assert raw.count(b"\r\n") == raw.count(b"\n"), "target is not CRLF-only"
    lines = source.splitlines()
    start = next(i for i, line in enumerate(lines) if line == FUNCTION)
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == NEXT_FUNCTION)
    block = lines[start:end]

    desired_lines = build_function().splitlines()
    expected = [
        m.group(1) for line in desired_lines
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    current = [
        m.group(1) for line in block
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    if current == expected:
        print("Violating, humiliated mid-action lines already match; no changes made.")
        return

    changed = 0
    for case, replacements in REVISED_BY_CASE.items():
        case_start = next(i for i, line in enumerate(lines[start:end], start) if line == f"CASE {case}")
        later_cases = [
            i for i in range(case_start + 1, end)
            if re.fullmatch(r"CASE (?:\d+|ELSE)", lines[i])
        ]
        case_end = min(later_cases) if later_cases else end
        quote_indexes = [
            i for i in range(case_start + 1, case_end)
            if re.fullmatch(r"\s*PRINTFORMW 「.*」\s*", lines[i])
        ]
        # The first RAND3 group is the unconscious/broken fragment branch.
        assert len(quote_indexes) == 3 + len(replacements), f"CASE {case}: unexpected leaf count"
        fragments = [
            re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", lines[i]).group(1)
            for i in quote_indexes[:3]
        ]
        desired_case_start = next(i for i, line in enumerate(desired_lines) if line == f"CASE {case}")
        desired_case_end_candidates = [
            i for i in range(desired_case_start + 1, len(desired_lines))
            if re.fullmatch(r"CASE (?:\d+|ELSE)", desired_lines[i])
        ]
        desired_case_end = min(desired_case_end_candidates) if desired_case_end_candidates else len(desired_lines)
        desired_indexes = [
            i for i in range(desired_case_start + 1, desired_case_end)
            if re.fullmatch(r"\s*PRINTFORMW 「.*」\s*", desired_lines[i])
        ]
        expected_fragments = [
            re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", desired_lines[i]).group(1)
            for i in desired_indexes[:3]
        ]
        assert fragments == expected_fragments, f"CASE {case}: unconscious fragment branch changed"
        for index, new_text in zip(quote_indexes[3:], replacements):
            m = re.fullmatch(r"(\s*)PRINTFORMW 「(.*)」\s*", lines[index])
            assert m, f"CASE {case}: malformed PRINTFORMW"
            lines[index] = f'{m.group(1)}PRINTFORMW 「{new_text}」'
            changed += 1

    assert changed == 57
    new_text = "\r\n".join(lines) + "\r\n"
    new_data = new_text.encode("cp932")
    assert new_data.count(b"\r\n") == new_data.count(b"\n")
    written = new_text.splitlines()
    new_start = next(i for i, line in enumerate(written) if line == FUNCTION)
    new_end = next(i for i in range(new_start + 1, len(written)) if written[i] == NEXT_FUNCTION)
    actual = [
        m.group(1) for line in written[new_start:new_end]
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    assert actual == expected and len(set(actual)) == 72

    backup_file = BACKUP_DIR / TARGET.name
    if BACKUP_DIR.exists():
        assert backup_file.exists() and backup_file.read_bytes() == raw, "existing pre-revision backup does not match"
    else:
        BACKUP_DIR.mkdir(parents=True, exist_ok=False)
        shutil.copy2(TARGET, backup_file)
    TARGET.write_bytes(new_data)
    print(f"Rewrote {changed} mid-action lines to show clearer violation, humiliation, and panic.")
    print(f"Backup: {backup_file}")
    print(f"SHA256 before: {hashlib.sha256(raw).hexdigest()}")
    print(f"SHA256 after:  {hashlib.sha256(new_data).hexdigest()}")


if __name__ == "__main__":
    main()
