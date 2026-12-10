from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_self_morning_yome_20261114'
BRANCHES = [
    (
        ';--- 朝イベント: 朝・嫁 (TFLAG:13 == 10) ---',
        ';--- 朝イベント: 朝・嫁（派生） (TFLAG:13 == 86) ---',
        [
            'おはよう、転校生。朝食はできてるわよ。ぼんやりしてないで、席について食べなさい',
            'ほら、温かいうちに食べて。感想も聞かせなさいよ。……まずいって言ったら作り直させるからね',
            '起きてすぐは食べられない？　じゃあお茶を飲みなさい。落ち着いたら、ちゃんと全部食べるのよ',
            '朝ごはんできたわよ。まずは食べなさい……その顔何？　寝起きから変な期待しないの',
            '食べたら身支度！　帰りに寄るところがあるんだから、時間に遅れたら置いてくわよ',
            '何よ、寝ぼけてるの？　朝からあたしを見てる暇があるなら、早く席につきなさい',
            'おはよう、あんた。……って、そんなに見ないで。朝ごはんが冷めちゃうから早く座りなさいよ',
            'ちゃんと起きた？　朝は抜かずに食べなさいよ。せっかく作ったんだから、残すのは禁止',
            '今日も一日頑張るのよ。あたしがついてるんだから、ぼんやりしてないで支度しなさい',
        ],
    ),
    (
        ';--- 朝イベント: 朝・嫁（派生） (TFLAG:13 == 86) ---',
        ';--- 朝イベント: 朝・女性側主導1 (TFLAG:13 == 88) ---',
        [
            'ちょっと、後ろから何するのよ！　火を止めるまで待ちなさい、危ないでしょ！',
            '急に抱きつくなんてびっくりするでしょ！　手を離して。……話は朝ごはんの後よ',
            '今は料理中なの！　後にしなさい、あんたを待たせてるわけじゃないんだから',
            '朝ごはん作ってるんだから、そこで待ちなさいよ。勝手に後ろから来るのは禁止！',
            'なっ……今はだめよ、火を止めなきゃ危ないでしょ！　まったく、少しは順番を守りなさい！',
            'もうっ、せっかくの朝ごはんが冷めちゃうじゃない。まずは落ち着いて、あたしの話を聞きなさいよ',
            'あんた、ちょっと待って！　まず火を止めるから……っ。急に来るなんて反則よ！',
            '朝ごはんが先。あたしがそう言ったら、ちゃんと聞きなさいよ……もうっ',
            'びっくりしたじゃない！　……あとでちゃんと話を聞くから、今は少し落ち着きなさい',
        ],
    ),
    (
        ';--- 朝イベント: 朝・女性側主導1 (TFLAG:13 == 88) ---',
        ';--- 朝イベント: 朝・女性側主導2 (TFLAG:13 == 89) ---',
        [
            'ふふん、起きた？　ぼんやりしてないで、あたしの顔を見なさいよ',
            '目、覚めたでしょ？　朝の挨拶は後。まずはあたしにちゃんと返事しなさい',
            'ちょっと、目を閉じないの。あたしが起こしてるんだから、ちゃんと目を開けなさいよ',
            'あんた、起きた？　なら、ちゃんと顔を見なさい。あたしのほうから誘ったんだから、逃げるのは禁止よ',
            'もう、起きてるなら言いなさいよ！　……っ、そんなに見つめられたら、あたしまで照れるでしょ',
            'ん……っ、朝からそんなに急がないの。あたしのほうが先に起こしたんだから、落ち着いて',
            'ほら、起きなさい。ぼんやりしてないで、あたしのペースについてきなさいよ',
            'ふふん、驚いた？　あたしだって、たまには強気になるの。目が覚めるまで離さないわよ',
            '目、覚めたでしょ？　だったらちゃんと起きなさい。何よ、その顔！　笑わないの！',
        ],
    ),
    (
        ';--- 朝イベント: 朝・女性側主導2 (TFLAG:13 == 89) ---',
        ';--- 朝イベント: 朝・添い寝 (TFLAG:13 == 83) ---',
        [
            '目が覚めた？　なら、ぼんやりしてないであたしを見なさいよ',
            '起きたなら返事しなさい。……ふふん、あたしから起こしてあげたんだから感謝しなさいよ',
            '朝からそんなに驚かなくていいでしょ？　あんたに近づきたかっただけなんだから',
            'ねえ、いつまで寝ぼけてるのよ。あたしが起こしてあげてるんだから、ちゃんと目を開けなさい',
            'ま、待って。そんなに急に動かないの……っ。あたしまでびっくりするでしょ',
            'やっと目が覚めた？　……じゃあ、少しだけこのまま。あたしの合図を待ちなさいよ',
            'ふふん、目が覚めたでしょ？　今日はあたしがリードしてあげる。言うこと聞きなさいよ',
            'あんた、寝ぼけてるふりしてない？　ほら、ちゃんと目を開けて。逃がさないわよ',
            '起きたのなら、あたしの顔を見て答えなさい。……朝から気が散る？　あたしもよ',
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
