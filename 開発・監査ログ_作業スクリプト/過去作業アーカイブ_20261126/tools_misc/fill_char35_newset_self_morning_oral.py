from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_oral_20261114'
BRANCHES = [
    (
        ';--- 朝イベント: 朝フェラ（起床直後） (TFLAG:13 == 3) ---',
        ';--- 朝イベント: 朝フェラ（継続） (TFLAG:13 == 87) ---',
        [
            'おはよう、やっと起きたわね。……何よその顔。朝からそんなに見つめないの。あたしだって照れるんだから',
            '目、覚めた？　なら今度は自分で起きなさいよ。毎朝あたしに甘えるつもり？　……ふふん',
            'もう、起きたなら起きたって言いなさいよ。あたしのほうが先に疲れちゃうでしょ。……でも、喜んでくれてよかった',
            'はぁ……起きたのね。なら、朝の挨拶くらいちゃんとしなさいよ。あたしだけじゃ足りないでしょ？',
            '何よ、そんな顔して。……っ、分かったから、変なこと言う前に顔を洗ってきなさい！',
            '目が覚めたなら朝ごはんよ。残したら許さないから。……あと、さっきのことは内緒だからねっ',
            'おはよう。ずいぶん気持ちよさそうに寝てたじゃない。もう一度寝たふりしても、今度は知らないわよ？',
            'やっと起きたわね。……あたしのせい？　知らないわよ、さっさと起きなさい！',
            'その顔、朝からずるいわ。……もう、今は起きる時間なんだから。続きは……って、何を言わせるのよっ',
        ],
    ),
    (
        ';--- 朝イベント: 朝フェラ（継続） (TFLAG:13 == 87) ---',
        ';--- 朝イベント: 朝パイズリ (TFLAG:13 == 8) ---',
        [
            'んっ……ま、待って！　朝からそんなにくすぐったくされたら、目を開けるしかないじゃない。もう、起こし方がずるいわ',
            'おはよう……って、あんた、もう起きてたの？　あたしが眠ってる間に何して……っ。も、もう！',
            'ちょっと、まだ寝ぼけてるんだから優しくしなさいよ……。……目は覚めたわ、ちゃんと顔を見せて',
            'ん、あ……もう起きるから、そんなに急かさないで！　……まったく、朝からよくそんな元気あるわね',
            'あんたが先に起きてるなんて珍しいわね。……っ、も、もう少しゆっくり起こしなさいよ！',
            'もう、寝起きの顔をそんなに見ないで……。あたしが目を覚ますの、待ってたの？　そ、それなら仕方ないわね',
            'んっ……！　朝からそんなに近づいて……じゃなくて、起こすなら先に声をかけなさいよっ',
            'ふふん、あたしが起きるまで待てなかったの？　……もうっ、起きたからちゃんと顔を見なさいよ',
            'ちょっと、くすぐったいってば！　……はぁ、もう目が覚めちゃったじゃない。朝から調子狂うわね',
        ],
    ),
]


def fill_branch(lines, start_header, end_header, texts):
    starts = [i for i, line in enumerate(lines) if line == start_header]
    ends = [i for i, line in enumerate(lines) if line == end_header]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit(f'分岐境界が一致しません: {start_header}')
    segment = lines[starts[0]:ends[0]]
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in segment for text in texts):
        return False
    if len(slots) != len(texts):
        raise SystemExit(f'{start_header}: 空スロ{len(slots)}件に対し台詞{texts.__len__()}件')
    for index, dialogue in zip(slots, texts):
        lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    return True


def main():
    for _, _, texts in BRANCHES:
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    changed = False
    for branch in BRANCHES:
        changed = fill_branch(lines, *branch) or changed
    if not changed:
        return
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
