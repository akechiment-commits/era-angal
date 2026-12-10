from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_group_morning_20261114'
START = ';--- 朝イベント: 朝乱交 (TFLAG:13 == 107) ---'
END = ';--- 成長イベント: 体力の成長 (TFLAG:13 == 28) ---'
TEXTS = [
    'あら、もう寝ちゃったの？　あたしがここまで付き合ったんだから、朝ごはんまで起きてなさいよ',
    'ふふん、さすがに疲れたみたいね。……起きたら、ちゃんとあたしの顔を見なさいよ',
    '転校生、聞こえてる？　……もう、寝たのね。あとでちゃんと話しなさいよ',
    'あんた、勝手に寝ちゃうなんて！　……もう、心配させるのも大概にしなさいよ',
    'な、何よ、その顔。満足そうに寝て……あたしのこと、起きたら覚えてなさい！',
    '今日はあたしの番だったんだから。……次はちゃんと起きて、最後まで話を聞きなさいよ',
    'ふふん、やっと静かになったわね。あたしの相手、ちょっとは懲りた？',
    'もう、寝ちゃったらつまらないでしょ。起きたらまだ話があるんだから、ちゃんと聞きなさいよ',
    'あたしのほうがまだ元気よ。……って、何よ、そんなに驚いた顔して。起きてないじゃない！',
]


def main():
    for text in TEXTS:
        text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    starts = [i for i, line in enumerate(lines) if line == START]
    ends = [i for i, line in enumerate(lines) if line == END]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit('朝乱交分岐の境界が一致しません')
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in lines[starts[0]:ends[0]] for text in TEXTS):
        return
    if len(slots) != len(TEXTS):
        raise SystemExit(f'朝乱交空スロ{len(slots)}件に対し台詞{len(TEXTS)}件')
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    for index, dialogue in zip(slots, TEXTS):
        lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
