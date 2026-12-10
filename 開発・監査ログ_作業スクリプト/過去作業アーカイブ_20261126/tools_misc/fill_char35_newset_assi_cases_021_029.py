from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_021_029_20261114'
TEXTS = {
    21: [
        'ちょっと、後ろから急に動かないで！　あたしも合わせるから、声をかけなさいよ',
        'あ、あんた……後ろだと顔が見えないじゃない。手を握ってなさいよ',
        'もう、激しくしすぎ！　あたしのことも考えて、少しは加減しなさい',
        '後ろから来るなら、あたしの動きに合わせなさい。勝手に急がないの',
        'ふふん、背中にぴったりくっついて。……何よ、ちゃんと支えなさいよ',
        'その角度なら悪くないわ。次はあたしが合図するまで待ちなさい',
    ],
    22: [
        'あっ……そこはまだ慣れてないんだから、急がないで。ちゃんと声を聞きなさいよ',
        '痛くないかって？　まだ分からないわ。勝手に進めず、あたしの顔を見てなさい',
        'ひゃっ……っ、もう少し優しくして。あたしがいいって言うまで待ちなさい',
        'そっと進めなさい。慣れてきたと思って、雑にしていいわけじゃないのよ',
        'あたしの様子を見なさい。力が入りすぎてたら止まって、息を整えさせて',
        'ふふん、その調子。……何よ、あたしの合図を待ちなさいって言ってるでしょ',
    ],
    23: [
        'え、あたしがするの？　……分かったわよ。変な顔しないで、ちゃんと支えなさい',
        'あんたのこと考えてるから、こうしてるのよ。……それ以上は見つめないで！',
        '無理してない？　あたしは平気だから、あんたこそちゃんと声を出しなさい',
        'あたしに任せなさい、%LOCALS%。ほら、黙って受け止めるのよ',
        'ふふん、あたしのほうが上手でしょ？　ちゃんとついてきなさい',
        '余裕そうな顔もここまでよ。あたしが最後まで面倒見てあげるわ',
    ],
    24: [
        '顔、近すぎるってば！　でも目をそらさないでよ',
        'あんたの顔、そんな間近で見たら恥ずかしいでしょ',
        'もう、あたしがどんな顔してるかは見ないで……でも離れないで',
        '目をそらしたらだめ。あたしがちゃんと見ててあげる',
        'ふふん、対面だとごまかせないわね。あたしの反応、よく覚えておきなさい',
        'そのまま動いて。あたしの顔を見ながら、息を合わせなさい',
    ],
    25: [
        'あんた、後ろから抱きしめたまま動くなんて……。心臓に悪いでしょ',
        '顔が見えないと、余計に緊張するわ。手、離さないで',
        'ちょっと背中にくっつきすぎ！　……そのままでいいけど、乱暴にしないでよ',
        '背中から支えなさい。あたしが姿勢を決めるから、ついてきなさい',
        '手を回すなら、ちゃんと優しくしなさい。こんなときに力任せはだめよ',
        'そのまま息を合わせて。……ふふん、だいぶ上手になってきたじゃない',
    ],
    26: [
        'あっ……そこは急にだめ！　あたしが慣れるまで、ゆっくりしなさい',
        '痛くないかって？　まだ分からないから、勝手に進めないでよ',
        'ひゃっ……っ、もう少し優しくして。あたしがいいって言うまで待ちなさい',
        'そっと進めなさい。慣れてきたからって、雑にしていいわけじゃないのよ',
        'あたしの様子を見なさい。力が入りすぎてたら止まって、息を整えさせて',
        'ふふん、その調子。……何よ、あたしの合図を待ちなさいって言ってるでしょ',
    ],
    27: [
        '後ろからでも、そこは急にだめ！　もう、ちゃんと声をかけなさい',
        'あっ……そんなに強くしたら、あたしがびっくりするでしょ',
        '痛くないか聞くくらいしなさいよ。……大丈夫だから、ゆっくり続けて',
        '後ろからなら余計に丁寧に。あたしの反応を見られない分、ちゃんと気を配りなさい',
        'ふふん、あたしの腰の動きに合わせて。ついてこられるでしょ？',
        'もう少し強くてもいいわ。……あんたが調子に乗らない範囲でね',
    ],
    28: [
        '顔が近いからって、無理に見つめないで！　あたしだって恥ずかしいのよ',
        '目、見ないでって言ってるでしょ……。でも手は離さないで',
        'ちょっと、痛いってば！　笑わないで、落ち着いてやりなさい',
        '目をそらさないで。痛くないか、ちゃんとあたしの顔を見て確かめなさい',
        'ふふん、表情に出てる？　なら、あたしが平気な範囲を教えてあげるわ',
        'あんたが安心させてくれるなら、あたしだって頑張れるの。だから雑にしないでよ',
    ],
    29: [
        '背中にぴったりくっついて……でも、後ろはゆっくりって言ったでしょ',
        'あんたの手を離さないでね。びっくりしたら、すぐ止まってよ',
        'もう少し丁寧にしなさい。あたしも、ちゃんと感じられるようにするから',
        '背中を支えなさい。あたしが合図したら、そのまま少しずつ動かして',
        'うん、その調子よ。急ぐのは禁止、あたしの腰に合わせなさい',
        'ふふん、こんな体勢でも余裕？　なら、最後まであたしを満足させなさい',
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
