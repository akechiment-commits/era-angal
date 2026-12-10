from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_growth_20261114'
BRANCHES = [
    (
        ';--- 成長イベント: 体力の成長 (TFLAG:13 == 28) ---',
        ';--- 成長イベント: 気力の成長 (TFLAG:13 == 29) ---',
        [
            'あんた、今日は最後までよく動いたじゃない。体力がついたのは、さぼらず続けたご褒美ね',
            'まだ伸びるじゃない。次もその調子で続けなさい。途中でへばるのは禁止よ',
            'ふふん、前よりずっと頼もしくなったわね。……あたしに置いていかれないように鍛えなさいよ',
            '運動を続けた成果ね。あんたも少しはやるじゃない。次も手を抜かずに続けなさいよ',
            '体力がついたみたい。調子に乗って無理したらだめよ、今日はちゃんと休みなさい',
            'やればできるじゃない。喜んでるだけじゃなくて、次の目標も決めなさい',
        ],
    ),
    (
        ';--- 成長イベント: 気力の成長 (TFLAG:13 == 29) ---',
        ';--- エンゲージリングを渡した時 (TFLAG:13 == 7) ---',
        [
            'あんたと過ごす時間、思ったよりあっという間ね……もっと一緒にいられるように、体力つけなさいよ',
            'まだ余裕があるじゃない。次も付き合いなさい、途中で音を上げたら許さないわよ',
            'ふふん、これなら次も楽しめそうね。あんたも置いていかれないように頑張りなさい',
            '気分がすっきりしたわ。あんたも楽しんでたなら、今度はもう少し頑張りなさいよ',
            '今日はいい時間だったわね。まだ続けられそうだから、あんたもちゃんとついてきなさい',
            'あら、まだ物足りない？　じゃあ次までに、もっと体力をつけておきなさいよ',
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
