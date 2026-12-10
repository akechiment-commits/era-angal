from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assistant_activation_20261114'
OLD_LABEL = '@KOJO_ASSI_COM_K0'
NEW_LABEL = '@KOJO_ASSI_COM_K35'
NEXT_LABEL = '@KOJO_HATED_REFUSAL_K35'
OLD_AITE = 'CALL AITE_YOBI, 0, ASSI'
NEW_AITE = 'CALL AITE_YOBI, 35, ASSI'


def main():
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    starts = [i for i, line in enumerate(lines) if line in (OLD_LABEL, NEW_LABEL)]
    ends = [i for i, line in enumerate(lines) if line == NEXT_LABEL]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit('助手COM関数の境界が一致しません')
    start, end = starts[0], ends[0]
    block = lines[start:end]
    if any('PRINTFORMW 「」' in line for line in block):
        raise SystemExit('助手COM関数に空台詞が残っています')
    case_count = sum(bool(re.match(r'\s*CASE\s+\d+\b', line)) for line in block)
    if case_count != 144:
        raise SystemExit(f'助手COM CASE数が144ではありません: {case_count}')
    aite_lines = [i for i in range(start, end) if lines[i] in (OLD_AITE, NEW_AITE)]
    if len(aite_lines) != 1:
        raise SystemExit('AITE_YOBI 呼び出しが一意に見つかりません')
    if lines[start] == NEW_LABEL:
        if start + 1 < end and lines[start + 1] == 'RETURN 0':
            raise SystemExit('有効化済み関数に休止RETURNが残っています')
        if lines[aite_lines[0]] != NEW_AITE:
            raise SystemExit('有効化済み関数の話者番号が35ではありません')
        return
    if start + 1 >= end or lines[start + 1] != 'RETURN 0':
        raise SystemExit('助手COM関数の休止RETURNを特定できません')
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    lines[start] = NEW_LABEL
    lines[start + 1] = ''
    lines[aite_lines[0]] = NEW_AITE
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
