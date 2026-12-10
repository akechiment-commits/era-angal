from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_124_190_20261114'
TEXTS = {
    124: [
        'ん……目を閉じて。あんたの顔を見てると、緊張しちゃうじゃない',
        'キスしながらなんて……もう、あたしのペースを崩さないでよ',
        '一緒に息して……そう、焦らずにね',
        'ふふん、キスするならもっとちゃんと目を見なさいよ',
        'あたしからも、ちゃんと返してあげる。よそ見は許さないから',
        'キスをやめないで。……あんたが始めたんだから、責任持ちなさい',
    ],
    160: [
        'あ、あんたと顔を合わせてするなんて……。もう、じっと見ないでよ！',
        'ちょっと、タイミングを合わせなさいよ。あたし一人で慌てるでしょ',
        'んっ……っ、急に近づかないで！　……でも、離れるのもだめ',
        'ふふん、ちゃんと息を合わせなさい。あたしも合わせてあげるから',
        'あたしの反応を見なさいよ。勝手に進めるのは禁止！',
        'もう少しゆっくり。……うん、そう。あたしの方を見てなさい',
    ],
    181: [
        'コンドームね……。使うならちゃんと付けて。途中で外すのは禁止よ',
        'あんた、忘れないでよ。あたしの体に関わることなんだから',
        'ふふん、準備はいい？　そのまま正しく使いなさいよ',
        'いい判断ね。避妊はちゃんとしなさい、あたしに心配させないこと',
        '装着したら確認しなさい。雑に済ませるのは許さないわよ',
        'あたしのことを考えてくれたのね。……何よ、感謝くらいしてるわ',
    ],
    182: [
        'えっ、転校生のものを……！？　ちょっと待って、何をさせるつもりよ！',
        '転校生、そんなの飲めって……。何なのか、ちゃんと説明しなさいよ！',
        'もう、口に入れるなら先に言って！　あたし、心の準備が……っ',
        '転校生のものなのね。……分かったわ、でも変な顔して笑わないでよ',
        'ふふん、あんたが飲ませたいなら、ちゃんと最後まで責任持ちなさい',
        'あたしが飲むんだから、勝手に見下ろしてないで目を合わせなさいよ',
    ],
    183: [
        '%LOCALS%のものを飲むなんて……。もう、あたしの顔を見ないでよ！',
        '助手のものだって、先に言いなさいよ！　……飲むなら、ちゃんと説明して',
        'あっ……口の中に残るじゃない。あんた、笑わないでよ！',
        '%LOCALS%のものなのね。……ふふん、そんなに驚かなくていいわよ',
        '飲んでほしいなら、ちゃんとお願いしなさい。勝手に決めるんじゃないわ',
        'あたしの反応を見てるの？　……もう、変な期待しないの！',
    ],
    186: [
        '排卵誘発剤って……。本当に必要なの？　あんた、先に説明しなさいよ',
        'もう、あたしの体に関わる薬を勝手に使わないで。相談してからにしなさい',
        '飲んだわ。けど、体調がおかしくなったらすぐ止めて、ちゃんと相談するのよ',
        'あたしに飲ませるのね。……理由をちゃんと話しなさい、適当に済ませないでよ',
        'ふふん、薬に頼る前にあたしの気持ちも聞きなさい。順番があるでしょ',
        '分かったわ。でも少しでも具合が悪くなったら、すぐに言いなさいよ',
    ],
    187: [
        '緊急避妊薬？　……分かったわ。何のためか、ちゃんと説明しなさいよ',
        '念のためなのね。あんた、あたしの体のことを軽く考えるんじゃないわよ',
        '飲んでおくわ。でも、こういう時は次から早めに相談しなさい',
        'あたしのことを考えてくれたの？　……ならいいわ。説明は最後まで聞かせなさい',
        'ふふん、ちゃんと責任を持つのね。次もあたしに黙って決めたら怒るわよ',
        '薬は飲んだわ。今日は無理しないで、あたしの様子を気にかけなさいよ',
    ],
    188: [
        '互いにって……。あたし、どうしたらいいの？　もう、急かさないでよ',
        '%LOCALS%、あたしの動きを見て合わせなさい。勝手に進めないでね',
        'ひゃっ……っ、そんなに近くで見ないで！　あたしだって恥ずかしいのよ',
        'ふふん、%LOCALS%、あたしの合図に合わせなさい。自分だけ先に動かないの',
        'もっと落ち着いて。あたしも合わせるんだから、焦らなくていいわ',
        '今のはよかったわ。次もあたしの様子を見ながら続けなさいよ',
    ],
    189: [
        'あんたと向かい合ってなんて……。もう、顔が近くて落ち着かないじゃない',
        'ちょっと、同時に動いたらびっくりするでしょ！　合図を決めなさいよ',
        'んっ……っ、あたしの顔を見ないで！　……やっぱり、少しだけ見てて',
        'ふふん、%LOCALS%、息を合わせなさい。あたしが先に動くからね',
        'あたしばかり見てないで、ちゃんと相手の様子も確かめなさいよ',
        'その調子。……何よ、上手くできたからって、そんな顔しないの',
    ],
    190: [
        'そんなに優しくされたら、どうしていいか分からないじゃない……',
        'あんた、急がなくていいわ。今日はあたしのことを気遣いなさいよ',
        'もう、甘やかしすぎ！　……でも、今はそのままでいて',
        'ふふん、優しくするって決めたなら最後まで続けなさいよ',
        'あたしが安心するように、ゆっくり声をかけなさい。……そう、それでいいわ',
        '今日は任せてあげる。あんたも、あたしが疲れたらちゃんと止まりなさい',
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
