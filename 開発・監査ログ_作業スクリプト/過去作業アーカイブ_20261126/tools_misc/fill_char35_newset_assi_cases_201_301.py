from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_201_301_20261114'
TEXTS = {
    201: [
        '指を舐めるなんて……。あんた、そんなに見ないでよ！',
        'ちょっと、指を動かさないの。あたしのペースに合わせなさい',
        'もう、口の中まで見ようとしないで！　……少しだけならいいけど',
        'ふふん、あたしの舐め方が気になるの？　だったら最後まで見てなさいよ',
        'あんたの指、もう少し力を抜きなさい。そう、そこで止めるのよ',
        'これで満足？　……まだなら、ちゃんと言葉にしてお願いしなさい',
    ],
    202: [
        'ちょっと、胸が近いってば……。もう、恥ずかしいじゃない！',
        '%LOCALS%の顔、そんなに見られないわよ。あたしだって緊張してるの',
        'あっ、急に押しつけないで！　ゆっくり合わせなさいよ',
        'ふふん、%LOCALS%とあたし、息を合わせるのよ。勝手にずらさないの',
        'そのまま、もう少し近づいて……。何よ、あたしの言うとおりにしなさい',
        '胸を合わせたまま見つめ合うなんて……。あんた、なかなか大胆ね',
    ],
    203: [
        'あっ、そこはゆっくりよ。痛かったらすぐ言いなさい',
        'クスコなんて初めて……。もう、あんたもあたしも無理しないの',
        'ちょっと、急に開かないで！　あたしが合図するまで待ちなさいよ',
        'ふふん、ゆっくり確かめなさい。あたしが使うときも、されるときも加減は大事よ',
        'あんたの様子を見てるんだから、痛いならすぐ言いなさい',
        'そのくらいなら平気よ。……でも、あたしの合図を聞き逃すんじゃないわよ',
    ],
    204: [
        'あたしがするの？　……分かったわ。無理してないか、ちゃんと声に出しなさいよ',
        '%LOCALS%、痛かったらすぐ言いなさい。あたし、力加減が分からないんだから',
        'もう、そんなに見つめないで。あたしだって、こういうのは緊張するのよ',
        'ふふん、あたしのペースに合わせなさい。嫌ならちゃんと言うのよ',
        'どう？　あたしのほうが上手でしょ。……何よ、返事しなさいよ',
        '少しでも痛かったらすぐ止めるわ。だから、あたしのことを信じなさい',
    ],
    205: [
        'あたしの前でそんなことするの？　……目をそらしたほうがいいのかしら',
        'ちょっと、そんなに堂々と見せないでよ！　あたしまで意識するじゃない',
        'もう、見てていいのか分からないわ……。あんた、どういうつもりなの？',
        'ふふん、隠さなくていいわよ。あたしに見せたいんでしょ？',
        'あたしの反応を見てるの？　……なら、最後までちゃんと続けなさいよ',
        'あんた、ずいぶん大胆じゃない。……でも、目をそらせなくなったわ',
    ],
    255: [
        'ひゃっ……そこ、そんなに強く触らないで！　あたしの体が跳ねちゃうじゃない',
        'あっ、今のところ……。もう、急に力を入れないでよ！',
        'ちょっと待って、まだ慣れてないの。あたしの様子を見なさいよ',
        'ふふん、そこを狙うのね。あたしが動いても、ちゃんと合わせなさい',
        'そのくらいの刺激なら平気よ。焦らさずに、丁寧に続けなさい',
        'あたしの声で分かるでしょ。強くするかどうかは、あたしに聞きなさいよ',
    ],
    256: [
        'あっ……奥まで響くわ。そんなに急に動かないでよ！',
        'ちょっと、そこは痛くなりやすいんだから。あたしの顔を見て加減しなさい',
        'もう少し浅くして……。あんた、あたしの様子をちゃんと見てるの？',
        'ふふん、深くするならゆっくりよ。あたしがいいって言うまで急がないの',
        'その調子。あたしの反応を見て、力を抜いたり入れたりしなさい',
        '続けていいわ。……でも、痛くなったらすぐ止めるからね',
    ],
    257: [
        'ちょ、どこを剃る気？　先に聞きなさいよ！',
        'あんた、刃を当てるときは慎重にしなさい。肌を傷つけたら許さないわよ',
        'そんなに見ないで……。剃るのはいいけど、あたしの体なんだから丁寧にね',
        'ふふん、きれいに整えなさい。少しでも引っかかったら、すぐ止めるのよ',
        'そこは残しておきたいわ。勝手に剃らないで、あたしの希望を聞きなさい',
        'よし、悪くないわ。最後まで肌を傷つけないように、気をつけなさいよ',
    ],
    300: [
        'ここ、さっき説明したでしょ？　もう一度ちゃんと聞きなさいよ',
        'あんた、集中してる？　分からないところは黙ってないで聞きなさい',
        '一緒に勉強するのはいいけど、途中で遊び始めたら許さないからね',
        'ふふん、そこまで進んだの？　あたしも負けてられないわね',
        'この問題、あたしに任せなさい。……ただし、次はあんたが解くのよ',
        '少し休憩したら、あと一問やるわよ。最後まで集中しなさい',
    ],
    301: [
        'それで、今日は何の話？　あんたが話したいなら、ちゃんと聞いてあげるわ',
        'ちょっと、黙ってないで何か言いなさいよ。気まずいでしょ',
        'そんな話もするんだ……。もう、意外と面白いじゃない',
        'ふふん、あたしの話を聞きなさい。途中で口を挟むのは禁止よ',
        '%LOCALS%、それで、あたしにどうしてほしいの？　ちゃんと言葉にしなさいよ',
        'あんたと話すの、思ったより楽しいわね。……何よ、今のは聞かなかったことにして',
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
