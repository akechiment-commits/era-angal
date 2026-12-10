from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_remaining_events_20261114'
FUNCTIONS = [
    (
        '@CHAR_UNAWARE_VIRGIN_1',
        '@CHAR_UNAWARE_VIRGIN_35',
        True,
        False,
        [
            'うそ……あたし、初めてじゃなかったの？　あんたにあげたかったのに……',
            'あたし、ずっと初めてだと思ってた……。どうして何も思い出せないの？',
            'あなたに初めてをあげるって決めてたのに……。もう、頭が真っ白よ',
            'え……あたし、初めてじゃないの？　そんなの知らなかった……',
            'あたしのことなのに、あたしが知らないなんて……。ねえ、あなたは何か知ってるの？',
            '転校生に捧げたかったのに……。どうして、覚えてないのよ……',
            '何で、あたし……初めてじゃないの？　ちょっと、説明しなさいよ！',
            '嘘でしょ？　あたし、いつそんなことしたの？　……あなた、何か知ってるの？',
            'どうして、あたしの体が……？　こんなの、あたしのことじゃないみたい……',
        ],
    ),
    (
        '@TRAIN_MESSAGE_UNAWARE_VIRGIN_1',
        '@TRAIN_MESSAGE_UNAWARE_VIRGIN_35',
        False,
        True,
        [
            '%CALLNAME:TARGET%は血がないことに気づき、表情を失った。震える指が自分の体を確かめている',
            '彼女の瞳が揺れ、%CALLNAME:MASTER%を見上げたまま言葉を詰まらせる',
            '信じられないというように首を振った%CALLNAME:TARGET%の頬を、涙が伝っていった',
            '%CALLNAME:TARGET%は青ざめ、何度も首を振る。思い出そうとするほど目が泳いでいく',
            '彼女は口元を押さえ、動揺を隠すように視線をそらした',
            '%CALLNAME:TARGET%は言葉を探しながら、震える手で%CALLNAME:MASTER%を押し返した',
            '%CALLNAME:TARGET%は眉を寄せて自分の体を確かめ、困惑したように%CALLNAME:MASTER%を見た',
            '彼女は状況を理解できず、警戒するように一歩身を引いた',
            '%CALLNAME:TARGET%は顔をこわばらせ、答えを求めるように%CALLNAME:MASTER%を見つめた',
        ],
    ),
    (
        '@COM310_K1',
        '@COM310_K35',
        True,
        True,
        [
            'ふふん、上手くできたじゃない。あたしの教え方がよかったのね',
            'ほら、やればできるでしょ。次もあたしの言うとおりにしなさい',
            'うまくいったわ！　……何よ、喜ぶのはあたしの方よ',
            'えっ、ちゃんとできたの？　あたし、思ったより才能あるのかしら',
            'やった！　成功したわね。……な、何よ、あんたが手伝ったからよ',
            'ふふん、初めてにしては上出来ね。ちゃんと褒めなさいよ',
            'あれ……失敗？　ごめん、あたしがちゃんとしなきゃだめだったのに',
            'ちょっと、何を間違えたのよ。あんたも見てたなら教えなさいよ！',
            '次は絶対うまくやるわ。……だから、今日は笑わないでね',
            'うそ、失敗？　もう、何よ、あたしが悪いって言いたいの？',
            'ああもう、あと少しだったのに！　次は絶対成功させるわよ',
            '危ない結果じゃなかった？　……ならいいわ。今度は順番を確認しなさいよ',
        ],
    ),
    (
        '@KOJO_MEMORY_ERASE_K1',
        '@KOJO_MEMORY_ERASE_K35',
        True,
        False,
        [
            'あの……どなたですか？　あなたの顔を見ると胸が苦しいのに、名前が出てこないんです',
            'あたしとあなた、前に会ったことある？　大事なことがあった気がするのに……思い出せない',
            'あんた、誰？　……ごめん、知らない人のはずなのに、なんだか落ち着かないわ',
            'あの、私に何か用ですか？　あなたのことを思い出せないんです',
            'すみません、あなたはどなた？　あたし、会ったことがあるのかしら',
        ],
    ),
]


def main():
    for _, _, quoted, _, texts in FUNCTIONS:
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    changed = False
    for old_label, new_label, quoted, remove_guard, texts in FUNCTIONS:
        starts = [i for i, line in enumerate(lines) if line in (old_label, new_label)]
        if len(starts) != 1:
            raise SystemExit(f'関数ラベルが一意に見つかりません: {old_label}')
        start = starts[0]
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('@')), len(lines))
        placeholder = 'PRINTFORMW 「」' if quoted else 'PRINTFORML'
        slots = [i for i in range(start + 1, end) if lines[i].strip() == placeholder]
        if not slots:
            rendered = [f'PRINTFORMW 「{text}」' if quoted else f'PRINTFORML {text}' for text in texts]
            if not all(any(item in line for line in lines[start:end]) for item in rendered):
                raise SystemExit(f'執筆済み内容が一致しません: {new_label}')
        elif len(slots) != len(texts):
            raise SystemExit(f'{old_label}: 空スロ{len(slots)}件に対し台詞{texts.__len__()}件')
        else:
            for index, text in zip(slots, texts):
                replacement = f'PRINTFORMW 「{text}」' if quoted else f'PRINTFORML {text}'
                lines[index] = replacement
            changed = True
        if remove_guard and lines[start] == old_label:
            first_branch = next((i for i in range(start + 1, end) if lines[i].startswith('IF ') or lines[i].startswith('SELECTCASE ')), None)
            if first_branch is None:
                raise SystemExit(f'最初の分岐が見つかりません: {old_label}')
            guards = [i for i in range(start + 1, first_branch) if lines[i] == 'RETURN 0']
            if len(guards) != 1:
                raise SystemExit(f'休止RETURNが一意に見つかりません: {old_label}')
            lines[guards[0]] = ''
            changed = True
        if lines[start] == old_label:
            lines[start] = new_label
            changed = True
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
