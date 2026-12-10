from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_personal_events_20261114'
BRANCHES = [
    (
        ';--- エンゲージリングを渡した時 (TFLAG:13 == 7) ---',
        ';--- 助手可能になった瞬間 (TFLAG:13 == 31) ---',
        [
            'えっ……これ、あたしに？　……転校生、もう。こんな大事なものを急に渡すなんて反則よ',
            'あたしにくれるの？　……うれしい。ほ、ほんとにうれしいわよ。顔を見て笑わないでっ',
            'もう、こんなに驚かせて……。でもありがとう。あたしがずっと大切にするわ',
            'えっ、指輪？　あんた本気なの……？　ふふん、やっとあたしのことを捕まえる気になったのね',
            'ちょっと、これって……。もう、からかってる場合じゃないわ。あたし本気にするからね',
            'うれしいわ。……でも、そんな真面目な顔されたら、あたしまで真っ赤になるでしょ',
            'な、何よこれ……指輪？　もしかして、あたしに渡すつもりなの？',
            'ちょっと待って、急すぎるわよ！　……そんな真面目な顔されたら、冗談で返せないじゃない',
            'えっ……あたしに？　こんな大事なものを……。もう、急に渡されたら困るでしょ！',
        ],
    ),
    (
        ';--- 助手可能になった瞬間 (TFLAG:13 == 31) ---',
        ';--- おねしょ (TFLAG:13 == 49) ---',
        [
            'えっ、あたしが助手？　……あんたに任せてもらえるなら、ちゃんと務めてあげるわよ',
            'ふふん、ついに頼る気になったのね。あたしに任せなさい、最後まで責任持つから',
            '任せて。あんたのこと、ちゃんと支えるわ。……だから、あたしを信じなさいよ',
            '助手って、あたしが？　……もう、何よ。任せたいなら最初からそう言いなさいよ',
            'あんたが困ってるなら手伝うわ。でも中途半端なのは嫌よ、ちゃんと話しなさい',
            '分かったわ。任されたからには最後までやりきるわよ。途中で投げ出したら許さないからね',
        ],
    ),
    (
        ';--- おねしょ (TFLAG:13 == 49) ---',
        ';--- 炬燵で睡眠 (TFLAG:13 == 100) ---',
        [
            'え……あ、あたし、もしかして……。何よ、見ないで！　今のは忘れなさいっ',
            'ち、違うの！　変な夢を見ただけで……って、説明させないでよ！',
            'もう、あんたまでそんな顔しないで。あたしだってびっくりしてるんだから……',
            'な、何よこれ……っ。ちょっと、誰にも言うんじゃないわよ！',
            '違うわ、今のは……っ。ああもう、黙ってて！　見なかったことにしなさいよ',
            '何でもない！　朝から騒がないの。……あんたも、絶対に口外禁止だからね',
        ],
    ),
    (
        ';--- 炬燵で睡眠 (TFLAG:13 == 100) ---',
        ';--- 素質変化・目覚め系（共通の書き方） ---',
        [
            'ん……あれ、寝ちゃってた？　……もう、起こすなら優しくしなさいよ',
            'あったかくて、つい……。べ、別にあんたの肩が枕にちょうどよかったとかじゃないからね',
            'もう少しここにいたいわ……。でも寝過ごすのはだめ。ほら、あんたも起きなさいよ',
            'ん……もう起きるわよ。こたつで寝たら風邪ひくでしょ、あんたも早く出なさい',
            'あたし、寝てた？　……もう、起こすなら先に声をかけなさいよ',
            'はぁ、ぬくぬくしてたのに……。仕方ないわね、片付けてから帰るわよ',
        ],
    ),
]


def fill_branch(lines, start_header, end_header, texts):
    starts = [i for i, line in enumerate(lines) if line == start_header]
    ends = [i for i, line in enumerate(lines) if line == end_header]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise SystemExit(f'分岐境界が一致しません: {start_header}')
    segment = lines[starts[0]:ends[0]]
    slots = [i for i in range(starts[0], ends[0]) if 'PRINTFORMW 「」' in lines[i]]
    if not slots and all(f'PRINTFORMW 「{text}」' in segment for text in texts):
        return False
    if len(slots) != len(texts):
        raise SystemExit(f'{start_header}: 空スロ{len(slots)}件に対し台詞{len(texts)}件')
    for index, dialogue in zip(slots, texts):
        lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
    return True


def main():
    for _, _, texts in BRANCHES:
        for text in texts:
            text.encode('cp932')
    raw = TARGET.read_bytes()
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('既存ERBに裸LFがあります')
    lines = raw.decode('cp932').split('\r\n')
    changed = False
    for branch in BRANCHES:
        changed = fill_branch(lines, *branch) or changed
    if not changed:
        return
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_path = BACKUP / TARGET.name
    if not backup_path.exists():
        shutil.copy2(TARGET, backup_path)
    data = '\r\n'.join(lines).encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('書き込み後のCRLFが不正です')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()
