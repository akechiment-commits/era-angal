from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_370_393_20261114'
TEXTS = {
    370: [
        'ひゃっ、急に抱きつかないでよ！　……でも、手はそのままでいいわ',
        'あんた、近すぎない？　……あったかいから、少しだけ許してあげる',
        'ぎゅっとすると息ができないわよ。ちゃんと力を抜きなさい',
        'ふふん、あたしの方から抱きしめてあげる。離れたくないなら素直に言いなさい',
        '腕を回すなら、ちゃんとあたしを支えてよ。中途半端はだめだからね',
        'もう少しこのままでいなさい。……べ、別に甘えたいわけじゃないけど',
    ],
    371: [
        '何これ……オムツ？　あんた、冗談じゃないわよ！',
        'こんなの履かせるなんて……っ。あたしの話を聞きなさい！',
        '恥ずかしいってば！　せめて見ないでよ、あんたのせいだからね',
        'ふふん、履かせるなら丁寧にしなさい。あたしをからかうのは禁止よ',
        'ほんとにあたしにこれを履かせるの？　……もう、後で文句を言わせてもらうからね',
        '見てていいけど、笑うのは許さないわ。ちゃんと責任持ちなさいよ',
    ],
    372: [
        'ひゃっ！　お尻はそんなに強く触らないでよ！',
        'あんた、急に手を伸ばさないの。先に声をかけなさい',
        'もう、そこはちょっとくすぐったい……。笑わないでよね',
        'ふふん、触るならあたしの反応を見なさいよ。適当に撫でないの',
        'もう少し強くても平気よ。……何よ、あたしが言ったんだから続けなさい',
        'あんた、手つき上手ね。……でも調子に乗るのは禁止よ',
    ],
    381: [
        'あたしがするの？　……分かった。でも%LOCALS%、嫌だったらすぐ言いなさいよ',
        '服のままなんて、ちょっと恥ずかしいわね……。あんた、無理はしないから',
        'もう、あたしも緊張してるんだから。ちゃんとこっちを見なさいよ',
        'ふふん、今日はあたしが主導よ。%LOCALS%、あたしの動きに合わせなさい',
        '服を乱さないように、あたしが加減するわ。余計なことしないのよ',
        '嫌なら言いなさい。……そうでないなら、あたしのペースに最後までついてきなさい',
    ],
    390: [
        'うるさくて落ち着かないわね……。でも、%LOCALS%が楽しそうならいいわ',
        'あんた、どのゲームにするの？　迷ってるなら、先にあたしが決めるわよ',
        '景品はあたしが取ってあげる。ちゃんと応援しなさいよ',
        'ふふん、勝負する？　あたしに負けても泣かないことね',
        '始める前にルールを見なさい。知らないまま遊ぶのは禁止よ',
        'あたしが勝ったんだから、次はあんたの番。逃げないで挑戦しなさい',
    ],
    392: [
        'ちょっと、破かないでよ！　気に入ってる服なんだから！',
        'やだ、そんなに引っ張ったら戻せなくなるじゃない。落ち着きなさいよ！',
        'あんた、何してるのよ！　……破いたら弁償だからね！',
        'ふふん、その服を破くの？　あとでちゃんと直すって約束しなさいよ',
        'そんなに乱暴にしないの！　あたしが残してほしいところもあるんだから',
        'もう、ほんとに破いちゃったじゃない……。あとであたしの言うことを聞きなさいよ',
    ],
    393: [
        'ちょっと、そんなに見つめないでよ……。あたしも見返しちゃうじゃない',
        'あんた、何か言いなさいよ！　黙って見られると困るでしょ',
        'そんな近くにいるなら、目をそらさないで。……今のは冗談よ！',
        'ふふん、先に目をそらした方が負けね。あたしは負けないわよ',
        'あんたの顔を見てると、何か言いたくなるわ。……何よ、照れてるの？',
        '何分でも見ててあげる。あたしの話を聞くまで、目をそらすのは禁止よ',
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
    function_start = next(i for i, line in enumerate(lines) if line.startswith('@KOJO_ASSI_COM_K35'))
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
