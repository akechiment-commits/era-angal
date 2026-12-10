from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_080_123_20261114'
TEXTS = {
    80: [
        'ちょっと、そんなに奥まで入れないで！　あたし、息ができないじゃない！',
        'あっ……苦しいって言ってるでしょ！　止まって、息をさせなさいよ',
        'もう、無理させないでよ。あたしの顔を見て、加減しなさい！',
        'あたしの様子を見て。苦しくなったらすぐ止まりなさいよ',
        '急がないの。あたしが合図するまで、ちゃんと待ちなさい',
        '少しなら平気よ。……でも、無茶はだめだからね',
    ],
    84: [
        'あっ……そこ、そんなに敏感なの？　もう、急に触らないでよ！',
        'ひゃっ、変な声が出ちゃうじゃない！　あんたのせいだからね',
        'ちょっと、やめるなら先に言ってよ。急に離れるのもびっくりするでしょ',
        'ふふん、そこを狙うのね。あたしの反応を見ながら続けなさいよ',
        'もう少しだけ力を抜いて……そう。その調子を忘れないのよ',
        'まだ終わりじゃないわ。あたしが満足するまで、集中しなさい',
    ],
    85: [
        'ひゃっ、見ないで！　あたしだって好きで見せてるわけじゃないんだから！',
        '誰かに見られたらどうするのよ……。でも、%LOCALS%に見られるのも恥ずかしい！',
        'ちょっと、笑わないでってば！　あたしを見るなら黙ってなさい！',
        'ふふん、見てるの？　でも、からかったら許さないわよ',
        'あたしのほうを見るのはいいけど、勝手に近寄らないで。そこにいなさい',
        '見たかったんでしょ？　なら、ちゃんと最後まで見てなさいよ',
    ],
    86: [
        '嫌っ、やめてよ！　勝手にそんなことさせるなんて、どういうつもり！？',
        'ちょっと、止めて！　あたしが嫌だって言ってるでしょ！',
        'こんなことするなら、先に説明しなさいよ！　もう、最悪！',
        'あんた、ふざけないで！　あたしが止めろと言ったら、すぐ止めなさい！',
        '何を考えてるのよ……。こんなことをさせるなら、今すぐやめて！',
        'もうやめなさい！　あたしのことを何だと思ってるの！？',
    ],
    90: [
        'あんたにこんなことするなんて……。もう、あたしの顔を見ないでよ！',
        'ちょっと、動かないの。あたしだって、こういうのは慣れてないんだから',
        'もう、頼んだからには最後まで付き合うわよ。途中で笑わないでね',
        'ふふん、あたしがどうしてほしいか分かるでしょ？　ちゃんとじっとしてなさい',
        'あんたの反応、面白いわね。そんなに身構えなくてもいいのに',
        'よし、今のは合格。次はあたしの合図を待ちなさい',
    ],
    110: [
        '何これ……そこまで開かれるの、恥ずかしいじゃない！',
        'あんた、入れる前に説明しなさいよ。急にしないで！',
        'ちょっと痛い……。あたしがいいって言うまで、進めないでよ',
        'ふふん、ちゃんとゆっくり入れなさい。力を入れたらすぐ止めるわよ',
        '角度を変えるなら、先に言いなさい。あたしが驚くでしょ',
        'そのくらいなら平気よ。……でも、あたしの様子は見てなさい',
    ],
    120: [
        'ん……目を閉じて。あんたの顔を見てると、緊張しちゃうじゃない',
        'キスしながらなんて……もう、あたしのペースを崩さないでよ',
        '一緒に息して……そう、焦らずにね',
        'ふふん、キスするならもっとちゃんと目を見なさいよ',
        'あたしからも、ちゃんと返してあげる。よそ見は許さないから',
        'キスをやめないで。……あんたが始めたんだから、責任持ちなさい',
    ],
    121: [
        '後ろからじゃ顔が見えないじゃない！　ちょっと、振り向くから待ちなさい',
        'あんたの息が耳にかかって……っ。もう、キスするなら先に言ってよ',
        'そんな格好で振り向かせるなんて……あたしの顔、見ないで！',
        'ふふん、後ろからでもキスはできるわ。あたしが振り向くまで待ってなさい',
        '首を痛めたくないから、あんたが顔を近づけなさいよ',
        'そのまま焦らさないの。あたしにキスするなら、ちゃんと視線を合わせなさい',
    ],
    122: [
        '顔が近いってば……。そんなに見つめられたら、力が抜けちゃうじゃない',
        'あんた、キスばっかりしてないでちゃんとあたしの顔を見なさい',
        'もう、近すぎて息が……。落ち着きなさいってば',
        'ふふん、正面からなら目をそらせないわね。あたしのことを見てなさい',
        'キスをするなら、ちゃんと腕で支えなさい。あたしが倒れたらどうするのよ',
        'あんたの唇、もうちょっと深く……っ。な、何よ、今のは聞かなかったことにして！',
    ],
    123: [
        '後ろから抱きしめるのはいいけど、ちゃんと支えてなさいよ',
        '振り向いたらキスしてくれるの？　……も、もう、期待させないでよ！',
        'あんたの腕があったかい……。……何よ、感想を言っただけよ',
        '背中を支えなさい。あたしが振り向いたら、そのままキスするわよ',
        'ふふん、離さないで。あたしのこと、ちゃんと抱きしめてなさい',
        'そのまま待って。……あたしからキスするの。勝手に動くんじゃないわよ',
    ],
}


def main():
    for texts in TEXTS.values():
        if len(texts) != 6:
            raise SystemExit('各コマンドに台詞6本が必要です')
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    function_start = next(i for i, line in enumerate(lines) if line.startswith('@KOJO_ASSI_COM_'))
    function_end = next(i for i in range(function_start + 1, len(lines)) if lines[i].startswith('@'))
    case_positions = {}
    for i in range(function_start, function_end):
        match = re.match(r'\s*CASE\s+(\d+)\b', lines[i])
        if match:
            case_positions.setdefault(int(match.group(1)), []).append(i)
    spans = {}
    for number, texts in TEXTS.items():
        if number not in case_positions or len(case_positions[number]) != 1:
            raise SystemExit(f'CASE {number} が一意に見つかりません')
        start = case_positions[number][0]
        end = next((i for i in range(start + 1, function_end) if re.match(r'\s*CASE\s+\d+\b', lines[i])), function_end)
        spans[number] = (start, end)
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        if not slots and all(f'PRINTFORMW 「{text}」' in lines[start:end] for text in texts):
            continue
        if len(slots) != 6:
            raise SystemExit(f'CASE {number}: 空スロ{len(slots)}件に対し台詞6件')
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    for number, texts in TEXTS.items():
        start, end = spans[number]
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        for index, dialogue in zip(slots, texts):
            lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
