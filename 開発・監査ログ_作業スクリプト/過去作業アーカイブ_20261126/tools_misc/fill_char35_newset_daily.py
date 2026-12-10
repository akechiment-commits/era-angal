from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
SETTING = ROOT / 'tools/era_angal_work/misc/CHAR_35_梅園かな_設定.txt'
RECORD = ROOT / 'tools/era_angal_work/misc/CHAR_35_梅園かな_整合記録.txt'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_voice_20261114'
TEXTS = {
    '@KOJO_CLUB_K1': [
        '最後までついてきたじゃない。まだ動けるでしょ？　もう一本付き合いなさいよ',
        'いい汗かいたわ！　見た目より根性あるじゃない。次もその調子でやりなさいよ',
        '今日はここまでね。次はあたしの記録を越えなさい、期待してるんだから',
        'はぁ、いい運動になったわ。最後までやれたじゃない',
        '息を整えてから帰りなさいよ。倒れられたら、あとで堀田に小言を言われるのあたしなんだから',
        '動いてる間は余計なことを忘れられるわね。あんたも少しはすっきりした？',

        'あんたがそばにいると、いつもより集中できるみたい。ちゃんと見ててくれた？',
        '今の、けっこう良かったでしょ？　……な、何よ、感想が気になるだけよ',
        '転校生、今日は気分よく終われたわ。帰り道も一緒に歩いてよね♪',
        '集中すると周りが見えなくなるのよ。終わってから気づくことも多いわ',
        '今の、どうだった？　……別に褒めてほしいわけじゃないけどっ',
        'あんたにも得意なことくらいあるでしょ。今度はそっちを見せてみなさいよ',

        'さっきの問題もう分かったの？　悔しいけど、飲み込みが早いのね',
        '教えるのって案外楽しいわ。……ほら、ぼんやりしないで次の問題も解きなさいよ',
        'ここまで進んだわね。今度はあんたの得意なところも教えて、二人で続きやりましょ',
        'そこは式の順番が違うわ。ほら、ここをこうすれば解けるでしょ？',
        'え、そこも間違えたの？　……ほら、一緒にやり直すわよ',
        '分からないままにしないの。あたしに聞きなさい、教えるのは得意なんだから',

        '静かに並んで勉強するのも悪くないわね。隣にいると、妙に落ち着くわ',
        'そこまで進んだの？　あたしも負けてられないわね',
        '少し休憩しましょ。休んだら、もう一問解くわよ。ついてきなさい',
        '静かね……。たまにはこういう時間もいいわ、集中できるもの',
        'そこ、もう一度見直しなさいよ。うっかり落としたら、もったいないでしょ',
        '時間をかけたぶん、頭に入った気がするわ。どう？',

        'そこはもういいわよ。あたしがやるから、あんたはそっちを片づけなさい',
        '並んで片づけるの、思ったより楽しいわね。……な、何笑ってんのよっ、手を動かしなさい！',
        'ひと段落したら、ちょっと休ませてよね。今日はもう少し一緒にいたいの',
        'そっちは片づいた？　こっちももう少しで終わるわよ',
        '手順を決めれば早く済むの。ほら、そっちはお願い',
        'よし、これで終わりね。ちゃんと動いてくれると、思ったより早いじゃない',
    ],
    '@KOJO_LUNCH_K1': [
        'このおかず、思ったよりおいしいわね。あんたも食べてみる？　……一口だけよ',
        '隣にいると、ただのお昼なのにちょっと落ち着かないわね♪',
        'あたしが食べ終わるまで待ちなさいよ。まだ話が終わってないんだから、帰りも付き合いなさい',
        'あんた、ちゃんと食べてる？　忙しいからって昼を抜いたりしたら駄目よ、もうもうもうっ！',
        'そのおかず気になってたの。少しだけ味見させて、いいでしょ？',
        '食べながら話すなら、ちゃんと聞こえる声で話しなさいよ。……それで、何の話だった？',
    ],
    '@KOJO_TAIKI_K1': [
        'はぁ、さすがに少し疲れたわ。静かに休ませて、用があるなら短く言いなさいよ',
        '平気よ、ちょっと息を整えてるだけ。あんたまで騒いだら、休んでられないでしょ',
        '今は動きたくないわ。……帰るなら、ひと声かけてからにしなさい',
        '何よ、ぼんやりしてたわけじゃないわ。考え事してたの、用があるなら先に言いなさいよ',
        'ここ、思ったより落ち着くわね。あんたも少し座ったら？　騒がなければね',
        'あたしの休憩時間なんだから、少しくらい愚痴を聞きなさいよ。断るのはなしね',
    ],
    '@KOJO_LUNCH_EXERCISE_K1': [
        '食後だからって手を抜かないの。軽く動いて、ちゃんと身体を起こしなさいよ',
        '少し歩くとすっきりするわね。ほら、もう少し付き合いなさい',
        'まだ息が上がってるじゃない。水を飲んでからもう一度、今度はあたしに合わせて',
        '食べてすぐなのに無茶しないの。気持ち悪くなったらどうするのよ',
        'このくらいでへばってたら、午後の授業までもたないわよ。あと少し歩きなさい',
        'はい、もう十分。休憩しなさいって言ってるの。変な意地張らないでよ',
    ],
    '@DATE_DATE_K1': [
        '今日は行き先を決める日よね。あんた、ぼんやりしてないで候補を出しなさいよ',
        'あたしが決めたんだから、ちゃんとついてきなさい。途中で文句を言っても聞かないわよ',
        '遅れたら置いていくからね。……あんたと出かけるの、少しは楽しみにしてたのよ',
        '今日はあたしが決めるわよ。文句があるなら、もっといい案を持ってきなさい',
        '迷ってる時間がもったいないでしょ。ほら、さっさと行き先を決めるわよ',
        '感想はあとで聞くわ。つまらなかったなら、次はもっといい場所を考えるから',
    ],
}


def fill_function(lines, old_label, new_label, texts):
    starts = [i for i, line in enumerate(lines) if line.startswith(old_label)]
    if not starts:
        start = next((i for i, line in enumerate(lines) if line.startswith(new_label)), None)
        if start is None:
            raise SystemExit(f'関数ラベルが見つからない: {old_label}')
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('@')), len(lines))
        found = [line for line in lines[start:end] if any(f'PRINTFORMW 「{t}」' in line for t in texts)]
        if len(found) == len(texts):
            return
        raise SystemExit(f'書き込み済み関数の内容が一致しない: {new_label}')
    if len(starts) != 1:
        raise SystemExit(f'関数ラベルが重複: {old_label}')
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('@')), len(lines))
    slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
    if len(slots) != len(texts):
        raise SystemExit(f'{old_label}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
    lines[start] = lines[start].replace(old_label, new_label, 1)
    for index, dialogue in zip(slots, texts):
        lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    for path in (TARGET, SETTING, RECORD):
        dest = BACKUP / path.name
        if not dest.exists():
            shutil.copy2(path, dest)
    for group in TEXTS.values():
        for dialogue in group:
            dialogue.encode('cp932')
    raw = TARGET.read_bytes()
    text = raw.decode('cp932')
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = text.split('\r\n')
    pending = sum(len(TEXTS[label]) for label in TEXTS if any(line.startswith(label) for line in lines))
    fill_function(lines, '@KOJO_CLUB_K1', '@KOJO_CLUB_K35', TEXTS['@KOJO_CLUB_K1'])
    fill_function(lines, '@KOJO_LUNCH_K1', '@KOJO_LUNCH_K35', TEXTS['@KOJO_LUNCH_K1'])
    fill_function(lines, '@KOJO_TAIKI_K1', '@KOJO_TAIKI_K35', TEXTS['@KOJO_TAIKI_K1'])
    fill_function(lines, '@KOJO_LUNCH_EXERCISE_K1', '@KOJO_LUNCH_EXERCISE_K35', TEXTS['@KOJO_LUNCH_EXERCISE_K1'])
    fill_function(lines, '@DATE_DATE_K1', '@DATE_DATE_K35', TEXTS['@DATE_DATE_K1'])
    updated = '\r\n'.join(lines)
    updated = updated.replace('台詞はすべて執筆待ち（空台詞）。', '未執筆の台詞枠は空台詞のまま。', 1)
    data = updated.encode('cp932')
    expected_empty = raw.count('PRINTFORMW 「」'.encode('cp932')) - pending
    if data.count('PRINTFORMW 「」'.encode('cp932')) != expected_empty:
        raise SystemExit('書き込み後の空台詞数が予期した値と一致しません')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()