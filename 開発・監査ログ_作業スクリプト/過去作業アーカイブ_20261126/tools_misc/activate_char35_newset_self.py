from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_activation_20261114'
OLD_LABEL = '@SELF_KOJO_ADD_K1'
NEW_LABEL = '@SELF_KOJO_ADD_K35'
NEXT_LABEL = '@KOJO_FAINT_K35, ARG'


def main():
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    starts = [i for i, line in enumerate(lines) if line in (OLD_LABEL, NEW_LABEL)]
    ends = [i for i, line in enumerate(lines) if line == NEXT_LABEL]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit('自己イベント関数の境界が一致しません')
    start, end = starts[0], ends[0]
    if any('PRINTFORMW 「」' in line for line in lines[start:end]):
        raise SystemExit('自己イベントに空台詞が残っています')
    event_index = next((i for i in range(start + 1, end) if lines[i].startswith('IF TFLAG:13 ==')), None)
    if event_index is None:
        raise SystemExit('自己イベントの最初の分岐が見つかりません')
    guards = [i for i in range(start + 1, event_index) if lines[i] == 'RETURN 0']
    if lines[start] == NEW_LABEL:
        if guards:
            raise SystemExit('有効化済み関数に休止RETURNが残っています')
        return
    if event_index is None or len(guards) != 1:
        raise SystemExit('自己イベントの休止RETURNを特定できません')
    lines[start] = NEW_LABEL
    lines[guards[0]] = ''
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
