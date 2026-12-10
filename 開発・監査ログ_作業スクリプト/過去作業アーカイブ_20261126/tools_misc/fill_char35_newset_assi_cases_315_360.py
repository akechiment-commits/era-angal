from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_315_360_20261114'
TEXTS = {
    315: [
        'あんた、歩くの早いわよ。あたしに合わせなさい',
        'そっちに行くの？　ちゃんと道を見て歩きなさいよ',
        '散歩なら、もう少しゆっくり話しながら歩きたいわ',
        'ふふん、いい道を選んだじゃない。あたしを案内しなさいよ',
        '急がなくていいわ。今日は時間があるんだから、のんびり歩きましょ',
        'もう戻る時間ね。あんた、最後までちゃんと付き合いなさいよ',
    ],
    316: [
        'ちょっと、引っ張らないでよ！　髪が絡まっちゃうじゃない',
        'あんた、手つきがぎこちないわね。もっと優しく梳かしなさいよ',
        '髪に触るなら先に言いなさい……。もう、心の準備がいるでしょ',
        'ふふん、なかなか上手じゃない。毛先から丁寧に梳かしなさい',
        'そこは絡まりやすいの。焦らず、あたしの言うとおりにしなさいよ',
        'もういいわ。……って、あと少しなら続けてもいいけど',
    ],
    318: [
        'もう、子ども扱いしないでよ。……でも、手はあったかいわね',
        '髪が乱れるじゃない。……その、撫で方は嫌いじゃないわ',
        'あたし、そんなに落ち込んで見える？　大丈夫だから、少しだけ手を置いてなさい',
        'ふふん、撫でたくなるくらいかわいい？　なら、ちゃんと褒めなさいよ',
        'あたしの頭を撫でるなら優しくね。乱暴なのは禁止よ',
        'ふふ、もう少し続けて。……何よ、あんたのためじゃないわ',
    ],
    320: [
        'あんた、何にするの？　迷ってるなら早く決めなさいよ',
        'ちゃんと食べなさい。午後まで何も食べないつもりじゃないでしょうね',
        '同じ席に座るなら、あたしの話も聞きなさいよ',
        'ふふん、あたしが選んだのにしたの？　感想を聞かせなさい',
        'ここ、思ったより落ち着くわね。ゆっくり食べてから戻りましょ',
        '食べ終わった？　なら、片づけてから行くわよ。置きっぱなしは禁止！',
    ],
    321: [
        '出かけるなら、行き先くらい先に決めなさいよ',
        'あんた、ついてきてる？　ぼんやりしてたら置いていくわよ',
        'この店も寄るの？　……いいわ、少しだけ付き合ってあげる',
        'ふふん、今日はあたしが案内してあげる。はぐれないようについてきなさい',
        '楽しいのはいいけど、時間も見なさいよ。遅くなったら帰るからね',
        'もう十分遊んだわね。帰り道もあたしの隣を歩きなさいよ',
    ],
    323: [
        'デートだからって、そんなに緊張しないの。あたしまで調子が狂うでしょ',
        '次はどこに行くの？　あんたが決めたなら、ちゃんと案内しなさいよ',
        'もう、あたしばかり見ないで。……でも、今日は隣にいてあげるわ',
        'ふふん、今日はあたしが楽しませてあげる。ちゃんとついてきなさいよ',
        'その店、よさそうね。あんた、見る目があるじゃない',
        '今日は楽しかったわ。……帰るまでがデートなんだから、最後まで送っていきなさい',
    ],
    340: [
        'えっ……今のキス？　ちょっと、急にするなんてずるいわよ！',
        '唇が触れただけなのに、こんなにどきどきするなんて……。笑わないでよ',
        'もう一回？　……だめとは言ってないけど、先に聞きなさい',
        'ふふん、軽いキスくらいで照れてるの？　あんた、かわいいわね',
        '今のはあいさつ？　なら、次はあたしからしてあげるわ',
        'もう、あたしを見てなさいよ。キスしたあとに目をそらすのは禁止！',
    ],
    341: [
        'ん……優しいキスね。もう、あたしまで気が緩んじゃうじゃない',
        'ちょっと、長いってば……。……でも、まだ離れなくていいわ',
        'あんたのこと、前より近くに感じる……。な、何よ、今のは忘れて！',
        'ふふん、優しくするのも悪くないわね。あたしのペースに合わせなさいよ',
        'そのままゆっくりね。急いだら、せっかくの気分が台無しでしょ',
        'もう少しだけ続けなさい。……何よ、あたしがいいって言ったんだから！',
    ],
    342: [
        'んっ……深すぎるわよ。ちょっと、あたしの息に合わせなさい！',
        '舌を絡めるなんて……っ。もう、急にそんなに熱くしないでよ',
        'あたし、こんなに夢中になるなんて……。あんたのせいだからね',
        'ふふん、そんなに激しくしたいの？　あたしがいいって言うまで焦らしなさいよ',
        'もっと近くに来なさい。……でも、あたしのペースを乱すのは禁止よ',
        'ん……もう離れないで。あたしが満足するまで、ちゃんと続けなさい',
    ],
    360: [
        '服の上からでも分かるくらい強いわよ！　あんた、少しは手加減しなさい',
        'ちょっと、胸ばかり見ないの。触るなら優しくしなさいよ',
        '人が来たらどうするのよ……。もう、あたしまで落ち着かないじゃない',
        'ふふん、服の上からでもあたしの反応は分かるでしょ？　ちゃんと加減しなさい',
        'そこはいいけど、焦らしすぎよ。……何よ、あたしがそう言ったんだから続けなさい',
        '見られたら困るから静かにね。あたしの顔を見ながら、ゆっくり触りなさいよ',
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
