from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_night_visit_20261114'
BRANCHES = [
    (
        ';--- 夜這い (TFLAG:13 == 5) ---',
        ';--- 夜這い（派生） (TFLAG:13 == 104) ---',
        [
            'こんな時間に来てごめん、なんて言わないわよ。あたしが会いに来たんだから、ちゃんと目を覚ましなさい',
            '声を抑えなさいよ……。あたしだって、こんな時間に会いに来るのは少し緊張するんだから',
            'もう、起きたならあたしを見なさい。今夜だけは、あたしのそばにいなさいよ',
            'ん……起きた？　あたしが来るって分かってたの？　……な、何よ。違うの？',
            'ちょっと、声を上げないでよ！　こんな時間に来たあたしのほうが恥ずかしくなるでしょ',
            '今夜はあたしの話を最後まで聞きなさい。……別に、寂しかったとかじゃないから',
            'ふふん、起きた？　寝ぼけてないでちゃんとあたしを見なさい',
            'あたしに会いたかったんでしょ？　……何よ、否定しないの？',
            '今夜はあたしが決めるわ。余計なこと言わないで、いい？',
            '起きて……転校生。こんな時間にごめんなんて言わないわ。あたしが会いたかったの',
            'しーっ、声が大きい！　……もう、起きたならちゃんとこっちに来なさいよ',
            'こ、今夜だけだからね。……朝になったら絶対このことは話題にしないでよ！',
        ],
    ),
    (
        ';--- 夜這い（派生） (TFLAG:13 == 104) ---',
        ';--- C感覚の敏感化 (TFLAG:13 == 217) ---',
        [
            '起きた？　ふふん、せっかく来たんだからあたしを見なさいよ',
            'こんな時間に来て、ごめん……って言うと思った？　あたしが会いたかったの',
            '静かにして。……今夜は、あんたのそばにいたいの',
            'あんた、起きてたの？　……そう。じゃあ、あたしのことを見てなさいよ',
            'ちょっと、眠そうな顔しないの。せっかく会いに来たんだから、ちゃんと相手しなさい',
            '今夜はあたしが主導するわ。……何よ、断るつもり？',
            'ふふん、今夜は逃がさないわよ。……あっ、違う！　どこにも行かないでって意味！',
            'まだ寝ぼけてるの？　ならあたしが起こしてあげる。目を開けなさいよ',
            'こんな時間に会いに来たんだから、少しくらい言うことを聞きなさい',
            'あんた、起きてる？　……よかった。眠ってたら帰るつもりだったんだから',
            '今夜、あたしが来たってことは……っ。もう、説明させないでよ！',
            'その、あたしが好きにしていいのよね？　……ち、違うならちゃんと言いなさい！',
        ],
    ),
]
OLD_COMMENT = '; ◆書き方: 挿入を伴わない夜這い（ID5は挿入ありの通常夜這い）。触れ合い中心の密やかな一言。'
NEW_COMMENT = '; ◆書き方: TARGET側への挿入がない夜這い。TARGETが主導する場合と非挿入の場合の両方があるため、役割を断定しない。ID5との違いは挿入先。'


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
    if OLD_COMMENT in lines:
        lines[lines.index(OLD_COMMENT)] = NEW_COMMENT
        changed = True
    elif NEW_COMMENT not in lines:
        raise SystemExit('夜這い派生の注記が一致しません')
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
