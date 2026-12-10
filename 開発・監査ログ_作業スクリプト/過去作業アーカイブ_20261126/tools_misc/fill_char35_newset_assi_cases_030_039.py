from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_030_039_20261114'
TEXTS = {
    30: [
        '手でしてほしいの？　……分かったわよ。力を入れすぎたら怒るからね',
        'あ、あんたの反応が手に伝わるの……。もう、変に意識するじゃない',
        '満足した？　……まだなら、あたしの手を離さないでって言いなさいよ',
        'ふふん、もっと気持ちよくしてあげるわ。あたしの手に合わせなさい',
        '急に動かないの。あたしがペースを決めるから、黙って任せなさい',
        '今の反応、ちゃんと見てたわよ。次はもっと焦らしてあげる',
    ],
    31: [
        'な、何よ……口で？　……分かったわよ。でも無理はさせないからね',
        'もう、顔を近づけられると恥ずかしいじゃない。あんたも目を閉じなさいよ',
        'ちょっと、急に動かないの。あたしだって慣れてないんだから！',
        'ふふん、あたしに任せなさい。あんたは余計な力を入れないの',
        '顔を上げなさい。ちゃんと見ながら、感想を言いなさいよ',
        'あんたの反応、あたしに隠せると思ってるの？　もっと正直になりなさい',
    ],
    32: [
        '胸を使うなんて……っ。もう、そんなに見ないで、ちゃんと感想を言いなさい',
        'あんたが喜ぶならしてあげるけど、変な顔で見ないのよ！',
        'わっ、急に動かない！　あたしまでびっくりするでしょ',
        'ふふん、あたしの胸、いいでしょ？　ちゃんと感謝しなさいよ',
        'そこは優しくしなさい。あんたの反応は、あたしが見てるんだからね',
        'もう、すぐ夢中になるんだから。焦らしてあげるから、あたしを見てなさい',
    ],
    33: [
        'ちょっと、脚を強く閉じすぎよ！　痛くなったらどうするの',
        'あたしの動きに合わせなさいよ。勝手に動くと、落ち着かないじゃない',
        'もう、そんなに力がいるの？　あんた、焦りすぎよ',
        'ふふん、あたしの脚に挟まれた気分はどう？　もっとちゃんと感じなさい',
        'そのまま腰を動かすの。……あたしのペースに合わせるのよ',
        '焦らすのは好き？　それなら、あたしも調子に乗っちゃうわよ',
    ],
    34: [
        'あんたの上に乗るなんて……。目をそらさないでよ、あたしも頑張るんだから',
        'ちょっと、動くなってば！　あたしが自分で合わせるから、ちゃんと支えなさい',
        'もう、あたしが上にいると落ち着かない？　……あたしもよ',
        'ふふん、今日はあたしが上よ。あたしの動きにちゃんとついてきなさい',
        'あんた、受け身でいるだけじゃだめ。手を添えて、あたしを支えなさい',
        'どう？　あたしの方が上手じゃない。……ちゃんと認めなさいよ',
    ],
    35: [
        'こんなに近くで踊るなんて……。目をそらさないで、あたしが恥ずかしくなるでしょ',
        'あんた、息を止めてない？　もう、じっと見てないでちゃんと反応しなさいよ',
        'もう、泡が冷たいじゃない！　少しはあたしに合わせて動きなさい',
        'ふふん、どう？　あたしの身体、ちゃんと見なさいよ',
        '近いからって照れないの。今日はあたしがサービスしてあげるんだから',
        'そこに立ってるだけじゃだめ。あたしに合わせて、手を貸しなさいよ',
    ],
    36: [
        '上に乗るのはいいけど、後ろは急にだめ。あたしの合図を待ちなさい',
        'あっ……っ、そんなに強く動かないで！　あたし、慣れてないんだから',
        'あんた、支えて……って、ちょっと、そんなにじっと見ないでよ！',
        'ふふん、今日はあたしが上よ。後ろでも、あたしのペースに合わせなさい',
        'もっとしっかり支えなさい。あたしが好きに動けるようにしてよ',
        'あたしが止めるまで、力を抜かないで。……いい？',
    ],
    37: [
        '足でって……。もう、そんなに期待した顔しないでよ！',
        'ちょっと、あたしの足をそんなに強く使わないで。優しくしなさい',
        'あんた、ちゃんと感想を言いなさいよ。……黙られると余計恥ずかしいじゃない',
        'あたしの足、気持ちいい？　ふふん、もっと正直に言いなさい',
        '力加減はあたしが決めるわ。あんたは余計なことせず、任せなさい',
        'もう、こんなに喜んじゃって。次はもっと焦らしてあげるから',
    ],
    38: [
        'お尻を使うなんて、恥ずかしいでしょ！　そんなに見るなら、ちゃんと褒めなさいよ',
        'あんた、力を入れすぎよ。あたしの動きに合わせて、ゆっくりしなさい',
        'ちょっと、急に動くのは禁止！　びっくりするでしょ',
        'ふふん、いいでしょう？　あたしに合わせて、ちゃんと動きなさいよ',
        'そのまま腰を合わせて。あたしが動きやすいように、ちゃんと支えなさい',
        'あんた、すぐ夢中になるのね。……でも、あたしがいいって言うまで続けなさい',
    ],
    39: [
        'これ、あんたに使うの？　……うぅ、目の前でやるの恥ずかしいじゃない',
        'あんた、そんなに見ないで……。あたし、ちゃんとできてる？',
        'い、痛くない？　こういうのは初めてだから、ちゃんと言いなさいよ',
        'ふふん、これであんたを気持ちよくしてあげるわ。じっとしてなさい',
        'どう？　あたしの手つき、悪くないでしょ。最後まで目を離さないでよ',
        'あたしに任せなさい。変なところで止めたりしないから、ちゃんと力を抜くの',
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
