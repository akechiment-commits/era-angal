from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ERB/CHAR/CHAR_35_梅園かな_新設.ERB'
BACKUP = ROOT / 'tools/backups/CHAR35_newset_before_deck_20261114'
LABEL_OLD = '@KOJO_DECK_BATTLE_K1'
LABEL_NEW = '@KOJO_DECK_BATTLE_K35'
UNREACHABLE = '; 記録用・到達不能: 呼び出し側 DECK_BATTLE_HAREM_AFTER は親愛/相愛/淫乱のみを候補にするため、以下の恋人/恋慕枝と末尾ELSEは選ばれない。'
TEXTS = [
    # ARG 0:試合前 — 親愛/相愛、恋人/恋慕、通常
    '勝つわよ。あたしの前で気を抜くのは許さないからね',
    '勝つつもりで来たんだから、あんたもちゃんとあたしに合わせなさい',
    '言い訳は後で聞くわ。まずは一勝、そこからよ',
    '今日はあたしのいいところ、ちゃんと見てなさいよ',
    'あんたの前で負けたくないの。だから最後まで集中しなさいよ',
    'ほら、気合い入れなさい。勝ったら後で褒めてあげるわ',
    '勝ちに来たんだから、最初から本気でいくわよ',
    '準備はできてるわね？　後で言い訳しないよう、今のうちに気合い入れなさいよ',
    'あたしがいるんだから、負ける理由なんてないわ。さっさと始めるわよ',

    # ARG 1:圧勝
    '当然よ、あたしが本気を出したんだから。負けるほうがおかしいわ',
    '見たでしょ？　最後まで崩れなかったじゃない。これがあたしの実力よ',
    '褒めるなら今のうちよ。次も同じくらい勝ってみせるから',
    'あんたの前で、いい勝ち方ができたわ。目に焼きついたでしょ？',
    '見てた？　最後まで焦らなかったの、ちゃんと気づいてたわよね',
    '今日は褒めていいわ。あたしのことだから、当然の結果だけどね',
    'ふふん、圧勝よ！　最初からこうなるって分かってたわ',
    'あたしが崩れなかったから勝てたのよ。そこ、ちゃんと覚えておきなさい',
    '簡単に終わっちゃったわね。次はもっと歯ごたえのある相手を用意しなさいよ',

    # ARG 2:勝利
    '勝てたわね。あんたがいてくれて心強かったわ',
    'あたし、手を抜かなかったでしょ。最後まで付き合ってくれてありがと',
    'この調子で次も勝つわよ。弱気になったら、あたしが引っぱっていくから',
    'やったわね。勝てて嬉しいけど、一緒に終われたのが一番よ',
    '勝ったわ！　……何よ、目が合ったら急に嬉しくなっちゃったじゃない',
    'このくらいで満足しないの。次もあたしと一緒に勝つんだから',
    'よし、勝てたわね。あんた、思ったより頼りになったじゃない',
    '言ったでしょ、最後まであきらめなければ何とかなるのよ',
    'まだ浮かれないの。次も同じ調子でやれるよう、ちゃんと練習しておきなさい',

    # ARG 3:惜敗
    'あと少しだったのに。悔しいけど、あんたを責める気はないわ',
    'あたし、あそこで焦ったわね。次はちゃんと立て直すわ',
    '悔しがるのは後にして、次に足りないところを考えましょ',
    '今のは悔しいわね……でも、あんたが隣にいたから最後までやれたわ',
    'もう少しだったのに。今度はあたしが引っぱるから、ついてきなさいよ',
    '慰めなくていいわよ。次に勝つために、もう一回付き合って',
    'あと一歩よ。あそこで迷わなければ、結果は違ったかもしれないわ',
    '悔しがるだけじゃ意味ないわ。何が足りなかったか、ちゃんと考えなさい',
    '次は勝つわよ。今日の負けを忘れないうちに、練習を始めるからね',

    # ARG 4:敗北
    '負けたのは悔しいわ。でも、あんたを責める気はないから',
    'あたしがもっと強ければよかったのよ。あんたまで気に病まなくていいわ',
    '悔しさは忘れないわ。次に勝って、今日の分を取り返すから',
    '負けちゃったわね……あんたのせいじゃないから、そんな顔しないで',
    '今日はうまくいかなかったけど、一緒に立ってたことは後悔してないわ',
    '落ちこんでる暇はないわよ。次の勝負、あんたも一緒に来なさい',
    '負けたのはあたしの責任よ。言い訳する気はないわ',
    'あんたを責めても仕方ないでしょ。次は失敗しないように準備しなさいよ',
    '今日は悔しいけど、ここで終わりじゃないわ。次はきっちり勝つから',

    # ARG 5:祝勝会 — 呼び出しゲート上、親愛/相愛と淫乱だけが到達可能
    'やっと落ち着いたわね。ほら、こっちに来なさい。今日は少しくらい甘えてもいいでしょ',
    'まだ気が張ってるわね。肩の力を抜きなさい、あたしが見ててあげる',
    '褒美はあたしが決めるわよ。隣に座って、今日のことをゆっくり話しなさい',
    '勝ったあとの熱がまだ冷めないわ。あんた、もっと近くに来なさいよ',
    'まだ足りないの。あたしの目を見て、逃げずに受け止めなさい',
    'あんたが困った顔するの、ちょっと見てみたかったのよ。ふふ、簡単には逃がさないわ',
]


def function_span(lines, label):
    starts = [i for i, line in enumerate(lines) if line.startswith(label)]
    if len(starts) != 1:
        raise SystemExit(f'{label}: label count {len(starts)}')
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('@')), len(lines))
    return start, end


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    backup_file = BACKUP / TARGET.name
    if not backup_file.exists():
        shutil.copy2(TARGET, backup_file)
    raw = TARGET.read_bytes()
    text = raw.decode('cp932')
    if raw.count(b'\n') != raw.count(b'\r\n'):
        raise SystemExit('existing ERB has bare LF')
    lines = text.split('\r\n')
    old_starts = [i for i, line in enumerate(lines) if line.startswith(LABEL_OLD)]
    new_starts = [i for i, line in enumerate(lines) if line.startswith(LABEL_NEW)]
    if old_starts:
        if len(old_starts) != 1 or new_starts:
            raise SystemExit('deck function labels are ambiguous')
        start, end = function_span(lines, LABEL_OLD)
        slots = [i for i in range(start + 1, end) if 'PRINTFORMW 「」' in lines[i]]
        if len(slots) != 57:
            raise SystemExit(f'expected 57 structural leaves, found {len(slots)}')
        for dialogue in TEXTS:
            dialogue.encode('cp932')
        lines[start] = lines[start].replace(LABEL_OLD, LABEL_NEW, 1)
        for index, dialogue in zip(slots[:51], TEXTS):
            lines[index] = lines[index].replace('PRINTFORMW 「」', f'PRINTFORMW 「{dialogue}」', 1)
        # The final six leaves are structurally unreachable: the caller only passes affection/lust members.
        if UNREACHABLE not in lines:
            find_caseelse = next(i for i in range(start, end) if lines[i].strip() == 'CASEELSE')
            branch = next(i for i in range(find_caseelse + 1, end) if lines[i].strip().startswith('ELSEIF TALENT:153 || TALENT:85'))
            lines.insert(branch, UNREACHABLE)
    else:
        if len(new_starts) != 1:
            raise SystemExit(f'{LABEL_NEW}: label count {len(new_starts)}')
        start, end = function_span(lines, LABEL_NEW)
        block = lines[start:end]
        got = [line for line in block if line.strip().startswith('PRINTFORMW 「')]
        expected = [f'PRINTFORMW 「{s}」' for s in TEXTS]
        if [line.strip() for line in got[:51]] != expected:
            raise SystemExit('deck battle text differs from the authoring list')
        if sum('PRINTFORMW 「」' in line for line in block) != 6 or UNREACHABLE not in block:
            raise SystemExit('unreachable leaves are not documented as expected')
        return
    updated = '\r\n'.join(lines)
    data = updated.encode('cp932')
    if data.count(b'\n') != data.count(b'\r\n'):
        raise SystemExit('output ERB has bare LF')
    TARGET.write_bytes(data)


if __name__ == '__main__':
    main()