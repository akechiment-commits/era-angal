from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_040_052_20261114'
TEXTS = {
    40: [
        'ひゃっ！　お尻を叩くなら先に言いなさいよ！　びっくりしたでしょ',
        '痛っ……っ。あんた、力加減を考えなさい。あたしは太鼓じゃないの',
        'もう一回叩いたら怒るわよ……って、ちょっとだけならいいなんて言ってない！',
        'ふふん、叩くならちゃんと加減しなさい。あたしの合図を聞くのよ',
        'そのくらいじゃ平気よ。……でも調子に乗って続けたら怒るわ',
        '今のはよかったわ。次はあたしが止めるまで待ちなさい',
    ],
    41: [
        'ひゃっ！　いきなり鞭なんて、何考えてんのよ！',
        'ちょっと、痛いってば！　あたしの顔を見ながらちゃんと手加減しなさい',
        'もうやめて……って、冗談よ。続けるなら、あたしが合図するまで待ちなさい',
        'ふふん、あたしの様子を見ながら打ちなさいよ。乱暴なのは嫌だからね',
        '強気な顔してるけど、あんたの手も少し震えてるじゃない。落ち着きなさい',
        'そのくらいなら平気。ちゃんと間を置いて、あたしを焦らしなさい',
    ],
    42: [
        '針なんて……ちょ、ちょっと待って！　ほんとに刺すの？',
        '痛いのは嫌よ！　あたしがいいって言うまで近づけないで！',
        'ひゃっ……。刺すなら小さく、すぐやめなさい。無理はだめだからね',
        'あたしが平気なところだけにしなさい。勝手に刺したら許さないわよ',
        'ふふん、怖がってないわ。……でも一本ずつ、あたしの反応を確かめなさい',
        'そこならいいわ。痛みを見てるから、少しでも動いたら止めるのよ',
    ],
    43: [
        '何も見えなくなるなんて聞いてないわよ！　ちゃんとここにいるって言いなさい！',
        'あんた、どこにいるの？　……声で返事しなさい。黙ってたら怒るわよ',
        '目隠しを外しなさい！　……って、ちょっとだけならいいけど、驚かせないでよ',
        '視界がなくても、あんたのことは分かるわ。勝手に近づかないで、声をかけなさい',
        'そのままなら、あたしに触れる前にひとこと言いなさい。……当たり前でしょ',
        'ふふん、まだ何もしてないのに動揺してるじゃない。あたしを驚かせないこと、約束よ',
    ],
    44: [
        '縄で縛るなんて……。きつくしないでよ、あたしが苦しくなったらすぐ外しなさい',
        '動けないじゃない！　あんた、ちゃんと目の前にいなさいよ！',
        '手を動かせないの、落ち着かないわ。……外すときは先に言いなさい',
        '縛るなら、手首が痛くならないようにしなさい。あたしが合図したら、すぐほどくのよ',
        'ふふん、あたしを捕まえたつもり？　ちゃんと見てなさい。目を離したら怒るわよ',
        'そのくらいなら大丈夫。……でも、あたしがやめてと言ったらすぐやめること',
    ],
    45: [
        'んーっ！　むぅっ、むーっ！',
        'んむっ！　んー、んーっ！',
        'むーっ！　んっ、んむーっ！',
        'んっ、むぅ……っ！　んーっ！',
        'ふんっ、んむーっ！　んーっ！',
        'んむっ、んふふーっ！　……むーっ！',
    ],
    46: [
        '何これ……っ、あんた、どこまで入れたの？　もう少し優しくしなさいよ',
        'ひゃっ……お腹の中が変な感じ！　止めるならちゃんと言いなさい',
        'こんなものを入れて大丈夫なの？　あたしが外してって言ったら、すぐ外しなさいよ',
        'ふふん、あたしが平気って言うまでは無理に動かさないでよ',
        'そんなに奥まで入れなくていいわ。あたしの様子を見て加減しなさい',
        'そのままなら、ちゃんと支えてなさいよ。あたしの合図があったらすぐ外すの',
    ],
    50: [
        '冷たいっ！　あんた、塗る前に少し温めなさいよ！',
        'ぬるぬるして落ち着かない……っ。もう、手を動かすならゆっくりにしなさい',
        'あたしの体にそんなに塗り広げて……。もう少し丁寧にしなさいよ',
        'ふふん、滑りがよくなったでしょ？　あたしが動きやすいように丁寧に塗りなさい',
        '冷たいのは最初だけね……。あんた、場所を間違えないようにしなさいよ',
        'そのくらいでいいわ。あとはあたしのペースに合わせなさい',
    ],
    51: [
        '何か飲ませた？　あんた、いったい何を入れたのよ！',
        '体が熱い……。もう、薬なんか勝手に使うんじゃないわよ！',
        'これ、媚薬？　そんなの聞いてない！　……あたしが言うまで近づかないで',
        'あんた、何か飲ませたでしょ。……もう、あとでちゃんと説明しなさいよ',
        '体が熱くて落ち着かない……。だからって、勝手に調子に乗るんじゃないわよ',
        'こんなものに頼らなくても、あたしはあんたの相手くらいできるわよ',
    ],
    52: [
        'これ、何を飲ませたの？　急にお腹が……っ。説明しなさいよ！',
        'トイレに行きたくなってきたじゃない！　あんた、ほんとに何したのよ！',
        'こんな薬、勝手に使うなんて許さないわ。まず水を持ってきなさい！',
        'あんた、何か飲ませたでしょ？　……もう、あとでちゃんと話を聞くからね',
        '落ち着かないじゃない。あたしを焦らすために使ったなら、あとで仕返しするわよ',
        '気分が悪くなる前に止めなさい。あたしの体調をちゃんと確認するのよ',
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
