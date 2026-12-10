from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_after_training_20261114'
BRANCHES = [
    (
        ';--- 調教後セックス（挿入あり） (TFLAG:13 == 213) ---',
        ';--- 調教後セックス（挿入なし） (TFLAG:13 == 214) ---',
        [
            'はぁ……あんた、まだ元気そうね。あたしは少し休むわ。終わるまで隣にいなさいよ',
            'もう、余韻まであたしひとりに味わわせないの。……手を離したらだめだからね',
            '疲れた？　あたしは平気よ。……でも、今日はこのまま抱きしめてなさい',
            'はぁ……やっと落ち着いたわ。あんた、調子に乗りすぎよ。少しはあたしを気遣いなさい',
            'もう、まだ話が終わってないのに……。次はあたしのペースに合わせるのよ',
            'ちょっと……そんなに見つめないの。あたしだって、さすがに恥ずかしいんだから',
            'ふふん、まだ余裕あるわね。あんたも少しは鍛えておきなさいよ',
            'もう終わり？　あたしはまだ平気よ。……な、何よ！　冗談に決まってるでしょっ',
            'あんたの顔、真っ赤じゃない。ほら、しっかり呼吸を整えなさいよ',
            'もう、こんなに激しくしなくていいってば……。でも、あんたのことは好きよ',
            'はぁ……あんた、ずるいわ。あたしが弱いって知ってて……。次はちゃんと優しくしなさいよ',
            '今度はあたしから、って言いたいけど……もう、今日は休憩。ちゃんと隣にいなさい',
        ],
    ),
    (
        ';--- 調教後セックス（挿入なし） (TFLAG:13 == 214) ---',
        ';--- 夜這い (TFLAG:13 == 5) ---',
        [
            'まだ身体が熱いわ……。あんた、もう少しそばにいなさい',
            'あたしのこと、ちゃんと見ててくれた？　……ならいいわ。今は静かに抱きしめて',
            'もう、触れられるたびに恥ずかしいじゃない。……あんたの手なら、離さなくていいけど',
            'ふぅ……もう、急に触れないでよ。まだちょっと落ち着かないんだから',
            '終わったの？　……そう。じゃあ、今度はあたしの話を聞きなさいよ',
            'いい気分だったわ。……って、何よ。感想を聞くのはあたしの自由でしょ',
            'ふふん、さっきの余韻は覚えておくわ。次もあたしに任せなさいよ',
            'もう少し続けてもよかったのに……。あんた、思ったより体力ないのね',
            '何よ、まだ物足りない顔して。次はあたしが決めてあげるから、楽しみにしてなさい',
            'こんなに近くにいるなんて、まだ信じられないわ……。あんた、ちゃんとこっちを見なさいよ',
            'その、さっきのことは……忘れなくていいけど、からかったら許さないから',
            'もう終わり？　……そっか。じゃあ、少しだけこのままでいてよ',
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
