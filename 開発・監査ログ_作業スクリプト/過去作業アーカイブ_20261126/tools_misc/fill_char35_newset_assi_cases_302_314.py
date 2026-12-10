from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_assi_cases_302_314_20261114'
TEXTS = {
    302: [
        'えっ、これあたしに？　……ありがとう。もう、そんなに真面目な顔しないでよ',
        'ふふん、ちゃんとあたしの好みを考えたのね。次も期待していいの？',
        'な、何よ。贈り物くらいで喜んだりしないわ……でも、大事にするから',
        'いいもの選んだじゃない。……よく気が利くわね、%LOCALS%',
        'あたしが好きそうなものを覚えてたの？　ふふん、少しは見直したわ',
        'ありがとう。……あんたの気持ちも、ちゃんと受け取っておくわね',
    ],
    303: [
        'ひゃっ、急に触らないでよ！　先にひとこと言いなさい',
        'な、何？　……ちょっと触れただけで驚いてないわよ！',
        'もう、そんなに近いと落ち着かないじゃない。少し離れなさいよ',
        'ふふん、触れるなら丁寧にしなさいよ。あたしが嫌がったらすぐやめるの',
        '肩を貸してあげるわ。……何よ、あたしだってたまには優しいのよ',
        'あんた、甘えたいならそう言いなさい。察してもらおうとしないの',
    ],
    304: [
        'こういう時間も悪くないわね。あんた、焦らずゆっくりしなさいよ',
        '何もしないで過ごすのって、思ったより落ち着くわ。……隣にいてもいいけど',
        'もう少しここで休みましょ。あたしがいいって言うまで立たないの',
        'ふふん、今日はゆっくりするの。あんたも無理して動き回らないこと',
        '静かね……。こういう時くらい、あたしの話をちゃんと聞きなさいよ',
        'ぼんやりしてるなら、あたしの肩にもたれてなさい。特別に許してあげる',
    ],
    305: [
        'そこ、まだ汚れてるわよ。あたしがやり直すから、あんたは道具を片づけなさい',
        '掃除くらい手早く済ませなさいよ。午後の予定に遅れたら困るでしょ',
        'ほら、そっちは任せたわ。手を止めないの、もう少しで終わるんだから',
        'ふふん、あんたにしては手際がいいじゃない。次はあっちをお願い',
        'そこはあたしが拭いたから、あんたは床を見直しなさい。二度手間は禁止よ',
        'よし、これで終わりね。ちゃんと動けば早いじゃない',
    ],
    306: [
        'ちょっと、そんなに引っ張らないで！　髪が絡まったらどうするのよ',
        'あんた、手つきがぎこちないわね。もっと優しく梳かしなさいよ',
        '髪に触るなら、先に言いなさい……。もう、心の準備がいるでしょ',
        'ふふん、意外と上手ね。毛先から順番に梳かしなさいよ',
        'そこは絡まりやすいの。急がず丁寧にやりなさい、%LOCALS%',
        'もういいわ。……って、あと少しなら続けてもいいけど',
    ],
    307: [
        '櫛を引っかけないでよ！　痛かったらすぐ止めなさい',
        'あんた、力を入れすぎ。髪を梳くんだから、もっと丁寧にしなさいよ',
        'その櫛、ちゃんと使えるの？　……冗談よ。ゆっくりやって',
        'ふふん、櫛の通し方は合格ね。毛先まできちんと梳かしなさい',
        '髪を乱したら最初からやり直しよ。あたしの言うとおりに動かして',
        'きれいになったわね。あんたも少しは役に立つじゃない',
    ],
    309: [
        'そっちは見た？　探すなら、目につきにくい場所もちゃんと確認しなさいよ',
        'あんた、ぼんやりしないで。必要なものを見落としたら困るでしょ',
        'こっちはあたしが探すわ。あんたは向こうを見てきなさい',
        'ふふん、いいもの見つけたじゃない。あたしの目はごまかせないわよ',
        'それは使えそうね。なくさないように、ちゃんとあたしに渡しなさい',
        'もう十分集まったわ。あんた、忘れ物がないか最後に確認して',
    ],
    310: [
        'その分量で合ってるの？　目分量で済ませないで、ちゃんと確かめなさいよ',
        'あんた、混ぜる順番を間違えてるわ。ほら、ここからやり直しなさい',
        'こぼさないの！　あたしが見てるんだから、落ち着いて作業しなさいよ',
        'ふふん、今の手順はよかったわ。次も同じように丁寧にやりなさい',
        'その色なら大丈夫そうね。仕上がりを見てから、ちゃんと片づけるのよ',
        'できたじゃない。あんた一人だったら、途中で失敗してたわね',
    ],
    312: [
        'な、何よ……頭を撫でるなんて、子ども扱いしないでよ！',
        'ちょっと、髪が乱れるじゃない。……でも、あと少しだけならいいわ',
        'あんたの手、あったかいわね……。何よ、感想を言っただけよ！',
        'ふふん、撫でたいなら好きにしなさい。あたしがやめてって言ったら止めるのよ',
        'もう少し丁寧に撫でなさい。そんなに急いだら落ち着かないでしょ',
        '悪くないわね。……何よ、褒めてるんだから素直に受け取りなさい',
    ],
    313: [
        'あんたのためにお願いしたの。……別に、特別な意味はないんだからね',
        'ちゃんと願い事した？　ぼんやりしてたら、叶うものも叶わないわよ',
        'その願い、あたしに聞かせなさいよ。……言えない？　じゃあ、無理には聞かないわ',
        'ふふん、あんたが頑張れるように願っておいたわ。ありがたく思いなさい',
        '願い事は口に出さなくてもいいの。あたしが隣にいるんだから、しっかりしなさいよ',
        'これで大丈夫。あとはあんたが自分で動くのよ、約束だからね',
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
