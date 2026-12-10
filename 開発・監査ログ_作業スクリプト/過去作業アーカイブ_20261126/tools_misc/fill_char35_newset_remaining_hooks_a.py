from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_remaining_hooks_a_20261114'
FUNCTIONS = [
    (
        '@KOJO_PUSH_OVER_1',
        '@KOJO_PUSH_OVER_35',
        True,
        False,
        [
            'ふふん、今日はあたしからよ。あんた、逃げるつもりじゃないでしょうね？',
            'もう帰っちゃうの？　だめ。今夜はあたしの相手をしなさいよ！',
            'あたしが誘ってるんだから、ちゃんとこっちに来なさい。……冗談じゃないわよ',
            'ちょっと、まだ帰るのは早いでしょ！　あたしが話したいことあるのよ',
            'あたしが呼び止めたんだから、ちゃんと聞きなさいよ',
            'な、何よ、帰ろうとしてるの？　あたしの気持ちくらい察しなさい！',
            'まだ帰さないわよ。今日はあたしが決めるから、ついてきなさい',
            'せっかく二人になったのに、帰るなんて許さないわ。ほら、こっちに来なさい',
            'あんたと離れたくないの。……何よ、そんなに驚かないで',
            'やっと二人きりになれたんだから、少しくらい付き合いなさいよ',
            'あたしが今、帰りたくないって言ってるの。ちゃんと聞きなさい',
            'ここで別れるのはもったいないでしょ。まだ話したいことがあるんだから',
        ],
    ),
    (
        '@KOJO_EVENT_COM_1',
        '@KOJO_EVENT_COM_35',
        True,
        False,
        [
            'あんた、少しは大人しくしてなさいよ……あたしだって緊張するんだから',
            'ふふん、いい反応だったわね。次はあたしの番よ',
            'もう、触るなら最後まで責任持ちなさいって言ってるでしょ',
        ],
    ),
    (
        '@KOJO_TRAIN_MESSAGE_K1',
        '@KOJO_TRAIN_MESSAGE_K35',
        False,
        True,
        [
            '%CALLNAME:TARGET%は%CALLNAME:MASTER%の話に耳を傾け、時折意見を挟んでいる',
            '彼女は腕を組んで考え込み、納得すると小さくうなずいた',
            '話が一区切りつくと、%CALLNAME:TARGET%は満足そうに%CALLNAME:MASTER%を見た',
        ],
    ),
    (
        '@COUNTER_KOJO_K1',
        '@COUNTER_KOJO_K35',
        True,
        False,
        [
            'もう起き上がれないの？　ふふん、あたしのそばから勝手に離れないでよ',
            'あんたが力尽きるまで付き合ったんだから、起きるまでここにいなさい',
            'ふふ、あたしのことだけ見てなさい。起きるまで、どこにも行かせないわよ',
            'あたしの勝ちね。あんた、少しは身の程を知りなさいよ',
            'もう逃げられないわ。あたしが全部しつけ直してあげる',
            'ふふん、あたしが上だって分かった？　なら今後は言うことを聞きなさい',
        ],
    ),
    (
        '@LOOK_VIDEO_KOJO_K1',
        '@LOOK_VIDEO_KOJO_K35',
        True,
        False,
        [
            'えっ、これあたしなの？　……もう、こんな映像をあんたと見るなんて恥ずかしいじゃない',
            'そんなに見つめないの。あたしだって、自分の姿は照れるんだから',
            '最後まで見るなら、感想はちゃんと言いなさい。逃げるのは禁止よ',
            'あたしの映像を見るの？　……そんなに期待した顔しないでよ',
            'これ、いつ撮ったの？　もう、先に教えてくれたら心の準備できたのに',
            'ちょっと、笑わないで！　見たいなら真面目に見なさいよ',
        ],
    ),
    (
        '@COSTUME_SHOW_K1',
        '@COSTUME_SHOW_K35',
        True,
        False,
        ['どう？　あたしに似合ってるでしょ。感想はちゃんと口にしなさいよ'],
    ),
    (
        '@COSTUME_PLAY_SHOW_K1',
        '@COSTUME_PLAY_SHOW_K35',
        True,
        False,
        ['あたし、これを着たままなんだからね。……ふふん、目を離したらだめよ'],
    ),
]


def main():
    for _, _, _, _, texts in FUNCTIONS:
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
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        if not slots:
            expected = [f'PRINTFORMW 「{text}」' if quoted else f'PRINTFORMW {text}' for text in texts]
            if not all(any(item in line for line in lines[start:end]) for item in expected):
                raise SystemExit(f'執筆済み内容が一致しません: {new_label}')
        elif len(slots) != len(texts):
            raise SystemExit(f'{old_label}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
        else:
            for index, text in zip(slots, texts):
                replacement = f'PRINTFORMW 「{text}」' if quoted else f'PRINTFORMW {text}'
                lines[index] = lines[index].replace('PRINTFORMW 「」', replacement, 1)
            changed = True
        if remove_guard and lines[start] == old_label:
            selector = next((i for i in range(start + 1, end) if lines[i].startswith('SELECTCASE ')), None)
            if selector is None:
                raise SystemExit(f'SELECTCASEがありません: {old_label}')
            guards = [i for i in range(start + 1, selector) if lines[i] == 'RETURN 0']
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
