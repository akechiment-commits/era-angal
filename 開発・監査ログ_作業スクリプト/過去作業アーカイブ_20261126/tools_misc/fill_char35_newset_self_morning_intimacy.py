from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_intimacy_20261114'
BRANCHES = [
    (
        ';--- 朝イベント: 朝パイズリ (TFLAG:13 == 8) ---',
        ';--- 朝イベント: 朝セックス (TFLAG:13 == 9) ---',
        [
            'あ、起きた？　もう、そんなにじっと見ないでよ。朝からあたしまで落ち着かないじゃない',
            '顔を上げなさいよ。寝ぼけてるの？　……そのままでいたいなら、ちゃんと言いなさい',
            '目が覚めたなら、おはようくらい言いなさいよ。……ふふん、あたしが起こしてあげたんだからね',
            'ちょっと、やっと起きたの？　返事くらいしなさいよ。あたしのほうが先に恥ずかしくなっちゃうでしょ',
            'あら、目が覚めたのね。朝ごはんの前に顔を洗ってきなさい。……その前にもう少しだけ？　な、何言わせるのよ',
            'くすぐったいってば。……でも、あんたが喜んでるなら、あと少しだけ付き合ってあげるわ',
            'ふふん、いい目覚ましになったでしょ？　じゃあ今度は自分で起きなさい。ずっと甘えてるのは禁止よ',
            'もう目は覚めたでしょ。あたしの顔ばかり見てないで、早く朝の支度しなさいよ',
            'まだ寝たふりするつもり？　仕方ないわね……って、待ちなさい！　朝から調子に乗らないのっ',
            'ひゃっ、ちょっと！　起きてるならそう言いなさいよ、心臓に悪いでしょっ',
            '顔、近いってば……！　目が覚めたのなら離れなさい。……べ、別に寂しいとかじゃないんだから',
            'もう、あたしのことそんなに見ないの！　……その、起きたならちゃんと朝の挨拶しなさいよ',
        ],
    ),
    (
        ';--- 朝イベント: 朝セックス (TFLAG:13 == 9) ---',
        ';--- 朝イベント: 朝セックス（派生） (TFLAG:13 == 103) ---',
        [
            'ん……起きたの？　なら、ちゃんと目を開けてあたしを見なさいよ。あたしだけ頑張るのはずるいでしょ',
            'ふふ、まだ夢の中だと思ってる顔ね。ほら、目が覚めたなら手を伸ばしなさいよ',
            '転校生、起きたならしっかり抱きしめなさい。……今日はあたしから甘えてあげるんだから',
            'ちょ、ちょっと……あんた、いつから起きてたのよ！　起きたなら先に言いなさいってば',
            'あ、朝なのに……っ。べ、別に嫌じゃないけど、そんなに見つめないでよ',
            'もう、夢だと思ってたのに……。でも目が覚めたなら、あたしのことちゃんと見てなさいよね',
            'ふふん、目が覚めた？　ならぼんやりしてないで、ちゃんとあたしに合わせなさいよ',
            'あ、あんたも起きたのね……！　もう、そんな顔したらあたしまで集中できないでしょ',
            'まだ寝ぼけてるなら頬でもつねって……って、何笑ってんのよ！　早く目を覚ましなさい！',
        ],
    ),
    (
        ';--- 朝イベント: 朝セックス（派生） (TFLAG:13 == 103) ---',
        ';--- 朝イベント: 朝・嫁 (TFLAG:13 == 10) ---',
        [
            'ん……あんたも起きたのね。もう、そんなに近くにいるなら先に声をかけなさいよ',
            'ちょっと、動きづらいでしょ……。あたしを抱きしめるなら、もう少し落ち着いてやりなさいよ',
            '目が覚めちゃったじゃない……。朝からこんなにくっついて、離れるのが惜しくなるでしょ',
            'ま、待って……朝からそんなにぴったりくっつかれたら、起きるしかないじゃない！',
            'あんた、先に起きてたの？　だったら声くらいかけなさいよ。もう、心の準備が……',
            'ちょっと、近すぎるってば……っ。……でも、まだ離れなくていいわ。ほんの少しだけよ',
            'んっ……！　起きたなら、せめてゆっくり動きなさいよ。びっくりするでしょ！',
            'ふふん、あたしを起こしたかったの？　もう目は覚めたから、今度はあんたの番よ',
            '朝からずいぶん積極的ね……。もう、ほら。あたしの顔見て、ちゃんと起きなさいよ',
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
        raise SystemExit(f'{start_header}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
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
