from pathlib import Path
import hashlib
import re
import shutil

from char33_newset_casino_longer_lines import REVISED_LINES
from fill_char33_newset_casino import GROUPS
from guard_char33_newset_casino_unconscious import GUARDS


TARGET = Path("ERB/CHAR/CHAR_33_柊るな_新設.ERB")
BACKUP_DIR = Path("tools/backups/CHAR33_NEWSET_before_longer_panic_20261116")
FUNCTION = "@KOJO_CASINO_SACRIFICE_K33, ARG"
NEXT_FUNCTION = "@SELF_KOJO_ADD_K33"


def ordered_lines(use_revisions):
    revisions = {
        GROUPS[case][index]: text
        for case, index, text in REVISED_LINES
    }
    result = []
    for case, group in enumerate(GROUPS):
        if str(case) in GUARDS:
            result.extend(GUARDS[str(case)][2])
        for old in group:
            result.append(revisions.get(old, old) if use_revisions else old)
    return result


def main():
    raw = TARGET.read_bytes()
    text = raw.decode("cp932")
    assert raw.count(b"\r\n") == raw.count(b"\n"), "target is not CRLF-only"
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line == FUNCTION)
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == NEXT_FUNCTION)
    block = lines[start:end]
    current = [
        m.group(1) for line in block
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    before = ordered_lines(use_revisions=False)
    after = ordered_lines(use_revisions=True)
    assert len(after) == 114
    assert len(set(after)) == len(after), "revised casino dialogue contains exact duplicates"
    if current == after:
        print("Longer, more panicked casino lines already match; no changes made.")
        return
    assert current == before, "casino function changed since the expected short version"

    replacements = {
        GROUPS[case][index]: revised
        for case, index, revised in REVISED_LINES
    }
    changed = 0
    for i in range(start, end):
        m = re.fullmatch(r"(\s*)PRINTFORMW 「(.*)」\s*", lines[i])
        if m and m.group(2) in replacements:
            lines[i] = f'{m.group(1)}PRINTFORMW 「{replacements[m.group(2)]}」'
            changed += 1
    assert changed == 78, f"expected 78 longer spoken lines, got {changed}"

    new_text = "\r\n".join(lines) + "\r\n"
    new_data = new_text.encode("cp932")
    assert new_data.count(b"\r\n") == new_data.count(b"\n")
    written = new_text.splitlines()
    new_start = next(i for i, line in enumerate(written) if line == FUNCTION)
    new_end = next(i for i in range(new_start + 1, len(written)) if written[i] == NEXT_FUNCTION)
    block_spoken = [
        m.group(1) for line in written[new_start:new_end]
        if (m := re.fullmatch(r"\s*PRINTFORMW 「(.*)」\s*", line))
    ]
    assert block_spoken == after
    assert not any(re.fullmatch(r"\s*PRINTFORMW 「」\s*", line) for line in written[new_start:new_end])

    backup_file = BACKUP_DIR / TARGET.name
    if BACKUP_DIR.exists():
        assert backup_file.exists() and backup_file.read_bytes() == raw, "existing pre-revision backup does not match"
    else:
        BACKUP_DIR.mkdir(parents=True, exist_ok=False)
        shutil.copy2(TARGET, backup_file)
    TARGET.write_bytes(new_data)
    print(f"Expanded {changed} conscious sacrifice lines; panic and distress now rise across the stages.")
    print(f"Backup: {backup_file}")
    print(f"SHA256 before: {hashlib.sha256(raw).hexdigest()}")
    print(f"SHA256 after:  {hashlib.sha256(new_data).hexdigest()}")


if __name__ == "__main__":
    main()
