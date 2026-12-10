from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_gentle_20261114'
BRANCHES = [
    (
        ';--- 朝イベント: 朝・添い寝 (TFLAG:13 == 83) ---',
        ';--- 朝イベント: 朝・寝顔 (TFLAG:13 == 84) ---',
        [
            'ん……もう朝？　あんたが起こしたの？　じゃあ、もう少しだけ隣にいなさいよ。すぐ起きるから',
            'むぅ……せっかく気持ちよく寝てたのに。……でも、あんたが隣ならあと五分くらいは許してあげる',
            '起きたわ。ほら、手を貸しなさいよ。……二度寝じゃないわよ、ただ少し抱きしめてるだけ',
            'ん……転校生？　起こしに来たの？　もう、そんなに優しくされたら起きるのが惜しくなるでしょ',
            '朝なの？　……もうちょっとだけ、このまま。いい？　その代わり起きたら朝ごはんに付き合いなさいよ',
            '何よ、起きるわよ。……手を離してほしいなんて言ってないでしょ、ちゃんとここにいなさい',
            'あれ、もう起きたの？　起こしに来るなら隣に入ってくればよかったのに。……ふふん、冗談よ',
            'んー……まだ眠いわ。あんたの腕、ちょうどいい枕ね。朝までもう少し使わせなさいよ',
            '起きたわよ。そんな顔しないの……って、顔が近いっ。もう少し離れなさいよ！',
            'ひゃっ、な、何？　……起きたの？　近くにいるなら先に言いなさいよっ',
            'まだ眠い……あんたもここにいなさい。……お、起こしたのに二度寝する気？',
            'もう、寝顔を見てたの？　……べ、別に嫌じゃないけど、次は起こす前に声をかけなさいよ',
        ],
    ),
    (
        ';--- 朝イベント: 朝・寝顔 (TFLAG:13 == 84) ---',
        ';--- 朝イベント: 朝・音 (TFLAG:13 == 85) ---',
        [
            'おはよう。……起きるまで見てたの？　だったら、もう少し近くで言ってくれればよかったのに',
            'そんなに寝顔が気になったの？　……あたしだって、あんたの寝顔を見てたんだからおあいこよ',
            '目が合ったなら、もう隠さなくていいでしょ。朝の挨拶、ちゃんとしなさいよ',
            'あっ……起きたの？　ち、近いってば。顔を離しなさいよ……っ',
            'お、おはよう……。もう、そんなに見つめないの。あたしまで目を逸らせなくなるでしょ',
            'あんたの寝顔、ぼんやり見てただけよ。何よ、文句あるの？　……ないなら、もう少しここにいて',
            'やっと起きたわね。寝顔を見てたのはあたしなんだから、今はあたしの顔を見なさいよ',
            '目が覚めた？　なら逃げないで答えなさい。……ふふん、やっぱり寝起きの顔って隙だらけね',
            'そんな目で見返さないの。あたしが先に見てたんだから、文句は受け付けないわ',
            'な、何で起きてるのよ！　寝てると思ったから……っ。別に見てたわけじゃないわよ！',
            'おはよう、転校生……。あ、あんたの寝顔なんて珍しくないでしょ。だから、その……',
            'こっち見ないで！　……うそ、やっぱり見てなさい。あたしが話すまでよ',
        ],
    ),
    (
        ';--- 朝イベント: 朝・音 (TFLAG:13 == 85) ---',
        ';--- 朝イベント: 朝・手 (TFLAG:13 == 90) ---',
        [
            'あっ、起きちゃったの？　……ち、違うわよ。朝ごはんの準備をしてただけ！　その顔は何よっ',
            'もう、音くらいで起きなくてもいいでしょ！　……えっ、何を落としたかって？　知らないわよ！',
            'もう起きたの？　なら、そこに立ってないで朝の支度しなさいよ。……できるまで見てなさい！',
            'きゃっ！？　……あ、起きちゃったの？　ち、違うの、今の音は……っ',
            'ご、ごめんなさい！　ちょっと音がしただけで……あっ、待って、逃げてないから！',
            '何でもないわ！　朝ごはんの用意してただけだから、見ないでよっ！',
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
