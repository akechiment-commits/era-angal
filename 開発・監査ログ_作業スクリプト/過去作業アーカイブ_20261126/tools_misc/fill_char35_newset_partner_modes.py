from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_partner_modes_20261114'
FUNCTIONS = [
    (
        '@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K1, ARG, ARG:1',
        '@KOJO_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K35, ARG, ARG:1',
        True,
        [
            'あんた、そんなに遠慮しないの。あたしがリードしてあげるんだから',
            '目をそらさないで。あたしの反応をちゃんと見てなさいよ',
            'そう、力を抜きなさい。あたしが全部合わせてあげるわ',
            'ようやくその気になったのね。もっと素直にあたしに返しなさい',
            'そんなに夢中にならなくても、あたしは逃げないわよ。落ち着きなさい',
            'そう、その調子。あたしの誘いにちゃんと応えなさいよ',
            'あんたのこと、もっと見せて。あたしに隠し事はなしよ',
            'まだ余裕あるでしょ？　あたしがいいって言うまで付き合いなさい',
            '顔をそらさないの。あたしがそばにいるから、安心していいわよ',
            '無理に強がらないの。あたしがちゃんと様子を見てるわ',
            'あんたの反応をもう少し見せてよ。途中で止めたりしないから',
            'そんな顔して……。あたしに任せて、素直に感じなさい',
        ],
    ),
    (
        '@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K1, ARG, ARG:1',
        '@KOJO_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K35, ARG, ARG:1',
        True,
        [
            'あんたの誘い？　……そんなに遠慮がちじゃ、伝わらないわよ',
            'ちょっと、急に触れないで。……でも、ちゃんと声をかけてくれたのは嬉しいわ',
            'そんなに見られると緊張するじゃない。あたし、嫌だとは言ってないけど',
            'ふふん、誘うならもっと堂々としなさいよ',
            'あたしのこと、ちゃんと求めてるんでしょ？　なら、目をそらさないの',
            'いいわ、あんたのペースに合わせてあげる。……でも、乱暴はだめよ',
            'あんたなら、少しくらいわがまま言ってもいいわよ。ちゃんと聞いてあげる',
            'もう、そんな顔しないの。あたしがここにいるでしょ',
            '次はあたしから誘うから、あんたも逃げないでよね',
            'あんたが先に誘ったんだから、最後まで責任持ちなさいよ',
            'いきなり強くしないで。あたしにも準備ってものがあるんだから',
            'いいわ、少しだけ付き合ってあげる。勝手に期待しすぎないの',
        ],
    ),
    (
        '@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K1, ARG, ARG:1',
        '@TRAIN_MESSAGE_PASSIVEMODE_ACTIVEPHASE_K35, ARG, ARG:1',
        False,
        [
            '%CALLNAME:TARGET%は余裕を装って微笑み、%CALLNAME:MASTER%の反応を確かめながら手を動かした',
            '彼女は相手の顔を覗き込み、目が合うと楽しそうに動きを緩めた',
            '%CALLNAME:TARGET%は主導権を保ったまま、%CALLNAME:MASTER%の様子を見つめている',
            '彼女は相手の反応を見て、満足そうに次の行為へ移った',
            '%CALLNAME:TARGET%は自信に満ちた表情で、%CALLNAME:MASTER%の動きに合わせている',
            '彼女は楽しげに%CALLNAME:MASTER%を見つめ、主導する動きを続けた',
        ],
    ),
    (
        '@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K1, ARG, ARG:1',
        '@TRAIN_MESSAGE_PASSIVEMODE_PASSIVEPHASE_K35, ARG, ARG:1',
        False,
        [
            '%CALLNAME:TARGET%は誘われると頬を赤らめ、戸惑いながらも%CALLNAME:MASTER%の手を受け止めた',
            '彼女は一度目を伏せたあと、相手を見上げて小さくうなずいた',
            '%CALLNAME:TARGET%は肩の力を抜き、%CALLNAME:MASTER%の動きに身を委ねた',
            '%CALLNAME:TARGET%は恥ずかしそうにしながらも、%CALLNAME:MASTER%に寄り添っている',
            '戸惑っていた彼女は、相手の声に応えるように目を閉じた',
            '%CALLNAME:TARGET%は%CALLNAME:MASTER%の様子を確かめ、ゆっくりと受け入れた',
        ],
    ),
    (
        '@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K1, ARG, ARG:1',
        '@KOJO_MESSAGE_REVMODE_ACTIVEPHASE_K35, ARG, ARG:1',
        True,
        [
            'ふふん、あたしの言うことを聞きなさい。今はあたしが主導するのよ',
            '目をそらさないで。あたしがちゃんと気持ちよくしてあげる',
            'そんなに強がらなくていいわ。あたしに任せなさいよ',
            'やっと素直になったじゃない。もっとあたしに返しなさい',
            'その反応、悪くないわ。あたしのペースに合わせなさい',
            'ふふん、欲しいならちゃんと言いなさいよ。察してはあげないからね',
            '今日はあたしがリードするわ。あんたはあたしに任せなさい',
            'まだ終わりじゃないわよ。あたしが満足するまで付き合いなさい',
            'あんたのこと、もっと知りたいの。全部見せてみなさいよ',
            'そんなに驚かないの。あたしが主導したっていいでしょ',
            'まだ余裕があるなら、ちゃんと応えなさい',
            'ふふん、あんたの反応を見てると、あたしも楽しくなってくるわ',
        ],
    ),
    (
        '@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K1, ARG, ARG:1',
        '@KOJO_MESSAGE_REVMODE_PASSIVEPHASE_K35, ARG, ARG:1',
        True,
        [
            'あんた、急に触らないでよ……。でも、優しくするなら許してあげる',
            '目を閉じてって？　……な、何よ、あたしだって少しは恥ずかしいわよ',
            'ちょっと、あたしの様子を見なさい。無理はさせないでね',
            'ふふん、あんたの好きにしていいわ。……でも、あたしの合図は聞くのよ',
            'もっと近くに来なさい。そんなに遠慮しなくていいんだから',
            'あたしが受け止めてあげるわ。だから、ちゃんと気持ちを返しなさい',
            'あんたになら、少しくらい甘えてもいいわよね',
            'このままそばにいて。……そう、逃げないでよ',
            'あたしがどんな顔してるか、ちゃんと見てなさいよ',
            '何よ、そんなに優しくされたら戸惑うじゃない',
            'あんたのペースでいいけど、勝手に急がないでよ',
            '少しだけなら付き合ってあげる。勘違いしないの',
        ],
    ),
    (
        '@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K1, ARG, ARG:1',
        '@TRAIN_MESSAGE_REVMODE_ACTIVEPHASE_K35, ARG, ARG:1',
        False,
        [
            '%CALLNAME:TARGET%は%CALLNAME:MASTER%の反応を確かめるように、主導する手を緩めた',
            '彼女は相手の表情を覗き込み、余裕の笑みを浮かべている',
            '%CALLNAME:TARGET%は相手が応えるのを待ちながら、ゆっくりと動きを続けた',
            '%CALLNAME:TARGET%は積極的に相手を導き、満足そうに微笑んだ',
            '彼女は%CALLNAME:MASTER%の様子を見つめ、自分のペースを崩さずにいる',
            '彼女は主導権を楽しむように、相手に声をかけた',
        ],
    ),
    (
        '@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K1, ARG, ARG:1',
        '@TRAIN_MESSAGE_REVMODE_PASSIVEPHASE_K35, ARG, ARG:1',
        False,
        [
            '%CALLNAME:TARGET%は予想外の誘いに戸惑ったように目を瞬かせた',
            '彼女は少し身じろぎしながらも、%CALLNAME:MASTER%に受け入れる姿勢を見せた',
            '%CALLNAME:TARGET%は相手を見上げ、恥ずかしそうにうなずいている',
            '彼女は相手の求めに応え、少しずつ身を委ねていった',
            '%CALLNAME:TARGET%は戸惑いを残しながらも、%CALLNAME:MASTER%の手を受け入れた',
            '彼女は目を閉じ、相手の様子を確かめながら寄り添っている',
        ],
    ),
]


def main():
    for _, _, _, texts in FUNCTIONS:
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    actions = []
    for old_label, new_label, is_dialogue, texts in FUNCTIONS:
        starts = [i for i, line in enumerate(lines) if line in (old_label, new_label)]
        if len(starts) != 1:
            raise SystemExit(f'関数ラベルが一意に見つかりません: {old_label}')
        start = starts[0]
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('@')), len(lines))
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        if not slots:
            rendered = [f'PRINTFORMW 「{text}」' if is_dialogue else f'PRINTFORMW {text}' for text in texts]
            if not all(any(item in line for line in lines[start:end]) for item in rendered):
                raise SystemExit(f'執筆済み内容が一致しません: {new_label}')
            continue
        if len(slots) != len(texts):
            raise SystemExit(f'{old_label}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
        for index, text in zip(slots, texts):
            replacement = f'PRINTFORMW 「{text}」' if is_dialogue else f'PRINTFORMW {text}'
            lines[index] = lines[index].replace('PRINTFORMW 「」', replacement, 1)
        first_select = next((i for i in range(start + 1, end) if lines[i].startswith('SELECTCASE ')), None)
        if first_select is None:
            raise SystemExit(f'SELECTCASEが見つかりません: {old_label}')
        guards = [i for i in range(start + 1, first_select) if lines[i] == 'RETURN 0']
        if len(guards) != 1:
            raise SystemExit(f'休止RETURNが一意に見つかりません: {old_label}')
        lines[start] = new_label
        lines[guards[0]] = ''
        actions.append(new_label)
    if not actions:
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
