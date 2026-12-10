from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_touch_20261114'
BRANCHES = [
    (
        ';--- 朝イベント: 朝・手 (TFLAG:13 == 90) ---',
        ';--- 朝イベント: 朝・耳 (TFLAG:13 == 91) ---',
        [
            'ん……起きたの？　だったら返事くらいしなさいよ。あたし、もう少し寝顔を見てたかったのに',
            '目が覚めたなら、あたしを見なさい。……ほら、逃げないで。朝の挨拶がまだでしょ',
            'ふふん、起こしてあげたんだから感謝しなさいよ。……あんたが気持ちよさそうにしてたから、ついね',
            'あっ、起きたの？　もう、急に動くとびっくりするでしょ！',
            'なんで起きてるのに黙ってるのよ。……恥ずかしいから、早く何か言いなさいってば',
            '目、覚めた？　ならあたしの顔を見て答えなさい。寝ぼけたままはだめよ',
            'ふふん、起きた？　あたしの目覚まし、効いたでしょ',
            'まだ寝ぼけてるの？　ほら、しゃんとしなさい。朝はこれからなんだから',
            'あたしが起こしてるんだから、もう少し付き合いなさいよ……って、何よ。照れてないわ！',
        ],
    ),
    (
        ';--- 朝イベント: 朝・耳 (TFLAG:13 == 91) ---',
        ';--- 朝イベント: 朝・ノリ (TFLAG:13 == 92) ---',
        [
            'おはよう、起きた？　耳元で呼んだらちゃんと起きるのね。案外素直じゃない',
            '耳が赤いわよ。そんなに驚く？　……ほら、早く起きなさい',
            '起きたなら、あたしが何て言ったか答えてみなさいよ。聞こえてたんでしょ？',
            'ん……起きたの？　ちょっと、耳元で息をかけたくらいでそんなに驚かないでよ',
            '目が覚めたなら返事しなさい。無視されたかと思ったじゃない',
            'こっちばかり見てないで起きなさいよ。朝なんだから',
        ],
    ),
    (
        ';--- 朝イベント: 朝・ノリ (TFLAG:13 == 92) ---',
        ';--- 朝イベント: 朝・首筋 (TFLAG:13 == 93) ---',
        [
            '起きた？　なら、あたしのほうを向いて返事しなさいよ。まだ寝ぼけてるなら、ちゃんと目を覚まさせてあげる',
            'もう起きてたの？　だったら先に言いなさいよ。あたしばっかり恥ずかしくなるでしょ',
            'まだ寝ていたい？　……だめ。起きたら一緒に朝の支度をするんだから',
            '目が覚めたなら、ちゃんと見なさいよ。見下ろしてるだけじゃ返事にならないでしょ',
            'あんた、いつまで寝ぼけてるの？　ほら、早く起きなさい。朝は待ってくれないわ',
            'ふふん、あたしの目覚ましが効いたみたいね。起きたら朝ごはんを食べなさいよ',
        ],
    ),
    (
        ';--- 朝イベント: 朝・首筋 (TFLAG:13 == 93) ---',
        ';--- 朝イベント: 朝・すり (TFLAG:13 == 105) ---',
        [
            'ん……起きた？　首筋に顔を寄せたら、そんなにびくっとするのね',
            'もう、起きたなら言いなさいよ。あたしまで驚いちゃったじゃない',
            'その顔、反則よ……。起きたのなら、ちゃんとあたしを見なさい',
            'あんた、目が覚めた？　返事しなさいよ。寝たふりは通じないわよ',
            'ふふん、首筋にキスされたら起きるでしょ？　まだぼんやりしてるなら、あと一回よ',
            '朝からくすぐったかった？　……あたしも、あんたが変な声出すからびっくりしたわ',
        ],
    ),
    (
        ';--- 朝イベント: 朝・すり (TFLAG:13 == 105) ---',
        ';--- 朝イベント: 朝・足腰 (TFLAG:13 == 106) ---',
        [
            'ん……朝？　もう起きてたの？　だったらそう言いなさいよ……まだ離れたくないの',
            'ふふん、あたし、気づかないうちにこんなにくっついてたの？　……ちょっと、笑わないで',
            'あんた、あったかいわね……って、何よっ。そんなにじっと見たら、あたしだって意識するでしょ',
            'んっ……あれ、目が覚めてる？　もう少し寝てると思ったのに……',
            'な、何よ。寝ぼけてただけ！　あたしが寄っていったなんて、言わないでよね',
            'ちょっと、もう起きるの？　……朝ごはんまで、もう少しこうしていなさいよ',
            '目が覚めた？　なら、あたしが起こすまでそのままでいなさいよ',
            'もう、起きてたなら言いなさい。あたしまで変な気分になっちゃったでしょ',
            'ふふん、寝ぼけて甘えてるくらい許しなさいよ。たまにはあたしだってこうしたいの',
        ],
    ),
    (
        ';--- 朝イベント: 朝・足腰 (TFLAG:13 == 106) ---',
        ';--- 朝イベント: 朝乱交 (TFLAG:13 == 107) ---',
        [
            'ん……もう起きたの？　もう少しこのまま、あんたのそばにいたいわ',
            '目が合っちゃった。……もう、そんなに見つめないでよ。まだ朝なんだから',
            'ほら、動かないの。足が絡まってるでしょ？　……自分でほどきなさいよ',
            'ふふん、起きた？　ならあたしの顔を見て、ちゃんとおはようって言いなさい',
            '起きる前からそばにいたの。……何よ、あたしだってたまには甘えたいのよ',
            '朝からこの距離、いいでしょ？　……でも起きたなら、あたしの合図で離れなさいよ',
            '目が覚めたなら、こっちを見なさい。そんなに驚かなくてもいいでしょ',
            '朝から生意気な顔して……。まだ目が覚めてないの？　だったら起こしてあげる',
            'ふふん、そんな顔するのね。あたしの目を見なさい、逸らすのは禁止よ',
        ],
    ),
]
OLD_COMMENT = '; ◆書き方: 手を握り合う朝。穏やかな幸福感が軸。'
NEW_COMMENT = '; ◆書き方: 眠る相手への手のいたずらに気づかれた場面。相手の反応への満足と、かなの照れ・強気を。'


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
        raise SystemExit('朝・手の注記が一致しません')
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
