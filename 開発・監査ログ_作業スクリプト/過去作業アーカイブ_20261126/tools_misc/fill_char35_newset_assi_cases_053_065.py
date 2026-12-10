from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_053_065_20261114'
TEXTS = {
    53: [
        'え、そんなに撮るの？　あたしの顔まで映すんじゃないわよ！',
        'ちょっと、撮ってるなら声を出さないで。あとでちゃんと見せなさいよ',
        '恥ずかしいんだから、勝手に残すのはなしよ！　あたしの許可をもらいなさい',
        'ふふん、あたしのことをきれいに撮りなさいよ。変な角度は禁止だからね',
        'そんな顔で見てないで、ちゃんと声も残しておきなさい',
        'この記録を外に出したら許さないわ。見たいなら、あたしに聞きなさい',
    ],
    54: [
        'ちょっと、人が通ったらどうするのよ！　声を抑えなさい！',
        'あんた、こんなところで……もう、落ち着かないじゃない',
        '誰かに見つかったらどうするの！　あたしの顔ばかり見てないで周りを確認しなさい！',
        '外だからって浮かれないの。あたしの声が聞こえないように静かにしなさい',
        'ふふん、見られそうで落ち着かない？　あたしの指示に従いなさいよ',
        'もう少しだけここにいるわ。誰か来たらすぐ止めるのよ',
    ],
    57: [
        'そんな格好で人前に出すなんて……っ。もう、あんたが責任持ちなさいよ',
        '笑わないで。あたしだって恥ずかしいんだから、ちゃんとそばにいなさい',
        'ちょっと、見られてる気がするじゃない！　あたしのことを見なさいよ',
        'ふふん、恥ずかしがってる顔が見たいの？　それなら最後まで付き合いなさい',
        '見られても、あたしは平気よ。……あんたがそばにいるならね',
        'この格好を見ていいのはあんただけよ。誰かに話したら承知しないわ',
    ],
    58: [
        'お湯が熱いってば！　あんた、先に温度を確かめなさいよ',
        '湯気でよく見えないじゃない……。そばにいるなら、ちゃんと返事しなさい',
        'もう、濡れた髪に触らないの！　洗うならあたしが言ってからにしなさいよ',
        'ふふん、せっかく一緒に入ってるんだから、あたしの髪くらい丁寧に洗いなさい',
        'お湯をかけるなら、熱くないか先に聞きなさいよ。あたしが平気でも油断しないの',
        'のぼせる前に出るわよ。あんたもぼんやりしてないで、さっさと上がりなさい',
    ],
    59: [
        'この格好、そんなに見ないでよ……。あたしも慣れてないんだから',
        'エプロンを外すの？　……っ、急に手を出さないで！',
        'ちょっと待って、まだ心の準備が……。もう、あんたのペースが早すぎるのよ',
        'ふふん、新妻姿のあたしに見惚れてるの？　ちゃんと見て感想を言いなさい',
        '外すのはいいけど、最後まであたしの目を見てなさい',
        'この格好、似合ってるでしょ？　はい、感想を言いなさいよ',
    ],
    60: [
        'あたしからキスするなんて……っ。もう、笑ったら絶対に許さないから！',
        '目を閉じて。……な、何よ、あたしがするって言ってるでしょ',
        '唇が触れるだけでこんなに緊張するなんて……。あんたのせいだからね',
        'ふふん、今度はあたしからよ。ちゃんと受け止めなさい',
        '逃げないで。あたしが満足するまで、そこでじっとしてなさい',
        'あんたの反応、かわいいわね。もう一回してあげるから、目を閉じなさい',
    ],
    61: [
        'あたしにさせるの？　ちょっと……相手の気持ちくらい確認しなさいよ',
        '嫌がってるならやめるわよ。……あんたも、よく相手を見てなさい',
        'はぁ、分かったわよ。けど無理はさせないから、あんたも勝手に急かさないの',
        'ふふん、あたしが主導するわ。嫌ならすぐ教えてよ',
        'ちゃんと目を合わせて。平気かどうか、声に出して確かめなさい',
        'あんたはよく見てなさい。相手が少しでも嫌がったら、あたしが止めるからね',
    ],
    62: [
        'あんたが動いたら揃わないでしょ。%LOCALS%、もう少し合わせて！',
        'うぅ……二人で息を合わせるのって難しいじゃない。少し待ちなさいよ',
        'そんなに急がないの！　転校生も%LOCALS%も、あたしの合図を聞きなさい',
        'ふふん、%LOCALS%と息を合わせるのね。転校生、あたしの指示通りにしなさいよ',
        '転校生、逃げないの。%LOCALS%、あんたもちゃんと支えなさい',
        'いいわ、二人で合わせるの。……何よ、転校生。そんなに照れないでよ',
    ],
    63: [
        'くっつきすぎ……っ。%LOCALS%の顔が近いと、あたしまで緊張するじゃない',
        'あたしが上手く動けなくても笑わないでよ！　もう、優しく合わせなさい',
        'ちょ、ちょっと力を入れすぎ！　%LOCALS%も、あたしの顔を見なさいよ',
        'ふふん、%LOCALS%、あたしの動きに合わせなさい。勝手にずらさないの',
        '目を閉じないで、ちゃんとあたしを見なさいよ。……あたしも見るから',
        'そのまま、もう少しだけ続けて。%LOCALS%、あんた上手じゃない',
    ],
    65: [
        'あたしに何をさせる気？　%LOCALS%が嫌がったら、すぐに止めるからね！',
        '待って、まずは%LOCALS%の気持ちを聞かせなさいよ。無理やりなんて、あたしは嫌だから！',
        'あたしがやるの？　……分かったわ。でも少しでも嫌なら、すぐやめるからね',
        'あたしを使うつもり？　なら、ちゃんと%LOCALS%の様子を見るわ。嫌がったらすぐ止めるのよ',
        'ふふん、主導するのはあたしよ。%LOCALS%、嫌ならちゃんと言いなさい',
        'あんたも%LOCALS%も、あたしの合図を聞きなさい。無理はさせないからね',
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
