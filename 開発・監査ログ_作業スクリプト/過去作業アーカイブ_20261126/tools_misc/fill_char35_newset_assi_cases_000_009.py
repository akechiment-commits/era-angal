from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_000_009_20261114'
TEXTS = {
    0: [
        'ひゃっ、ちょっと……急に触らないでよ！　するなら、あたしの顔を見てからにしなさい',
        'あ、あんたの手、近いってば……。もう、そんなに丁寧にされたら困るじゃない',
        'べ、別に嫌じゃないわ。でも力を入れすぎないで。ちゃんと加減しなさいよ',
        '%LOCALS%、そこはもっとゆっくり。あたしの反応を見てから動きなさいよ',
        'ふふん、なかなかやるじゃない。焦らさないで、最後までちゃんと付き合いなさい',
        'ちょっと、手を止めないの。せっかくあたしが許してるんだから、続けなさい',
    ],
    1: [
        'え、えっ……そこまでしなくていいってば！　……でも、やめてとは言ってないからね',
        'あんた、そんなに近くで……っ。もう、ちゃんと優しくしなさいよ',
        'ひゃうっ……声が出ちゃうじゃない！　先に言いなさいってば',
        'んっ……上手じゃない。もう少しだけそのまま続けなさい',
        'あたしの顔を見なさいよ。反応を確かめながら、丁寧にしなさい',
        'そう、その調子。……何よ、褒めてるんだから調子に乗らないの',
    ],
    2: [
        'そ、そこは……！　あんた、急に触らないでよ。もう少しゆっくりしなさい',
        'な、何よ、その手……。そんなところ、どうしたらいいか分からないじゃない！',
        'ひゃっ……っ！　驚くでしょ。始める前にひとこと言いなさいよ',
        'ふふん、そこを触るのね。焦らさないで、ちゃんと様子を見ながら続けなさい',
        'もう少し力を抜いて……そう。あんた、案外器用じゃない',
        'やめないで。あたしがいいって言ったんだから、最後までちゃんと責任持ちなさい',
    ],
    3: [
        'ちょっと、見てないでよ！　……見られてると、余計に意識しちゃうでしょ',
        'あんたが見てると落ち着かないの。……でも、あっち向けとは言ってないわ',
        'もう、そんなに見つめないで！　感想を言うなら、ちゃんといいところを褒めなさいよ',
        'ふふん、見ててもいいわよ。あんたがどういう顔するか、あたしが知りたいだけ',
        '目をそらさないで。あんたが見てるから、あたしもやめられないんだから',
        '何よ、その真剣な顔。そこまで気になるなら、ちゃんと最後まで見てなさい',
    ],
    4: [
        'な、何して……っ。そんなに一生懸命にならなくていいわよ！',
        'あんた、口を離して……って、急に止めるのもだめ！　もう、ちゃんと様子を見なさい',
        'っ……うぅ、顔を見ないで。あたしだって、こういうのは慣れてないんだから',
        'ふふん、丁寧にしなさい。あたしの反応を見て、力を抜くのよ',
        'そんな顔するくらいなら、最後まで責任持って続けなさい',
        'うん、悪くないわ。……褒めたんだから、そのまま続けなさいよ',
    ],
    5: [
        'きゃっ、胸はそんなに強く揉まないの！　優しくしなさいよ',
        'あんたの手、どこ置いてるのよ！　……ちょっと、離さなくていいとは言ってないわ',
        'ひゃっ……っ。こんなに敏感だなんて、あたし聞いてないわよ！',
        'そのくらいなら平気よ。もう少しだけ強くしてもいいわ',
        '胸ばかり見ないの。あたしの顔もちゃんと見て、どうすればいいか考えなさい',
        'なかなかいいじゃない。焦らず、ちゃんと丁寧に続けてよね',
    ],
    6: [
        'んっ……！　もう、急にキスするなんて心の準備ができてないわよ',
        'ちょっと、長すぎるってば……。……でも、まだ離れなくていいわ',
        'あんたとキスしてるだけでこんなに緊張するなんて……。誰にも言わないでよ！',
        'ふふん、下手じゃないじゃない。息継ぎくらいしなさい、あたしは逃げないわよ',
        'もう少し近くに来なさい。……な、何よ、キスくらいで照れてるわけじゃないわ',
        'ん……あたしのペースに合わせなさいよ。そう、そこは上手ね',
    ],
    7: [
        '何もしないの？　だったら話くらいしなさいよ。気まずいでしょ',
        'あんたが黙ってると、あたしまで何を言えばいいか分からないじゃない',
        '少し休憩？　……いいわよ。あたしの隣に座るくらいは許してあげる',
        'ふふん、たまには何もしない時間もいいわね。あんた、ちゃんと座りなさいよ',
        'じっとしてるなら、あたしの話を聞いて。……途中で寝たら許さないから',
        '次に動くまで少し休みましょ。あんた、無理しすぎよ',
    ],
    8: [
        'ちょっと、そこに指を入れるなんて……っ。急にしないでって言ったでしょ',
        'ひゃうっ……あ、あんた、そんなに奥まで……。もう、加減しなさいよ！',
        'だめって言うと思った？　……ちょっと待って、心の準備させなさい',
        '指先で焦らさないの。あたしの様子を見て、ちゃんと動かしなさいよ',
        'そう、そのまま……。ふふん、慣れてるじゃない。もっと丁寧に続けて',
        'やめるのはまだ早いわ。あたしがいいって言うまで、気を抜かないの',
    ],
    9: [
        'ちょ、ちょっと……そんなところ舐めるなんて聞いてないわよ！',
        'あんた、顔を近づけすぎ！　……もう、変な声が出たら責任取りなさい',
        'ひゃっ……っ。やめてとは言ってないけど、急にするのは禁止よ',
        'ふふん、後ろから攻めるなんて大胆ね。あたしの反応を見て続けなさい',
        'そこまで気に入ったの？　……あんた、ほんとに熱心ね。もう少し丁寧にしなさい',
        'もう、舐め方が中途半端よ。あたしがいいって言うまで続けなさい',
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
            number = int(match.group(1))
            case_positions.setdefault(number, []).append(i)
    for number, texts in TEXTS.items():
        if number not in case_positions or len(case_positions[number]) != 1:
            raise SystemExit(f'CASE {number} が一意に見つかりません')
        start = case_positions[number][0]
        end = next((i for i in range(start + 1, function_end) if re.match(r'\s*CASE\s+\d+\b', lines[i])), function_end)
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
        start = case_positions[number][0]
        end = next((i for i in range(start + 1, function_end) if re.match(r'\s*CASE\s+\d+\b', lines[i])), function_end)
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        for index, dialogue in zip(slots, texts):
            lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
