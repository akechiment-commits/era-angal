from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_066_079_20261114'
TEXTS = {
    66: [
        '二人同時なんて、あたし一人でどうしろっていうのよ！　順番くらい決めなさい',
        'ちょっと、転校生も%LOCALS%も、あたしの話を聞きなさい。急がせないでよ',
        'もう、交互にしてって言ったでしょ！　同時は心の準備ができないの！',
        '二人とも順番を守りなさい。あたしが合図したら次に進むのよ',
        'ふふん、あたし一人に任せるなんて贅沢ね。ちゃんと感謝しなさいよ',
        '焦らないの。転校生も%LOCALS%も、あたしのペースに合わせなさい',
    ],
    67: [
        '足でされるなんて……っ。あんた、見ないでよ！',
        'もう、そんなに力を入れたら痛いじゃない。優しくしなさい',
        'ひゃっ……っ、急に動かないで。心臓に悪いでしょ！',
        'ふふん、足使いが上手ね。あたしの反応を見ながら続けなさい',
        'そこ、強くしすぎ。あたしに合わせて、力を抜きなさいよ',
        'もう少し焦らしなさい。すぐに終わったらつまらないでしょ',
    ],
    68: [
        '二人で一緒にするなんて……っ。転校生、あたしの話を聞きなさいよ',
        'ちょっと、%LOCALS%とタイミングを合わせるのが難しいじゃない！',
        'あたし一人に任せないで、二人ともちゃんと加減しなさい！',
        'ふふん、転校生も%LOCALS%も、あたしの合図を聞いて動きなさい',
        '順番を乱さないの。あたしが言ったとおりに、落ち着いて合わせなさいよ',
        '二人とも頑張ってるじゃない。……何よ、あたしの方を見てなさい！',
    ],
    69: [
        'あんたと%LOCALS%に見られながらなんて……。もう、顔が熱くなるじゃない',
        'ちょっと、順番を合わせなさいよ。あたし一人で慌てるでしょ',
        'んっ……っ、急に近づかないで！　……でも、離れるのもだめ',
        'ふふん、ちゃんと息を合わせなさい。あたしも合わせてあげるから',
        '二人ともあたしの反応を見なさいよ。勝手に進めるのは禁止！',
        'もっとゆっくり。……うん、そう。あたしの方を見てなさい',
    ],
    71: [
        'ちょっと、そんなに見ないでよ！　あたしだって恥ずかしいんだから',
        'そんなに広げないの！　……っ、もう、あんたのせいで顔が熱いわ',
        '見せるだけって言ったでしょ。勝手に触ったらだめよ！',
        'ふふん、あたしのこと見たいんでしょ？　なら、ちゃんと感想を言いなさい',
        '勝手に触るのは禁止。あたしが許すまで、見てるだけよ',
        'その目、正直ね。……でも、あたしが恥ずかしいってことも分かっておきなさいよ',
    ],
    73: [
        '制服なんて……。もう、そんなにじっと見ないでよ！',
        'ちょっと、ネクタイを引っ張らないで。しわになるでしょ！',
        'あたし、こんな格好で何するかなんて……。もう、先に説明しなさいよ',
        'ふふん、制服姿のあたし、どう？　ちゃんと似合うって言いなさいよ',
        '勝手に着崩さないの。あたしが決めるんだから、そこは触らないで',
        'その目、照れてるの？　あたしを見てるなら、感想くらい言いなさい',
    ],
    75: [
        'そんな言い方しないでよ！　あたしだって傷つくんだから……',
        'ちょっと、そこまで言わなくていいでしょ。もう、ちゃんと謝りなさい',
        'ば、ばか……！　あんたに言われると、余計に気にしちゃうじゃない',
        'ふふん、もっと言いたいことがあるなら言いなさい。あたしは逃げないわ',
        '何よ、あたしを言い負かしたつもり？　最後まで言い切ってみなさいよ',
        'そんな言葉であたしが黙ると思った？　まだまだね。次はあたしの番よ',
    ],
    76: [
        'な、何これ……。相手とつながったままなんて、落ち着かないじゃない',
        'ちょっと、動きがずれてる！　ゆっくり合わせなさいよ',
        '誰が相手でも、いきなり揺らしたらだめ！　あたしの様子を見て',
        'ふふん、相手と息を合わせなさい。あたしが合図を出すわ',
        '引っ張りすぎないの。つながったままなんだから、もう少し慎重にしなさい',
        'そのまま、ゆっくり動いて。……あたしも合わせるから、焦らないで',
    ],
    78: [
        '母乳を飲むなんて……。あんた、そんなに見ないでよ！',
        'ちょっと、吸いすぎよ！　あたしの胸が痛くなっちゃうでしょ',
        'もう、飲むなら優しくしなさい。急に離されるとくすぐったいんだから',
        'ふふん、もっと欲しいの？　なら、あたしのペースに合わせなさいよ',
        'ちゃんと飲みなさい。あたしが出してあげてるんだから、残すのは禁止よ',
        '強く吸いすぎないでね。痛くなったら、すぐに止めるのよ',
    ],
    79: [
        'ちょ、ちょっと！　そんなに強く搾らないで。あたし、初めてなんだから',
        '母乳ってこんなに出るの？　もう、見るのはやめなさいよ！',
        'あんた、ちゃんと優しくしなさい。痛いのは嫌だからね',
        'ふふん、上手に搾りなさい。あたしの胸を痛めたら許さないわよ',
        'もう少ししっかりやって。……でも、力を入れすぎるのは禁止',
        'ちゃんと最後までやってよね。あたしがいいって言うまで、手を止めないの',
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
