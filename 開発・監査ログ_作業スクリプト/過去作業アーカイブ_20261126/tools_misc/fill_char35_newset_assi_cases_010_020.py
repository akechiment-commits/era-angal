from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_010_020_20261114'
TEXTS = {
    10: [
        'な、何この振動……っ。あんた、勝手に強くしないで！',
        'びくってなるじゃない。先に教えなさいよ、心の準備がいるでしょ',
        'んんっ……もうっ、止めるならちゃんと声をかけなさいよ',
        'ふふん、強さの調節くらいできるでしょ。あたしに合わせなさい',
        'そこはいいけど、急ぎすぎよ。ひとつずつ確かめなさい',
        'あんたの選び方、悪くないわ。……何よ、褒めたんだから集中しなさい',
    ],
    11: [
        'ちょっと、そんなに震わせないで！　あたしまで落ち着かなくなるじゃない',
        'あっ……強すぎるってば！　ちゃんとあたしの顔を見て加減しなさいよ',
        'も、もう少しゆっくり……。あんた、急に張り切りすぎなのよ！',
        'いいわ、そのまま続けなさい。強さはあたしが言うから、勝手に変えないの',
        'そこ、ちゃんと反応が出てるでしょ？　焦らさないで、この調子でやりなさい',
        'ふふん、慣れてきたじゃない。あたしの様子を見て、次を決めなさいよ',
    ],
    13: [
        'えっ、そこに当てるの？　ちょ、ちょっと待ちなさいよ！',
        'ひゃっ……後ろは急にだめ！　あたしが大丈夫って言うまで待ちなさい',
        'もう、そんなにびっくりさせないで。使うなら、先に説明しなさいよ',
        '後ろを狙うなんて大胆ね。ふふん、あたしがいいって言うまで慎重にしなさい',
        'その刺激、悪くないわ。けど、加減はあたしの言うとおりにするのよ',
        'もう少しだけ続けて。……何よ、あたしが許したんだから、堂々としなさい',
    ],
    14: [
        'んっ……な、何これ。そこだけこんなに響くなんて聞いてないわ！',
        'あんた、急に押し当てないでよ。少しずつ慣らしなさいってば',
        'ひゃうっ……っ。もう、そんなに見ないで！　あたしだって驚いてるの',
        'ふふん、細かい刺激を選ぶのね。あたしの反応を見ながら動かしなさい',
        'そこはいいわ。強くしすぎずに、同じ調子で続けなさいよ',
        'ちゃんと分かってきたじゃない。次はあたしが合図するまで待ちなさい',
    ],
    15: [
        'きゃっ、胸の先は敏感なんだから、いきなり触らないでよ！',
        'ちょっと、そんなに強く引っ張らないの。優しくしなさいってば',
        'あっ……今の、びっくりしたじゃない！　前もって言いなさいよ',
        'ふふん、そこを使うのね。急がず、あたしの様子を見て続けなさい',
        'もう少しだけ力を抜いて……そう。今の加減を忘れないのよ',
        'なかなか上手じゃない。あたしが止めるまで、そのまま続けなさい',
    ],
    16: [
        'わっ、吸いつく力が強すぎるわよ！　あんた、少し弱めなさい！',
        '胸が引っぱられてるみたい……っ。もう、そんなに夢中にならないでよ',
        'んっ……急に力を変えないの。あたしがびっくりするでしょ！',
        'ふふん、しっかり吸い上げるのね。強さはそのままで、丁寧にしなさい',
        'そこ、ちゃんと加減を調整しなさいよ。あたしの顔を見れば分かるでしょ',
        '悪くないわ。最後まで集中して、途中で手を抜かないのよ',
    ],
    17: [
        'な、何よその道具……。ちょっと、あたしの様子を見ながら使いなさい！',
        'あっ……急に動かさないで。慣れるまで少し待ちなさいよ',
        'もう、あんたが使ってるのを見てるだけで恥ずかしいじゃない！',
        'ふふん、その動かし方なら悪くないわ。あたしの反応をちゃんと見てなさい',
        'もっとゆっくり動かしなさい。焦っても、あたしは喜ばないわよ',
        'そう、その調子。……何よ、道具に負けてると思ってないわよね？',
    ],
    18: [
        'ちょっと、お湯をかけすぎよ！　熱いってば、温度を確かめなさい',
        'あんた、そんなに近くに来ないで……っ。水が跳ねるでしょ！',
        'もう、髪まで濡れちゃったじゃない。タオルを取ってきなさいよ',
        'ふふん、熱さはちょうどいいわ。あんたもちゃんと浴びて、風邪をひかないようにしなさい',
        '水音が大きいわね……。誰か来たら困るから、もう少し静かにしなさいよ',
        'せっかく一緒なんだから、ぼんやりしてないで手伝いなさい。そこ、泡が残ってるわよ',
    ],
    19: [
        'ちょっと待って、まだ慣れてないの！　ゆっくり入れなさいよ……っ',
        'な、何個も使うつもり？　あんた、あたしの顔を見て加減しなさい！',
        'ひゃっ……っ。もう、いきなり奥まで動かさないでよ！',
        'ふふん、数を増やすのね。あたしの合図を聞き逃したらだめよ',
        'そのくらいなら平気。急がずに、一本ずつ丁寧に扱いなさい',
        'いいわ、もう少し続けて。あたしの反応を見て、最後まで加減しなさいよ',
    ],
    20: [
        'あっ……そんなに近くで見つめないで。あたしまで緊張しちゃうでしょ',
        'ちょっと、急に動かないの！　あたしの目を見て、ゆっくり合わせなさいよ',
        'もう……声が出ちゃうじゃない。あんた、優しくしなさいってば',
        'ふふん、目をそらすなって言ってるでしょ。あたしがいいって言うまで、焦らないの',
        'その調子よ。あたしの顔を見て、動きを合わせなさい',
        'あんた、もっと自信を持ちなさい。あたしがちゃんと受け止めてあげるわ',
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
