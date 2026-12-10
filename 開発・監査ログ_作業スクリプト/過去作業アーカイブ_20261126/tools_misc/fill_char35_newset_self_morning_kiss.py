from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_kiss_20261114'
HEADER = ';--- 朝イベント: 朝キス (TFLAG:13 == 19) ---'
NEXT_HEADER = ';--- 朝イベント: 朝フェラ（起床直後） (TFLAG:13 == 3) ---'
TEXTS = [
    'ん……起きた？　もう、目が覚めてるなら黙ってないで返事しなさいよ。あたしばっかり起こしてたみたいじゃない',
    '転校生、朝からあたしのキスで起きるなんて贅沢でしょ？　……って、ちょっと笑わないでよっ',
    '起きたなら、今度はあんたからもちゃんと返しなさいよ。……べ、別に催促してるわけじゃないけど',
    'もう、やっと起きたの？　何度も呼んだんだから返事くらいしなさいよ。……キスまでしたのに、寝ぼけた顔のままなんてずるいわ',
    '転校生、朝の支度するわよ。ぼんやりしてないで顔を洗ってきなさいって……あたしのほうを先に見るの、反則でしょ',
    '起きた？　なら、今日も朝ごはんをちゃんと食べなさいよ。……その前に、もう一回だけ。これはあたしがしたいだけっ',
    'ふふん、これで目が覚めたでしょ？　まだ眠そうな顔してるじゃない。しゃんとしなさいよ',
    '朝からそんな顔しないの。あたしまで調子が狂うでしょ……ほら、早く起きて',
    'ねえ、もう少しこっちを向いて。……っ、起きてからに決まってるでしょ！　その目で見ないでよ',
    'お、おはよう……って、もう起きてたの？　だったらそう言いなさいよ！　あたしだけ慌てて……っ',
    'ほら、目を開けなさい。朝なんだから……べ、別に寝顔が気になったわけじゃないわよ！',
    'もう、寝ぼけた顔して……あたしのこと、ちゃんと見なさいよ。……な、何でもないっ！',
]


def main():
    for text in TEXTS:
        text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    starts = [i for i, line in enumerate(lines) if line == HEADER]
    ends = [i for i, line in enumerate(lines) if line == NEXT_HEADER]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit('朝キス分岐の境界が一致しません')
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in lines[starts[0]:ends[0]] for text in TEXTS):
        return
    if len(slots) != len(TEXTS):
        raise SystemExit(f'朝キス空スロ{len(slots)}件に対し台詞{len(TEXTS)}件')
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
