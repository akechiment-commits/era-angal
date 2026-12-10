from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_314_361_367_20261114'
TEXTS = {
    314: [
        'こたつってあったかいわね……。あんた、足を伸ばしすぎないでよ',
        'もう、うとうとしてるじゃない。寝るなら布団に行きなさいよ',
        'みかん、まだある？　……あるなら取って。あたしはここから動かないわ',
        'ふふん、今日はこたつでゆっくりするの。あんたも慌てず座りなさいよ',
        '足が冷えてるじゃない。ちゃんと奥まで入れなさい、風邪ひくわよ',
        '眠くなる前に片づけましょ。……何よ、あと五分だけならいいわ',
    ],
    361: [
        '服の上からでも、そんなに触られたら落ち着かないじゃない！',
        'あんた、どこを触ってるのよ……。そこはゆっくりにしなさい',
        'ちょっと、服を乱さないでよ！　人が来たらどうするの？',
        'ふふん、服越しでもあたしの反応が分かるでしょ。ちゃんと加減しなさいよ',
        'そこは悪くないわ。急がずに、あたしの様子を見ながら触れなさい',
        'あたしがいいって言ったところだけよ。勝手に手を動かさないの',
    ],
    362: [
        '服の中に指を入れるなんて……っ。急にしないでよ！',
        'あっ、ちょっと……。あたしが慣れるまで、ゆっくりにしなさい',
        'もう、服を着たままって余計に恥ずかしいじゃない！',
        'ふふん、布の上からでも感じるわ。焦らさず、あたしの合図を待ちなさい',
        '急に奥まで進めないの。あたしが平気か、ちゃんと確かめなさいよ',
        'その調子なら続けていいわ。……でも、勝手に力を入れないでね',
    ],
    363: [
        '服を着たままなんて……。もう、そんなに急がないでよ！',
        'あんた、服が引っかかってるじゃない。無理に動かないの',
        '誰かに見られたらどうするのよ……。あたしの声を抑えなさいってば',
        'ふふん、服を乱さないようにしなさいよ。あたしが後で整えるんだから',
        'そのまま続けていいわ。でも、あたしが止めたらすぐ止まりなさい',
        '人目が気になるなら、もっと静かにしなさい。あたしに言わせないでよ',
    ],
    364: [
        '服越しでも分かるくらい強いわ……。もう少し加減しなさいよ',
        'あっ……そこ、急に刺激しないで！　あたしがびっくりするでしょ',
        'もう、服の上からそんなに狙わないでよ……。落ち着かないじゃない',
        'ふふん、そこを狙うのね。あたしの反応を見ながら、丁寧に続けなさい',
        'そのくらいなら平気よ。……でも、あたしの合図を聞きなさい',
        '急がないの。服越しでもちゃんと感じるんだから、焦らさずにやりなさいよ',
    ],
    365: [
        '後ろから服越しに……っ。ちょっと、急に動かないで！',
        'あんたの顔が見えないじゃない。声を出して、ちゃんと返事しなさいよ',
        '服がこすれて変な感じ……。もう、あたしの様子を見て動きなさい',
        'ふふん、後ろからなら服を乱さないで。あたしの歩幅に合わせなさいよ',
        'そのまま、ゆっくりでいいわ。あたしが合図するまで急がないの',
        'あんた、加減を覚えたじゃない。……でも、あたしが止めたらすぐ止まりなさい',
    ],
    366: [
        '服を着たまま上に乗るなんて……。ちょっと、支えなさいよ！',
        '動かないでってば！　あたしが合わせるから、じっとしてなさい',
        '服がずれてるじゃない……。もう、ちゃんと直してから続けなさいよ',
        'ふふん、上にいるあたしがペースを決めるわ。勝手に動かないの',
        'そのまま支えなさい。服を乱さずに動くの、案外難しいんだからね',
        'あたしの合図に合わせなさい。……うん、そのくらいならいいわ',
    ],
    367: [
        '服の上からでも震えるじゃない！　あんた、弱くしなさいよ',
        'ひゃっ……っ、そこは急に当てないで！　心臓に悪いでしょ',
        'もう、服越しに響いて落ち着かないわ。あたしの顔を見て加減しなさい',
        'ふふん、服の上からでも反応するのね。焦らさずに、あたしの様子を見なさいよ',
        'その強さなら大丈夫。勝手に変えないで、同じ調子で続けなさい',
        'あたしがいいって言ったら、そこで止めるのよ。……ちゃんと聞いてる？',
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
