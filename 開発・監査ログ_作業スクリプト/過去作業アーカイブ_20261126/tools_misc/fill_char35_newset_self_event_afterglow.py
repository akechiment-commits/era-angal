from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_event_afterglow_20261114'
START = ';--- 行事後のイチャイチャ (TFLAG:13 == 4) ---'
END = ';--- 調教後セックス（挿入あり） (TFLAG:13 == 213) ---'
TEXTS = [
    '行事が終わっても、まだ胸が熱いわ。今日はあんたと一緒に頑張れてよかった',
    'みんなの前では言わないけど……あんたがいてくれたから、最後までやりきれたのよ',
    'もう少しだけ一緒にいなさい。今の気分、すぐにひとりで冷ますのはもったいないわ',
    'やっとひと段落ね。あんた、ちゃんと最後まで見てた？　感想を言いなさいよ',
    '今日はいい日だったわ。……ねえ、帰る前に少しだけ付き合ってよ',
    '楽しかったけど、あんたと一緒だったからよ。……な、何よ、今のは聞き流しなさいっ',
    'ふう、これで一区切りね。あんたも頑張ったじゃない。帰る前に感想を聞かせなさいよ',
    '今日くらいは寄り道に付き合いなさい。せっかく気分がいいんだから',
    'やりきった後は気分がいいわね。ほら、浮かれてないで帰り支度しなさいよ',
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
        raise SystemExit('行事後の分岐境界が一致しません')
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in lines[starts[0]:ends[0]] for text in TEXTS):
        return
    if len(slots) != len(TEXTS):
        raise SystemExit(f'行事後空スロ{len(slots)}件に対し台詞{len(TEXTS)}件')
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
