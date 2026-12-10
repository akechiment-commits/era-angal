from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_191_200_20261114'
TEXTS = {
    191: [
        '手でしてほしいの？　……分かったわ。強くしすぎたらすぐ言いなさいよ',
        'あんた、急に動かないの！　あたしの手の動きに合わせなさい',
        'もう、こんなに緊張するなんて……。あたしが止めるまで、離れないでよ',
        'ふふん、あたしの手つき、気持ちいい？　ちゃんと感想を言いなさい',
        '勝手に急ぐのは禁止。あたしが決めた速さに合わせなさい',
        'あんたの反応を見ながら続けるわ。……何よ、手を止めたらだめでしょ',
    ],
    192: [
        '胸でって……。もう、そんなにじっと見ないでよ！',
        'あんたが喜ぶなら、少しだけ……。でも無理に押しつけないで',
        'ひゃっ、急に動かない！　あたしが合わせるまで待ちなさい',
        'ふふん、あたしの胸に夢中なの？　なら、ちゃんとあたしの顔も見なさい',
        '焦らさないの。あたしが動くから、あんたは合わせなさいよ',
        'そのくらいなら平気。もっと欲しいなら、ちゃんとお願いしなさい',
    ],
    193: [
        'え、あたしがするの？　……分かったわ。でも痛かったらすぐ言いなさい',
        '%LOCALS%、目を合わせて。あたしがちゃんと様子を見るから、無理はしないの',
        'もう、あたしだって緊張してるんだから。変な顔しないで、ちゃんと支えなさいよ',
        'ふふん、今日はあたしがリードするわ。%LOCALS%、ちゃんと受け止めなさい',
        'あたしのペースに合わせなさい。先に動いたら、すぐ止めるわよ',
        '目をそらさないの。あたしがどうしたいか、ちゃんと見ていなさい',
    ],
    194: [
        '後ろからなんて……。あんたの顔が見えないじゃない！',
        '%LOCALS%、声で返事しなさい。見えないと、あたしも落ち着かないでしょ',
        'もう、急に動かないの。あたしの合図を待ちなさいよ',
        'ふふん、後ろからでも主導権はあたしよ。%LOCALS%、あたしに合わせなさい',
        '声を聞かせて。勝手に進めないで、あたしの様子を確かめなさい',
        'その調子よ。……何よ、褒めてるんだから、もっとしっかりしなさい',
    ],
    195: [
        'ちょっと、上から乗るならあたしの動きに合わせて！',
        'あんたが動くと、こっちまで揺れるじゃない。少しじっとしてなさいよ',
        'ふふん、あたしが主導するわ。……でも、支えるのはあんたの役目よ',
        'ふふん、あたしの上で動くなら、ちゃんとあたしの様子を見なさい',
        '%LOCALS%、あたしを支えなさい。勝手に動いたら調子が狂うでしょ',
        'そのくらいならいいわ。あたしが合図するまで、余計なことはしないの',
    ],
    196: [
        'それを使うの？　あたしはまだ慣れてないんだから、急にしないでよ',
        '痛かったらすぐ止めて。あんたも、あたしの顔をよく見てなさい',
        'ちょっと、奥まで入れないでよ！　あたしがいいって言うまで待ちなさい',
        'ふふん、使うならあたしの合図を守りなさいよ',
        '体を預けるけど、加減はあんたに任せない。あたしが決めるから',
        'その調子なら続けていいわ。少しでも変だと思ったら止めなさいよ',
    ],
    197: [
        'お風呂でゆっくりするのも悪くないわね。……あんた、のぼせる前に休みなさいよ',
        '髪を洗ってあげる。……いや、逆でしょ？　もう、早くこっち向きなさい',
        '肩まで浸かってると落ち着くわ。あんたも少しは静かにしてなさい',
        'ふふん、あたしの髪をちゃんと洗いなさい。目に入れたらだめよ',
        'お風呂上がりは水分を取るのよ。あんたも忘れないで',
        '今夜くらい、ゆっくり話しましょ。あたしが帰るまで付き合いなさい',
    ],
    198: [
        '外で二人きりなんて、ちょっと落ち着かないわね……。でも、置いていかないでよ',
        'あんた、どこに行くの？　ほら、ちゃんと並んで歩きなさいよ',
        '景色はきれいね……。あたし、あんたと来られてよかったわ',
        'ふふん、せっかく外に来たんだから、あたしのエスコートをしなさいよ',
        '手をつなぐの？　……いいけど、あたしの歩幅に合わせなさい',
        '帰る時間よ。もう少しだけ歩いて、ちゃんと家まで送っていきなさい',
    ],
    199: [
        '花嫁衣装って……。もう、そんなにじっと見ないでよ！',
        'あんた、似合ってるって言いなさいよ。……ちゃんと言うまで帰さないから',
        'こんな格好、恥ずかしいじゃない……。でも、あんたに見せたかったの',
        'ふふん、新妻姿のあたし、きれいでしょ？　返事は？',
        'その格好でじっとしてなさいって？　……いいわ、あたしの言うことも聞きなさいよ',
        '何よ、新妻ごっこがしたいの？　……冗談でも、もう少し真面目に言いなさい',
    ],
    200: [
        '胸を合わせるなんて……。あんた、顔が近いってば！',
        'ちょっと、そんなに押しつけたら苦しいじゃない。ゆっくりね',
        'もう、誰が先に動くか決めなさいよ。……あたしから？　いやよ、恥ずかしいじゃない',
        'ふふん、あたしと%LOCALS%の胸、ちゃんと合わせなさい',
        '先に動いた方が負けね。……何よ、その顔！　あたしは本気よ',
        '目をそらさないの。あたしも恥ずかしいんだから、あんたも付き合いなさい',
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
