from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_lunch_aftercheck_20261114'
BRANCHES = [
    (
        ';--- 昼食後の運動（LUNCH_EXERCISE_1側） (TFLAG:13 == 1) ---',
        ';--- 昼食後の運動（LUNCH_EXERCISE_0側） (TFLAG:13 == 2) ---',
        [
            'もう、昼休みなんだから少しは休ませてよ。……でも、あんたの相手なら少しだけね',
            'はぁ……動きすぎよ。水を飲んで休憩しなさい。あたしも隣にいるから',
            '終わった？　なら、ここで少し休みましょ。次はあたしのペースに合わせるのよ',
            '昼休みに何してるのよ、もう……。でも、やるなら最後までちゃんとしなさい',
            'あんたって案外しつこいのね……。次はこっちの都合も考えてから誘いなさいよ',
            'もう、午後の授業に遅れたらあんたのせいだからね。さっさと戻るわよ',
        ],
    ),
    (
        ';--- 昼食後の運動（LUNCH_EXERCISE_0側） (TFLAG:13 == 2) ---',
        ';--- 事後チェック（S系） (TFLAG:13 == 211) ---',
        [
            'もう帰っちゃうの？　……そう。じゃあ次はちゃんと、あたしの時間も作りなさいよ',
            'あんたが我慢したなら、あたしだって我慢するわ。……だから、後でちゃんと会いに来なさい',
            'せっかくの昼休みなのに、あたしをひとりにするの？　……もう、次はあたしが決めるからね',
            '何よ、今日はここまで？　……分かったわよ。次はもっと早く言いなさい',
            'もう、急に帰るなんて勝手なんだから。あたしだって予定があったのに',
            'あんたの判断は分かったわ。ほら、午後の授業に遅れないようにしなさいよ',
        ],
    ),
    (
        ';--- 事後チェック（S系） (TFLAG:13 == 211) ---',
        ';--- 事後チェック（L系） (TFLAG:13 == 212) ---',
        [
            'あ……もう出ていっちゃったの？　なんだかまだ落ち着かないわね',
            'うぅ、あんたが帰ったあとまでこんなに気になるなんて……。もう、責任取ってよね',
            'ふふん、ひとりでも平気なんだから。……でも次は、ちゃんとそばにいなさいよ',
            'はぁ……あんたが帰ったのに、まだあたしの気持ちが収まらないじゃない',
            'もう、ひとりで何やってるのよ……。あんたに知られたら絶対からかわれるわ',
            '次はあたしを置いていかないでよね。……今日は、もう知らないっ',
            'ふふん、ひとりでも楽しめるようになったじゃない。あんたには内緒よ',
            'まだ足りないの？　もう、あたしの欲張りにも困ったものね',
            '気持ちよかったわ……。って、誰にも聞かれてないわよね？',
            'あんたが帰ったあとまで、こんなに気になるなんて……。もう、いやになるわ',
            'まだ落ち着かないわ……。これ以上はだめ、ちゃんと我慢しなさい、あたし',
            'これを誰かに知られたら困るわ。あんたには絶対言わないからね！',
        ],
    ),
    (
        ';--- 事後チェック（L系） (TFLAG:13 == 212) ---',
        ';--- 昼食後の運動（レズ分岐） (TFLAG:13 == 215) ---',
        [
            'さっきの余韻がまだ残ってるわ……。もう、あんたには内緒よ',
            '何よ、そんなに気になるの？　あたしが誰と一緒にいたかくらい、自分で分かってるわ',
            'もう、余計なことを聞かないで。しばらくひとりにさせてよ',
            'さっきのこと、あんたには内緒よ。……でも、変なこと考えてる顔ね。ちゃんと説明しなさい',
            'あたしのことが気になるの？　……もう、そんな顔しないでよ',
            'たまにはあたしの好きにさせて。あんたのことが嫌いになったわけじゃないからね',
        ],
    ),
    (
        ';--- 昼食後の運動（レズ分岐） (TFLAG:13 == 215) ---',
        ';--- 昼食後の運動（押し倒し） (TFLAG:13 == 216) ---',
        [
            'まったく、今日はあんたのせいで昼休みが終わっちゃうじゃない。……でも、もう少しこのまま',
            'あんた、手加減しなさいよ。あたしだって驚くときくらいあるんだから',
            'もう午後の授業よ！　……ほら、立ちなさい。あたしに言われる前に自分で動きなさいよ',
            '昼休みの間にこんなことして……。もう、あんたは本当に勝手なんだから',
            'あたしの様子をちゃんと見てから動きなさいよ。いきなりじゃびっくりするでしょ',
            'こんな場所で人が来たらどうするのよ。……ほら、さっさと戻るわよ',
        ],
    ),
    (
        ';--- 昼食後の運動（押し倒し） (TFLAG:13 == 216) ---',
        ';--- 行事後のイチャイチャ (TFLAG:13 == 4) ---',
        [
            'なに帰ろうとしてるのよ！　まだ終わってないわ、あたしの言うことを聞きなさい！',
            'ふふん、今度はあたしが決める番よ。逃げるのはなしだからね',
            'あんた、抵抗するつもり？　だったら、ちゃんとあたしに追いついてみなさいよ',
            '勝手に帰るなんて許さないわよ！　あたしがまだ終わったって言ってないでしょ',
            'ほら、今度はあたしの番。大人しくしてなさいってば！',
            'いつもあんたの好きにさせると思ったら大間違いよ。今日はあたしが決めるわ',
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
